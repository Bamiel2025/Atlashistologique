# -*- coding: utf-8 -*-
"""Lecteur BigTIFF / Classic TIFF (.zif) via requêtes HTTP Range partielles.

Conçu pour extraire rapidement et respectueusement des vues d'ensemble
et des recadrages haute définition (Points d'Intérêt) depuis les pyramides
Zoomify (.zif) de www.HistologyGuide.org, avec vérification TLS stricte
appuyée sur le magasin de certificats Windows.
"""
from __future__ import annotations

import io
import math
import ssl
import struct
import time
from typing import Any

import requests
from PIL import Image
from requests.adapters import HTTPAdapter

USER_AGENT = (
    "SVTHistologieCycle4/2.0 "
    "(Educational offline atlas; University of Minnesota Histology Guide permission)"
)


def build_windows_ssl_context() -> ssl.SSLContext:
    """Crée un contexte TLS strict enrichi par les certificats Windows (ROOT + CA)."""
    ctx = ssl.create_default_context()
    for store in ("ROOT", "CA"):
        try:
            for cert, enc, _trust in ssl.enum_certificates(store):
                if enc == "x509_asn":
                    try:
                        ctx.load_verify_locations(cadata=cert)
                    except Exception:
                        pass
        except Exception:
            pass
    return ctx


class HTTPSAdapterWithContext(HTTPAdapter):
    """HTTPAdapter utilisant un SSLContext personnalisé et keep-alive."""

    def __init__(self, ssl_context: ssl.SSLContext, *args: Any, **kwargs: Any) -> None:
        self.ssl_context = ssl_context
        super().__init__(*args, **kwargs)

    def init_poolmanager(self, *args: Any, **kwargs: Any) -> Any:
        kwargs["ssl_context"] = self.ssl_context
        return super().init_poolmanager(*args, **kwargs)

    def proxy_manager_for(self, *args: Any, **kwargs: Any) -> Any:
        kwargs["ssl_context"] = self.ssl_context
        return super().proxy_manager_for(*args, **kwargs)


def create_session(pool_maxsize: int = 12) -> requests.Session:
    """Retourne une session HTTP keep-alive configurée pour histologyguide.com."""
    ctx = build_windows_ssl_context()
    session = requests.Session()
    adapter = HTTPSAdapterWithContext(
        ssl_context=ctx,
        pool_connections=pool_maxsize,
        pool_maxsize=pool_maxsize,
    )
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    session.headers.update({"User-Agent": USER_AGENT})
    return session


def fetch_text(session: requests.Session, url: str, timeout: int = 25, retries: int = 3) -> str:
    """Télécharge une page HTML/texte avec retries doux."""
    last_exc: Exception | None = None
    for attempt in range(retries):
        try:
            resp = session.get(url, timeout=timeout)
            resp.raise_for_status()
            resp.encoding = resp.encoding or "utf-8"
            return resp.text
        except Exception as exc:
            last_exc = exc
            time.sleep(0.6 * (2 ** attempt))
    raise RuntimeError(f"Échec GET {url}: {last_exc}")


def fetch_range(
    session: requests.Session,
    url: str,
    start: int,
    end: int,
    timeout: int = 30,
    retries: int = 3,
) -> bytes:
    """Récupère la plage d'octets [start, end] inclus via HTTP Range."""
    headers = {"Range": f"bytes={start}-{end}"}
    last_exc: Exception | None = None
    for attempt in range(retries):
        try:
            resp = session.get(url, headers=headers, timeout=timeout)
            if resp.status_code not in (200, 206):
                resp.raise_for_status()
            data = resp.content
            if resp.status_code == 200 and len(data) > (end - start + 1):
                return data[start : end + 1]
            return data
        except Exception as exc:
            last_exc = exc
            time.sleep(0.7 * (2 ** attempt))
    raise RuntimeError(f"Échec Range {start}-{end} sur {url}: {last_exc}")


def _read_bytes(
    session: requests.Session,
    url: str,
    start: int,
    length: int,
    initial_buf: bytes | None = None,
) -> bytes:
    end = start + length - 1
    if initial_buf is not None and end < len(initial_buf):
        return initial_buf[start : end + 1]
    return fetch_range(session, url, start, end)


_TIFF_TYPES = {
    1: ("B", 1),   # BYTE
    2: ("c", 1),   # ASCII
    3: ("H", 2),   # SHORT
    4: ("I", 4),   # LONG
    5: ("II", 8),  # RATIONAL
    7: ("B", 1),   # UNDEFINED
    16: ("Q", 8),  # LONG8 (BigTIFF)
    17: ("q", 8),  # SLONG8
    18: ("Q", 8),  # IFD8
}


def _decode_tag_array(
    session: requests.Session,
    url: str,
    endian: str,
    tag_val: Any,
    initial_buf: bytes | None = None,
) -> list[int]:
    if isinstance(tag_val, int):
        return [tag_val]
    typ, cnt, off_or_bytes = tag_val
    if typ not in _TIFF_TYPES:
        raise ValueError(f"Type TIFF non géré: {typ}")
    ch, sz = _TIFF_TYPES[typ]
    if isinstance(off_or_bytes, (bytes, bytearray)):
        raw = bytes(off_or_bytes[: cnt * sz])
    else:
        raw = _read_bytes(session, url, off_or_bytes, cnt * sz, initial_buf)
    return list(struct.unpack(endian + ch * cnt, raw))


def read_zif_levels(session: requests.Session, url: str) -> dict[str, Any]:
    """Lit l'en-tête et tous les niveaux pyramidaux (IFD) d'un fichier .zif."""
    initial_buf = fetch_range(session, url, 0, 32767)
    if len(initial_buf) < 16:
        raise ValueError(f"Fichier ZIF trop court ({len(initial_buf)} o): {url}")

    bom = initial_buf[:2]
    if bom == b"II":
        endian = "<"
    elif bom == b"MM":
        endian = ">"
    else:
        raise ValueError(f"Signature TIFF/ZIF invalide ({bom!r}): {url}")

    magic = struct.unpack(endian + "H", initial_buf[2:4])[0]
    levels: list[dict[str, Any]] = []

    if magic == 43:
        # BigTIFF
        offsize, _zero, ifd_off = struct.unpack(endian + "HHQ", initial_buf[4:16])
        if offsize != 8:
            raise ValueError(f"BigTIFF offset_size={offsize} non supporté")
        while ifd_off:
            cnt_raw = _read_bytes(session, url, ifd_off, 8, initial_buf)
            n_entries = struct.unpack(endian + "Q", cnt_raw)[0]
            entries_raw = _read_bytes(
                session, url, ifd_off + 8, n_entries * 20 + 8, initial_buf
            )
            tags: dict[int, Any] = {}
            for i in range(n_entries):
                b = i * 20
                tag, typ, cnt = struct.unpack(endian + "HHQ", entries_raw[b : b + 12])
                vb = entries_raw[b + 12 : b + 20]
                ch, sz = _TIFF_TYPES.get(typ, ("B", 1))
                total_sz = cnt * sz
                if total_sz <= 8:
                    if cnt == 1 and ch in ("B", "H", "I", "Q", "q"):
                        tags[tag] = struct.unpack(endian + ch, vb[:sz])[0]
                    else:
                        tags[tag] = (typ, cnt, vb[:total_sz])
                else:
                    off = struct.unpack(endian + "Q", vb)[0]
                    tags[tag] = (typ, cnt, off)
            next_off = struct.unpack(
                endian + "Q", entries_raw[n_entries * 20 : n_entries * 20 + 8]
            )[0]
            levels.append(_normalize_ifd(session, url, endian, tags, initial_buf))
            ifd_off = next_off
    elif magic == 42:
        # Classic TIFF
        ifd_off = struct.unpack(endian + "I", initial_buf[4:8])[0]
        while ifd_off:
            cnt_raw = _read_bytes(session, url, ifd_off, 2, initial_buf)
            n_entries = struct.unpack(endian + "H", cnt_raw)[0]
            entries_raw = _read_bytes(
                session, url, ifd_off + 2, n_entries * 12 + 4, initial_buf
            )
            tags = {}
            for i in range(n_entries):
                b = i * 12
                tag, typ, cnt = struct.unpack(endian + "HHI", entries_raw[b : b + 8])
                vb = entries_raw[b + 8 : b + 12]
                ch, sz = _TIFF_TYPES.get(typ, ("B", 1))
                total_sz = cnt * sz
                if total_sz <= 4:
                    if cnt == 1 and ch in ("B", "H", "I"):
                        tags[tag] = struct.unpack(endian + ch, vb[:sz])[0]
                    else:
                        tags[tag] = (typ, cnt, vb[:total_sz])
                else:
                    off = struct.unpack(endian + "I", vb)[0]
                    tags[tag] = (typ, cnt, off)
            next_off = struct.unpack(
                endian + "I", entries_raw[n_entries * 12 : n_entries * 12 + 4]
            )[0]
            levels.append(_normalize_ifd(session, url, endian, tags, initial_buf))
            ifd_off = next_off
    else:
        raise ValueError(f"Magic TIFF inconnu ({magic}) pour {url}")

    # Trier du plus détaillé (index 0) au plus petit
    levels.sort(key=lambda lv: lv["w"], reverse=True)
    return {"url": url, "endian": endian, "levels": levels, "initial_buf": initial_buf}


def _normalize_ifd(
    session: requests.Session,
    url: str,
    endian: str,
    tags: dict[int, Any],
    initial_buf: bytes,
) -> dict[str, Any]:
    w = int(tags[256])
    h = int(tags[257])
    tw = int(tags.get(322, 256))
    th = int(tags.get(323, 256))
    comp = int(tags.get(259, 7))
    jpeg_tables = None
    if 347 in tags:
        jt = tags[347]
        if isinstance(jt, tuple):
            _typ, cnt, off_or_b = jt
            if isinstance(off_or_b, (bytes, bytearray)):
                jpeg_tables = bytes(off_or_b[:cnt])
            else:
                jpeg_tables = _read_bytes(session, url, off_or_b, cnt, initial_buf)
    return {
        "w": w,
        "h": h,
        "tw": tw,
        "th": th,
        "cols": math.ceil(w / tw),
        "rows": math.ceil(h / th),
        "comp": comp,
        "offsets_tag": tags.get(324),
        "counts_tag": tags.get(325),
        "jpeg_tables": jpeg_tables,
        "_offsets": None,
        "_counts": None,
    }


def _ensure_tile_index(zif_meta: dict[str, Any], session: requests.Session, lv: dict[str, Any]) -> None:
    if lv["_offsets"] is None:
        lv["_offsets"] = _decode_tag_array(
            session, zif_meta["url"], zif_meta["endian"], lv["offsets_tag"], zif_meta["initial_buf"]
        )
        lv["_counts"] = _decode_tag_array(
            session, zif_meta["url"], zif_meta["endian"], lv["counts_tag"], zif_meta["initial_buf"]
        )


def fetch_tiles(
    session: requests.Session,
    url: str,
    offsets: list[int],
    counts: list[int],
    indices: list[int],
    gap_threshold: int = 16384,
    max_chunk_bytes: int = 4 * 1024 * 1024,
) -> dict[int, bytes]:
    """Récupère les tuiles demandées en regroupant les plages HTTP Range contiguës."""
    valid = [
        (offsets[idx], counts[idx], idx)
        for idx in indices
        if 0 <= idx < len(offsets) and counts[idx] > 0 and offsets[idx] > 0
    ]
    if not valid:
        return {}
    valid.sort(key=lambda item: item[0])

    groups: list[list[tuple[int, int, int]]] = []
    cur: list[tuple[int, int, int]] = [valid[0]]
    cur_start = valid[0][0]
    cur_end = valid[0][0] + valid[0][1]

    for off, cnt, idx in valid[1:]:
        new_end = max(cur_end, off + cnt)
        if off <= cur_end + gap_threshold and (new_end - cur_start) <= max_chunk_bytes:
            cur.append((off, cnt, idx))
            cur_end = new_end
        else:
            groups.append(cur)
            cur = [(off, cnt, idx)]
            cur_start = off
            cur_end = off + cnt
    groups.append(cur)

    result: dict[int, bytes] = {}
    for grp in groups:
        g_start = grp[0][0]
        g_end = max(o + c for o, c, _ in grp) - 1
        blob = fetch_range(session, url, g_start, g_end)
        for off, cnt, idx in grp:
            rel = off - g_start
            result[idx] = blob[rel : rel + cnt]
    return result


def _decode_tile(raw: bytes, jpeg_tables: bytes | None = None) -> Image.Image:
    try:
        im = Image.open(io.BytesIO(raw))
        im.load()
        return im.convert("RGB")
    except Exception:
        if jpeg_tables and len(jpeg_tables) > 4 and raw.startswith(b"\xff\xd8"):
            # Épissure des tables JPEG (retrait EOI ffd9 de tables + retrait SOI ffd8 de raw)
            merged = jpeg_tables[:-2] + raw[2:]
            im = Image.open(io.BytesIO(merged))
            im.load()
            return im.convert("RGB")
        raise


def _assemble_region(
    zif_meta: dict[str, Any],
    session: requests.Session,
    lv: dict[str, Any],
    rx0: int,
    ry0: int,
    rx1: int,
    ry1: int,
    bg: tuple[int, int, int] = (255, 255, 255),
) -> Image.Image:
    _ensure_tile_index(zif_meta, session, lv)
    tw, th = lv["tw"], lv["th"]
    cols, rows = lv["cols"], lv["rows"]

    tx0 = max(0, rx0 // tw)
    ty0 = max(0, ry0 // th)
    tx1 = min(cols - 1, max(0, (rx1 - 1) // tw))
    ty1 = min(rows - 1, max(0, (ry1 - 1) // th))

    indices = [
        ty * cols + tx
        for ty in range(ty0, ty1 + 1)
        for tx in range(tx0, tx1 + 1)
    ]
    tiles = fetch_tiles(session, zif_meta["url"], lv["_offsets"], lv["_counts"], indices)

    canvas_w = (tx1 - tx0 + 1) * tw
    canvas_h = (ty1 - ty0 + 1) * th
    canvas = Image.new("RGB", (canvas_w, canvas_h), bg)
    for ty in range(ty0, ty1 + 1):
        for tx in range(tx0, tx1 + 1):
            idx = ty * cols + tx
            raw = tiles.get(idx)
            if not raw:
                continue
            tile_im = _decode_tile(raw, lv["jpeg_tables"])
            canvas.paste(tile_im, ((tx - tx0) * tw, (ty - ty0) * th))

    ox = rx0 - tx0 * tw
    oy = ry0 - ty0 * th
    return canvas.crop((ox, oy, ox + (rx1 - rx0), oy + (ry1 - ry0)))


def extract_overview(
    session: requests.Session,
    url: str,
    max_side: int = 768,
    bg: tuple[int, int, int] = (255, 255, 255),
    zif_meta: dict[str, Any] | None = None,
) -> tuple[Image.Image, int, int]:
    """Extrait un aperçu net (max_side px) depuis le niveau pyramidal optimal."""
    meta = zif_meta or read_zif_levels(session, url)
    levels = meta["levels"]
    w0, h0 = levels[0]["w"], levels[0]["h"]

    # Plus petit niveau ayant max(w, h) >= max_side
    chosen = levels[0]
    for lv in reversed(levels):
        if max(lv["w"], lv["h"]) >= max_side:
            chosen = lv
            break

    im = _assemble_region(meta, session, chosen, 0, 0, chosen["w"], chosen["h"], bg=bg)
    if max(im.size) > max_side:
        im.thumbnail((max_side, max_side), Image.LANCZOS)
    return im, w0, h0


def _to_microns(pixelsize: float | None, units: str | None) -> float | None:
    if not pixelsize or pixelsize <= 0:
        return None
    u = (units or "").lower()
    if "nm" in u:
        return pixelsize / 1000.0
    return float(pixelsize)


def extract_poi_view(
    session: requests.Session,
    url: str,
    x: float,
    y: float,
    zoom_pct: float,
    out_w: int = 1200,
    out_h: int = 800,
    pixelsize: float | None = None,
    units: str | None = "µm",
    bg: tuple[int, int, int] = (255, 255, 255),
    zif_meta: dict[str, Any] | None = None,
) -> tuple[Image.Image, dict[str, Any]]:
    """Extrait une vue HD (out_w x out_h) centrée sur un POI (x, y, zoom_pct) avec métriques d'échelle."""
    meta = zif_meta or read_zif_levels(session, url)
    levels = meta["levels"]
    w0, h0 = levels[0]["w"], levels[0]["h"]
    px_um = _to_microns(pixelsize, units)

    if zoom_pct <= 0:
        # Vue d'ensemble complète ajustée dans out_w x out_h sans rognage
        scale_fit = min(out_w / w0, out_h / h0)
        target_w = max(1, min(out_w, round(w0 * scale_fit)))
        target_h = max(1, min(out_h, round(h0 * scale_fit)))
        chosen = levels[0]
        for lv in reversed(levels):
            if lv["w"] >= target_w * 0.95 and lv["h"] >= target_h * 0.95:
                chosen = lv
                break
        im_full = _assemble_region(meta, session, chosen, 0, 0, chosen["w"], chosen["h"], bg=bg)
        im_fit = im_full.resize((target_w, target_h), Image.LANCZOS)
        canvas = Image.new("RGB", (out_w, out_h), bg)
        canvas.paste(im_fit, ((out_w - target_w) // 2, (out_h - target_h) // 2))
        um_per_px = (px_um * (w0 / target_w)) if px_um else None
        return canvas, {
            "w": out_w,
            "h": out_h,
            "orig_w": w0,
            "orig_h": h0,
            "um_per_px": um_per_px,
            "field_width_um": (um_per_px * target_w) if um_per_px else None,
            "zoom_pct": 0.0,
        }

    scale = zoom_pct / 100.0
    vw = out_w / scale
    vh = out_h / scale

    # Si la fenêtre demandée dépasse l'image entière sur au moins un axe,
    # adapter le champ sans déformation ni rognage excessif.
    if vw > w0 or vh > h0:
        fit = min(w0 / out_w, h0 / out_h)
        # si le zoom est trop faible pour couvrir out_w x out_h, on prend le champ entier centré
        scale_fit = min(out_w / w0, out_h / h0)
        target_w = max(1, min(out_w, round(w0 * scale_fit)))
        target_h = max(1, min(out_h, round(h0 * scale_fit)))
        chosen = levels[0]
        for lv in reversed(levels):
            if lv["w"] >= target_w * 0.95 and lv["h"] >= target_h * 0.95:
                chosen = lv
                break
        im_full = _assemble_region(meta, session, chosen, 0, 0, chosen["w"], chosen["h"], bg=bg)
        im_fit = im_full.resize((target_w, target_h), Image.LANCZOS)
        canvas = Image.new("RGB", (out_w, out_h), bg)
        canvas.paste(im_fit, ((out_w - target_w) // 2, (out_h - target_h) // 2))
        um_per_px = (px_um * (w0 / target_w)) if px_um else None
        return canvas, {
            "w": out_w,
            "h": out_h,
            "orig_w": w0,
            "orig_h": h0,
            "um_per_px": um_per_px,
            "field_width_um": (um_per_px * target_w) if um_per_px else None,
            "zoom_pct": zoom_pct,
        }

    x0 = max(0.0, min(w0 - vw, float(x) - vw / 2.0))
    y0 = max(0.0, min(h0 - vh, float(y) - vh / 2.0))
    x1 = x0 + vw
    y1 = y0 + vh

    desired_ratio = out_w / vw
    chosen = levels[0]
    for lv in reversed(levels):
        if (lv["w"] / w0) >= desired_ratio * 0.92:
            chosen = lv
            break

    lv_scale = chosen["w"] / w0
    lx0 = max(0, int(math.floor(x0 * lv_scale)))
    ly0 = max(0, int(math.floor(y0 * lv_scale)))
    lx1 = min(chosen["w"], max(lx0 + 1, int(math.ceil(x1 * lv_scale))))
    ly1 = min(chosen["h"], max(ly0 + 1, int(math.ceil(y1 * lv_scale))))

    region = _assemble_region(meta, session, chosen, lx0, ly0, lx1, ly1, bg=bg)
    im_out = region.resize((out_w, out_h), Image.LANCZOS)
    um_per_px = (px_um * (vw / out_w)) if px_um else None
    return im_out, {
        "w": out_w,
        "h": out_h,
        "orig_w": w0,
        "orig_h": h0,
        "um_per_px": um_per_px,
        "field_width_um": (um_per_px * out_w) if um_per_px else None,
        "zoom_pct": zoom_pct,
    }
