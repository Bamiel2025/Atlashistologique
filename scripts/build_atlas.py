# -*- coding: utf-8 -*-
"""Construit l'application indépendante Atlas_HistologyGuide_Cycle4 :
1. Crawle tous les chapitres Slidebox (21) et EM-Atlas (20) de HistologyGuide.org.
2. Télécharge les métadonnées (ZIF, pixelsize, unités, POIs) avec cache local.
3. Extrait hors ligne toutes les images Slidebox + EM-Atlas (768 px) et toutes les
   vues HD multi-grossissements (1200x800) des 33 unités du Cycle 4.
4. Génère data/cycle4_data.js, data/hg_atlas_data.js et LICENCE_ET_ATTRIBUTIONS.txt.
"""
from __future__ import annotations

import concurrent.futures
import json
import re
import sys
import threading
import time
from pathlib import Path
from typing import Any

from bs4 import BeautifulSoup
from PIL import Image, ImageStat

SCRIPTS_DIR = Path(__file__).resolve().parent
APP_ROOT = SCRIPTS_DIR.parent
ASSETS_C4 = APP_ROOT / "assets" / "cycle4"
ASSETS_SB = APP_ROOT / "assets" / "slidebox"
ASSETS_EM = APP_ROOT / "assets" / "em_atlas"
DATA_DIR = APP_ROOT / "data"
CACHE_PAGES = SCRIPTS_DIR / "cache_pages.json"

for d in (ASSETS_C4, ASSETS_SB, ASSETS_EM, DATA_DIR):
    d.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(SCRIPTS_DIR))
import cycle4_curriculum as c4  # noqa: E402
import zif_reader  # noqa: E402

BASE_URL = "https://histologyguide.com"
PUBLIC_URL = "https://www.HistologyGuide.org"

CHAPTER_FR = {
    "01-introduction": "La cellule",
    "02-epithelium": "Épithéliums",
    "03-connective-tissue": "Tissus conjonctifs",
    "04-muscle-tissue": "Tissu musculaire",
    "05-cartilage-and-bone": "Cartilage et os",
    "06-nervous-tissue": "Tissu nerveux",
    "07-peripheral-blood": "Sang périphérique",
    "08-hematopoiesis": "Hématopoïèse (moelle osseuse)",
    "09-cardiovascular-system": "Appareil cardiovasculaire",
    "10-lymphoid-system": "Système lymphoïde",
    "11-skin": "Peau",
    "12-exocrine-glands": "Glandes exocrines",
    "13-endocrine-glands": "Glandes endocrines",
    "14-gastrointestinal-tract": "Tube digestif",
    "15-liver-and-gallbladder": "Foie et vésicule biliaire",
    "16-urinary-system": "Appareil urinaire",
    "17-respiratory-system": "Appareil respiratoire",
    "18-female-reproductive-system": "Appareil reproducteur féminin",
    "19-male-reproductive-system": "Appareil reproducteur masculin",
    "20-organs-of-special-sense": "Organes des sens",
    "21-look-alikes": "Tissus qui se ressemblent",
}

# Dictionnaire complet de traduction EN -> FR (expressions longues d'abord)
TERMS = [
    ("Simple Squamous Epithelium", "Épithélium simple pavimenteux"),
    ("Simple Cuboidal Epithelium", "Épithélium cubique simple"),
    ("Simple Columnar Epithelium", "Épithélium cylindrique simple"),
    ("Pseudostratified Columnar Epithelium", "Épithélium pseudostratifié cylindrique"),
    ("Stratified Squamous Epithelium", "Épithélium pavimenteux stratifié"),
    ("Stratified Cuboidal Epithelium", "Épithélium cubique stratifié"),
    ("Stratified Columnar Epithelium", "Épithélium cylindrique stratifié"),
    ("Transitional Epithelium", "Épithélium transitionnel"),
    ("Respiratory Epithelium", "Épithélium respiratoire"),
    ("Pavement Epithelium", "Épithélium pavimenteux"),
    ("Connective Tissue Fibers", "Fibres du tissu conjonctif"),
    ("Connective Tissue Proper", "Tissu conjonctif proprement dit"),
    ("Loose Connective Tissue", "Tissu conjonctif lâche"),
    ("Dense Regular Connective Tissue", "Tissu conjonctif dense régulier"),
    ("Dense Irregular Connective Tissue", "Tissu conjonctif dense irrégulier"),
    ("Embryonic Connective Tissue", "Tissu conjonctif embryonnaire"),
    ("Skeletal Muscle Fibers", "Fibres musculaires squelettiques"),
    ("Skeletal Muscle Bands", "Stries du muscle squelettique"),
    ("Skeletal Muscle", "Muscle squelettique"),
    ("Cardiac Muscle", "Muscle cardiaque"),
    ("Smooth Muscle Cell", "Cellule musculaire lisse"),
    ("Smooth Muscle", "Muscle lisse"),
    ("Muscle Bone Junctions", "Jonctions muscle–os"),
    ("Muscle Types", "Types de muscles"),
    ("Teased Muscle", "Fibres musculaires dissociées"),
    ("Cartilage Development", "Développement du cartilage"),
    ("Tooth Development", "Développement dentaire"),
    ("Bone Marrow Smear", "Frottis de moelle osseuse"),
    ("Red Bone Marrow", "Moelle osseuse rouge"),
    ("Bone Marrow", "Moelle osseuse"),
    ("Cancellous and Compact Bone", "Os spongieux et os compact"),
    ("Ground Compact Bone", "Os compact usé"),
    ("Ground Bone", "Os compact usé"),
    ("Bone Development", "Développement de l'os"),
    ("Intramembranous Ossification", "Ossification intramembraneuse"),
    ("Endochondral Ossification", "Ossification endochondrale"),
    ("Heart Valves and Cardiac Skeleton", "Valves et squelette cardiaques"),
    ("Elastic Arteries and Large Veins", "Artères élastiques et grosses veines"),
    ("Muscular Arteries and Medium Veins", "Artères musculaires et veines moyennes"),
    ("Arterioles and Venules", "Artérioles et veinules"),
    ("Purkinje Fibers", "Fibres de Purkinje"),
    ("Purkinje Cells", "Cellules de Purkinje"),
    ("Thick Skin", "Peau épaisse"),
    ("Thin Skin", "Peau fine"),
    ("Hair Follicles", "Follicules pileux"),
    ("Salivary Glands", "Glandes salivaires"),
    ("Salivary Gland", "Glande salivaire"),
    ("Submandibular Gland", "Glande sous-mandibulaire"),
    ("Sublingual Gland", "Glande sublinguale"),
    ("Parotid Gland", "Glande parotide"),
    ("Exocrine Pancreas", "Pancréas exocrine"),
    ("Pancreatic Islets", "Îlots pancréatiques"),
    ("Islet of Langerhans", "Îlot de Langerhans"),
    ("Adrenal Glands", "Glandes surrénales"),
    ("Adrenal Gland", "Glande surrénale"),
    ("Pineal Gland", "Glande pinéale (épiphyse)"),
    ("Pituitary Gland", "Hypophyse"),
    ("Mammary Gland", "Glande mammaire"),
    ("Bile Canaliculi", "Canalicules biliaires"),
    ("Common Bile Duct", "Voie biliaire principale"),
    ("Kupffer Cells", "Cellules de Kupffer"),
    ("Urinary Bladder", "Vessie"),
    ("Nasal and Oral Cavities", "Cavités nasale et buccale"),
    ("Nasal Cavity", "Cavité nasale"),
    ("Fetal Lung", "Poumon fœtal"),
    ("Ductus Deferens", "Canal déférent"),
    ("Seminal Vesicles", "Vésicules séminales"),
    ("Seminal Vesicle", "Vésicule séminale"),
    ("Eyelid and Conjunctiva", "Paupière et conjonctive"),
    ("Cellular Diversity", "Diversité cellulaire"),
    ("Specialized Histological Stains", "Colorations histologiques spéciales"),
    ("H&E Staining", "Coloration H&E"),
    ("Peripheral Nerve", "Nerf périphérique"),
    ("Sensory Nerve Endings", "Terminaisons nerveuses sensorielles"),
    ("Neuromuscular Junction", "Jonction neuromusculaire"),
    ("Dorsal Root Ganglion", "Ganglion rachidien dorsal"),
    ("Sympathetic Ganglion", "Ganglion sympathique"),
    ("Sympathetic Ganglia", "Ganglions sympathiques"),
    ("Parasympathetic Ganglion", "Ganglion parasympathique"),
    ("Spinal Cord", "Moelle épinière"),
    ("Cerebral Cortex", "Cortex cérébral"),
    ("Motor Neuron", "Neurone moteur"),
    ("Pyramidal Neuron", "Neurone pyramidal"),
    ("Venous Valve", "Valve veineuse"),
    ("Vein Valve", "Valve veineuse"),
    ("Atherosclerosis", "Athérosclérose"),
    ("Blood Smear", "Frottis sanguin"),
    ("Blood Cells", "Cellules sanguines"),
    ("Blood Vessels", "Vaisseaux sanguins"),
    ("Blood Vessel", "Vaisseau sanguin"),
    ("White Adipocytes", "Adipocytes blancs"),
    ("Brown Adipocytes", "Adipocytes bruns"),
    ("Adipose Tissue", "Tissu adipeux"),
    ("Brown Fat", "Graisse brune"),
    ("Lymph Nodes", "Ganglions lymphatiques"),
    ("Lymph Node", "Ganglion lymphatique"),
    ("Palatine Tonsil", "Amygdale palatine"),
    ("Hard Palate", "Palais dur"),
    ("Gastroesophageal Junction", "Jonction gastro-œsophagienne"),
    ("Gastroduodenal Junction", "Jonction gastroduodénale"),
    ("Recto-Anal Junction", "Jonction recto-anale"),
    ("Fundic Stomach", "Estomac fundique"),
    ("Cardiac Stomach", "Estomac cardial"),
    ("Small Intestine", "Intestin grêle"),
    ("Large Intestine", "Gros intestin"),
    ("Foliate Papillae", "Papilles foliées"),
    ("Filiform Papillae", "Papilles filiformes"),
    ("Circumvallate Papillae", "Papilles caliciformes"),
    ("Taste Buds", "Bourgeons du goût"),
    ("Taste Bud", "Bourgeon du goût"),
    ("Bowman's Capsule", "Capsule de Bowman"),
    ("Kidney Glomerulus", "Glomérule rénal"),
    ("Renal Tubule", "Tube rénal"),
    ("Renal Corpuscle", "Corpuscule rénal"),
    ("Mature of Graafian Follicle", "Follicule de De Graaf mûr"),
    ("Mature Graafian Follicle", "Follicule de De Graaf mûr"),
    ("Graafian Follicle", "Follicule de De Graaf"),
    ("Primordial Follicle", "Follicule primordial"),
    ("Primary Follicle", "Follicule primaire"),
    ("Corpus Hemorrhagicum", "Corps hémorragique"),
    ("Corpus Luteum", "Corps jaune"),
    ("Umbilical Cord", "Cordon ombilical"),
    ("Seminiferous Tubule", "Tube séminifère"),
    ("Leydig Cell", "Cellule de Leydig"),
    ("Sertoli Cell", "Cellule de Sertoli"),
    ("Nuclear Morphology", "Morphologie du noyau"),
    ("Golgi Apparatus", "Appareil de Golgi"),
    ("Cell Structures", "Structures cellulaires"),
    ("Endoplasmic Reticulum", "Réticulum endoplasmique"),
    ("Inner Ear", "Oreille interne"),
    ("Olfactory Mucosa", "Muqueuse olfactive"),
    ("Uterine Cycle", "Cycle utérin"),
    ("Menstrual Cycle", "Cycle menstruel"),
    ("Proliferative Phase", "Phase proliférative"),
    ("Secretory Phase", "Phase sécrétoire"),
    ("Follicular Phase", "Phase folliculaire"),
    ("Luteal Phase", "Phase lutéale"),
    ("Menstrual Phase", "Phase menstruelle"),
    ("High Magnification of a", "Fort grossissement d'un(e)"),
    ("High Magnification of", "Fort grossissement :"),
    ("Longitudinal and Cross-Section of", "Coupes longitudinale et transversale :"),
    ("Longitudinal Section of", "Coupe longitudinale :"),
    ("Longitudinal Section", "Coupe longitudinale"),
    ("Cross-Section of", "Coupe transversale :"),
    ("Cross Section of", "Coupe transversale :"),
    ("Cross-Section", "Coupe transversale"),
    ("Cross Section", "Coupe transversale"),
    ("Stained with", "coloré par"),
    ("Visualizing", "visualisation de"),
    ("Different Staining Techniques for", "Différentes colorations pour"),
    ("Different Dyes", "différents colorants"),
    ("Summary of", "Récapitulatif :"),
    ("Diagram of", "Schéma :"),
    ("Example of", "Exemple :"),
    ("In the", "dans :"),
    ("Of the", "de"),
    ("And", "et"),
    ("With", "avec"),
    ("In", "dans"),
    ("Of", "de"),
    ("Pituitary", "Hypophyse"),
    ("Thyroid", "Thyroïde"),
    ("Parathyroid", "Parathyroïde"),
    ("Lungs", "Poumons"),
    ("Lung", "Poumon"),
    ("Trachea", "Trachée"),
    ("Larynx", "Larynx"),
    ("Pharynx", "Pharynx"),
    ("Epiglottis", "Épiglotte"),
    ("Bronchiole", "Bronchiole"),
    ("Alveoli", "Alvéoles"),
    ("Alveolus", "Alvéole"),
    ("Tonsils", "Amygdales"),
    ("Tonsil", "Amygdale"),
    ("Spleen", "Rate"),
    ("Thymus", "Thymus"),
    ("Heart", "Cœur"),
    ("Artery", "Artère"),
    ("Arteriole", "Artériole"),
    ("Vein", "Veine"),
    ("Venule", "Veinule"),
    ("Capillaries", "Capillaires"),
    ("Capillary", "Capillaire"),
    ("Kidney", "Rein"),
    ("Glomerulus", "Glomérule"),
    ("Podocytes", "Podocytes"),
    ("Podocyte", "Podocyte"),
    ("Nephrons", "Néphrons"),
    ("Nephron", "Néphron"),
    ("Ureter", "Uretère"),
    ("Bladder", "Vessie"),
    ("Esophagus", "Œsophage"),
    ("Stomach", "Estomac"),
    ("Duodenum", "Duodénum"),
    ("Jejunum", "Jéjunum"),
    ("Ileum", "Iléon"),
    ("Colon", "Côlon"),
    ("Appendix", "Appendice"),
    ("Rectum", "Rectum"),
    ("Tongue", "Langue"),
    ("Liver", "Foie"),
    ("Gallbladder", "Vésicule biliaire"),
    ("Pancreas", "Pancréas"),
    ("Pancreatic", "pancréatique"),
    ("Ovary", "Ovaire"),
    ("Ovaries", "Ovaires"),
    ("Oviduct", "Trompe (oviducte)"),
    ("Oocyte", "Ovocyte"),
    ("Uterus", "Utérus"),
    ("Cervix", "Col de l'utérus"),
    ("Vagina", "Vagin"),
    ("Placenta", "Placenta"),
    ("Testis", "Testicule"),
    ("Testes", "Testicules"),
    ("Epididymis", "Épididyme"),
    ("Prostate", "Prostate"),
    ("Penis", "Pénis"),
    ("Urethra", "Urètre"),
    ("Spermatozoa", "Spermatozoïdes"),
    ("Spermatids", "Spermatides"),
    ("Spermatogonium", "Spermatogonie"),
    ("Sperm", "Spermatozoïde"),
    ("Skin", "Peau"),
    ("Scalp", "Cuir chevelu"),
    ("Epidermis", "Épiderme"),
    ("Dermis", "Derme"),
    ("Brain", "Cerveau"),
    ("Cerebellum", "Cervelet"),
    ("Eye", "Œil"),
    ("Eyelid", "Paupière"),
    ("Retina", "Rétine"),
    ("Lens", "Cristallin"),
    ("Cochlea", "Cochlée"),
    ("Ear", "Oreille"),
    ("Mitosis", "Mitose"),
    ("Nucleus", "Noyau"),
    ("Nuclei", "Noyaux"),
    ("Mitochondria", "Mitochondries"),
    ("Centriole", "Centriole"),
    ("Sarcomere", "Sarcomère"),
    ("Fibroblasts", "Fibroblastes"),
    ("Fibroblast", "Fibroblaste"),
    ("Adipocytes", "Adipocytes"),
    ("Macrophages", "Macrophages"),
    ("Macrophage", "Macrophage"),
    ("Mast Cells", "Mastocytes"),
    ("Mast Cell", "Mastocyte"),
    ("Plasma Cells", "Plasmocytes"),
    ("Plasma Cell", "Plasmocyte"),
    ("Neutrophil", "Neutrophile"),
    ("Eosinophils", "Éosinophiles"),
    ("Eosinophil", "Éosinophile"),
    ("Basophil", "Basophile"),
    ("Lymphocyte", "Lymphocyte"),
    ("Monocyte", "Monocyte"),
    ("Erythrocytes", "Érythrocytes (globules rouges)"),
    ("Granulocytes", "Granulocytes"),
    ("Agranulocytes", "Agranulocytes"),
    ("Platelets", "Plaquettes"),
    ("Platelet", "Plaquette"),
    ("Osteoclasts", "Ostéoclastes"),
    ("Osteoclast", "Ostéoclaste"),
    ("Fibrocartilage", "Fibrocartilage"),
    ("Cartilage", "Cartilage"),
    ("Bone", "Os"),
    ("Tendon", "Tendon"),
    ("Mesentery", "Mésentère"),
    ("Epithelium", "Épithélium"),
    ("Epithelia", "Épithéliums"),
    ("Connective Tissue", "Tissu conjonctif"),
    ("Blood", "Sang"),
    ("Lactating", "en lactation"),
    ("Resting", "au repos"),
    ("Cycling", "en cycle"),
    ("Menopausal", "ménopausique"),
    ("Neonatal", "néonatal"),
    ("Adult", "adulte"),
    ("Fetal", "fœtal"),
    ("Embryo", "embryon"),
    ("Human", "humain"),
    ("Pig", "porc"),
    ("Mammalian Cells", "cellules de mammifère"),
    ("Plant Cells", "cellules végétales"),
    ("Toluidine Blue", "bleu de toluidine"),
    ("Masson's Trichrome", "trichrome de Masson"),
    ("Aldehyde Fuchsin", "fuchsine-aldéhyde"),
    ("Cresyl Violet", "violet de crésyl"),
    ("Golgi's Method", "méthode de Golgi"),
    ("Trypan Blue", "bleu trypan"),
    ("Review", "Révision"),
    ("Quiz", "Quiz"),
    ("Look-Alikes", "Tissus similaires"),
    ("Slide", "Lame"),
]


def translate_fr(text: str) -> str:
    if not text:
        return ""
    out = re.sub(r"\s+", " ", text).strip().rstrip(".")
    if out.isupper() and len(out) > 4:
        out = out.title()
    for en, frz in TERMS:
        out = re.sub(r"\b" + re.escape(en) + r"\b", frz, out, flags=re.I)
    out = re.sub(r"\s+", " ", out).strip()
    return (out[0].upper() + out[1:]) if out else out


def clean_code(href: str) -> str:
    m = re.search(r"/(?:slideview|EM-view|figureview)/([^/]+)/", href)
    if not m:
        return "?"
    slug = m.group(1)
    parts = slug.split("-")
    if len(parts) >= 2 and parts[0].isalpha():
        return f"{parts[0]}-{parts[1]}"
    return parts[0]


def slug_from_href(href: str) -> str:
    m = re.search(r"/(?:slideview|EM-view|figureview)/([^/]+)/", href)
    if m:
        return m.group(1)
    return re.sub(r"[^a-zA-Z0-9_-]+", "-", href).strip("-")


def crawl_slidebox(session) -> list[dict[str, Any]]:
    sb_index = zif_reader.fetch_text(session, f"{BASE_URL}/slidebox/slidebox.html")
    ch_paths = sorted(set(re.findall(r"/slidebox/(\d+-[^\"']+\.html)", sb_index)))
    chapters: list[dict[str, Any]] = []
    for ch_file in ch_paths:
        ch_slug = ch_file[:-5]
        num = ch_slug.split("-")[0]
        html = zif_reader.fetch_text(session, f"{BASE_URL}/slidebox/{ch_file}")
        soup = BeautifulSoup(html, "lxml")

        # Regrouper les liens par href et section
        items_by_href: dict[str, dict[str, Any]] = {}
        order: list[str] = []
        for a in soup.find_all("a", href=re.compile(r"^/(?:slideview|figureview)/")):
            href = a["href"]
            if href not in items_by_href:
                h = a.find_previous(["h2", "h3", "h4"])
                sec_en = re.sub(r"\s+", " ", h.get_text(" ", strip=True)) if h else ch_slug
                if re.match(r"^Chapter\s+\d+", sec_en, re.I):
                    sec_en = "Vue générale"
                items_by_href[href] = {
                    "href": href,
                    "url": BASE_URL + href,
                    "slug": slug_from_href(href),
                    "code": clean_code(href),
                    "sectionEn": sec_en,
                    "sectionFr": translate_fr(sec_en),
                    "alt": "",
                    "label": "",
                    "isFigure": href.startswith("/figureview/"),
                }
                order.append(href)
            rec = items_by_href[href]
            img = a.find("img")
            if img and img.get("alt"):
                rec["alt"] = re.sub(r"\s+", " ", img["alt"]).strip()
            txt = re.sub(r"\s+", " ", a.get_text(" ", strip=True)).strip()
            if txt and not rec["label"]:
                rec["label"] = txt

        items = []
        seen_slug = set()
        for href in order:
            rec = items_by_href[href]
            en_title = rec["alt"] or rec["label"] or rec["slug"]
            if en_title.lower() in ("slide", "lame", "") and rec["label"]:
                en_title = rec["label"]
            rec["en"] = en_title
            rec["fr"] = translate_fr(en_title)
            rec["displayCode"] = rec["label"] or rec["code"]
            if rec["slug"] not in seen_slug:
                seen_slug.add(rec["slug"])
            items.append(rec)

        chapters.append({
            "num": num,
            "slug": ch_slug,
            "fr": CHAPTER_FR.get(ch_slug, translate_fr(ch_slug)),
            "en": ch_slug[3:].replace("-", " ").title(),
            "items": items,
        })
        print(f"  Slidebox {num} ({chapters[-1]['fr']}): {len(items)} entrées")
    return chapters


def crawl_em_atlas(session) -> list[dict[str, Any]]:
    em_index = zif_reader.fetch_text(session, f"{BASE_URL}/EM-atlas/EM-atlas.html")
    ch_paths = sorted(set(re.findall(r"/EM-atlas/(\d+-[^\"']+\.html)", em_index)))
    chapters: list[dict[str, Any]] = []
    for ch_file in ch_paths:
        ch_slug = ch_file[:-5]
        num = ch_slug.split("-")[0]
        html = zif_reader.fetch_text(session, f"{BASE_URL}/EM-atlas/{ch_file}")
        soup = BeautifulSoup(html, "lxml")

        items_by_href: dict[str, dict[str, Any]] = {}
        order: list[str] = []
        for a in soup.find_all("a", href=re.compile(r"^/EM-view/")):
            href = a["href"]
            if href not in items_by_href:
                h = a.find_previous(["h2", "h3", "h4"])
                sec_en = re.sub(r"\s+", " ", h.get_text(" ", strip=True)) if h else ch_slug
                if re.match(r"^Chapter\s+\d+|^Electron", sec_en, re.I):
                    sec_en = CHAPTER_FR.get(ch_slug, ch_slug)
                items_by_href[href] = {
                    "href": href,
                    "url": BASE_URL + href,
                    "slug": slug_from_href(href),
                    "code": clean_code(href),
                    "sectionEn": sec_en,
                    "sectionFr": translate_fr(sec_en),
                    "alt": "",
                    "label": "",
                }
                order.append(href)
            rec = items_by_href[href]
            img = a.find("img")
            if img and img.get("alt"):
                rec["alt"] = re.sub(r"\s+", " ", img["alt"]).strip()
            txt = re.sub(r"\s+", " ", a.get_text(" ", strip=True)).strip()
            if txt and not rec["label"]:
                rec["label"] = txt

        items = []
        for href in order:
            rec = items_by_href[href]
            en_title = rec["alt"] or rec["label"] or rec["slug"]
            rec["en"] = en_title
            rec["fr"] = translate_fr(en_title)
            rec["displayCode"] = rec["label"] or rec["code"]
            items.append(rec)

        if items:
            chapters.append({
                "num": num,
                "slug": ch_slug,
                "fr": CHAPTER_FR.get(ch_slug, translate_fr(ch_slug)),
                "en": ch_slug[3:].replace("-", " ").title(),
                "items": items,
            })
            print(f"  EM-Atlas {num} ({chapters[-1]['fr']}): {len(items)} clichés")
    return chapters


def parse_viewer_page(session, url: str) -> dict[str, Any]:
    html = zif_reader.fetch_text(session, url)
    if "Page Not Found" in html and "zShowImage" not in html:
        return {"url": url, "not_found": True, "files": [], "pois": []}

    # Extraire les chemins .zif (var filenames = [...] ou zShowImage)
    files: list[str] = []
    m_fn = re.search(r"var\s+filenames\s*=\s*\[(.*?)\]", html, re.S)
    if m_fn:
        files = re.findall(r"['\"]([^'\"]+\.zif)['\"]", m_fn.group(1))
    if not files:
        files = re.findall(r"zShowImage\([^,]+,\s*['\"]([^'\"]+\.zif)['\"]", html)
    all_zif_refs = re.findall(r"/(?:slides|figures|EMs)/[^\"'\s<>]+\.zif", html)
    if not files:
        files = list(dict.fromkeys(all_zif_refs))

    # Détecter version colorisée EM (*c.zif)
    color_zif = None
    raw_zif = None
    for z in files + all_zif_refs:
        if z.startswith("/EMs/"):
            if re.search(r"c-[^/]+\.zif$", z) or z.endswith("c.zif"):
                color_zif = z
            else:
                raw_zif = raw_zif or z

    m_px = re.search(r"pixelsize:\s*([0-9.]+)", html)
    m_un = re.search(r"units:\s*['\"]([^'\"]+)['\"]", html)
    m_mag = re.search(r"magnification:\s*([0-9.]+)", html)

    pixelsize = float(m_px.group(1)) if m_px else None
    units = m_un.group(1).replace("&micro;", "µ") if m_un else "µm"
    magnification = float(m_mag.group(1)) if m_mag else None

    soup = BeautifulSoup(html, "lxml")
    pois: list[dict[str, Any]] = []
    for el in soup.find_all(onclick=re.compile(r"zZoomAndPanToView")):
        oc = el.get("onclick", "")
        m = re.search(r"zZoomAndPanToView\(([^)]+)\)", oc)
        if not m:
            continue
        parts = [p.strip().strip("'\"") for p in m.group(1).split(",")]
        if len(parts) < 3:
            continue
        try:
            x = 0.0 if parts[0] == "center" else float(parts[0])
            y = 0.0 if parts[1] == "center" else float(parts[1])
            z = -1.0 if parts[2] == "fit" else float(parts[2])
            page = int(parts[3]) if len(parts) >= 4 else 1
        except ValueError:
            continue
        if x == 0.0 and y == 0.0 and z <= 0:
            continue
        label = re.sub(r"\s+", " ", el.get_text(" ", strip=True)).strip()
        ctx = re.sub(r"\s+", " ", el.parent.get_text(" ", strip=True)).strip()[:220] if el.parent else label
        pois.append({"label": label, "context": ctx, "x": x, "y": y, "zoom": z, "page": page})

    return {
        "url": url,
        "files": files,
        "raw_zif": raw_zif or (files[0] if files else None),
        "color_zif": color_zif,
        "pixelsize": pixelsize,
        "units": units,
        "magnification": magnification,
        "pois": pois,
    }


def _thread_session(local_ns: threading.local):
    if not hasattr(local_ns, "session"):
        local_ns.session = zif_reader.create_session(pool_maxsize=6)
    return local_ns.session


def fetch_all_pages(urls: list[str]) -> dict[str, dict[str, Any]]:
    cache: dict[str, dict[str, Any]] = {}
    if CACHE_PAGES.exists():
        try:
            cache = json.loads(CACHE_PAGES.read_text(encoding="utf-8"))
        except Exception:
            cache = {}

    todo = [u for u in urls if u not in cache or cache[u].get("not_found")]
    if not todo:
        print(f"Cache pages complet ({len(cache)} pages).")
        return cache

    print(f"Récupération des métadonnées de {len(todo)} pages viewer (sur {len(urls)} uniques)...")
    tls = threading.local()
    lock = threading.Lock()
    done = 0

    def worker(u: str) -> tuple[str, dict[str, Any]]:
        s = _thread_session(tls)
        try:
            return u, parse_viewer_page(s, u)
        except Exception as exc:
            return u, {"url": u, "error": str(exc), "files": [], "pois": []}

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for u, info in ex.map(worker, todo):
            with lock:
                cache[u] = info
                done += 1
                if done % 50 == 0 or done == len(todo):
                    print(f"  Pages parsées : {done}/{len(todo)}")
                    CACHE_PAGES.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")

    CACHE_PAGES.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    return cache


def extract_all_overviews(
    jobs: list[dict[str, Any]],
    page_cache: dict[str, dict[str, Any]],
    is_em: bool = False,
) -> dict[str, dict[str, Any]]:
    """Extrait tous les aperçus 768 px manquants dans assets/slidebox ou assets/em_atlas."""
    out_dir = ASSETS_EM if is_em else ASSETS_SB
    bg = (12, 16, 24) if is_em else (255, 255, 255)
    qual = 80 if is_em else 78

    meta_results: dict[str, dict[str, Any]] = {}
    todo: list[tuple[str, str, Path, dict[str, Any]]] = []

    for job in jobs:
        slug = job["slug"]
        dest = out_dir / f"{slug}.jpg"
        pinfo = page_cache.get(job["url"], {})
        zif_rel = None
        if is_em:
            zif_rel = pinfo.get("color_zif") or pinfo.get("raw_zif")
        else:
            files = pinfo.get("files") or []
            zif_rel = files[0] if files else None
            if not zif_rel:
                # Repli direct sur /slides/<slug>.zif si page absente
                zif_rel = f"/slides/{slug}.zif"
        zif_url = BASE_URL + zif_rel

        if dest.exists() and dest.stat().st_size > 2000:
            with Image.open(dest) as im:
                w, h = im.size
            meta_results[slug] = {
                "img": f"assets/{'em_atlas' if is_em else 'slidebox'}/{slug}.jpg",
                "w": w, "h": h,
                "pixelsize": pinfo.get("pixelsize"),
                "units": pinfo.get("units", "µm"),
                "colorized": bool(is_em and pinfo.get("color_zif")),
            }
        else:
            todo.append((slug, zif_url, dest, pinfo))

    if not todo:
        print(f"Aperçus {'EM-Atlas' if is_em else 'Slidebox'} déjà complets ({len(meta_results)} fichiers).")
        return meta_results

    print(f"Extraction de {len(todo)} aperçus {'EM-Atlas' if is_em else 'Slidebox'} (déjà en cache : {len(meta_results)})...")
    tls = threading.local()
    lock = threading.Lock()
    done = 0
    errors: list[str] = []

    def worker(item: tuple[str, str, Path, dict[str, Any]]) -> None:
        nonlocal done
        slug, zif_url, dest, pinfo = item
        s = _thread_session(tls)
        try:
            im, orig_w, orig_h = zif_reader.extract_overview(s, zif_url, max_side=768, bg=bg)
            im.save(dest, format="JPEG", quality=qual, optimize=True, progressive=True)
            w, h = im.size
            um_per_px = None
            if pinfo.get("pixelsize"):
                px_um = pinfo["pixelsize"] / 1000.0 if "nm" in (pinfo.get("units") or "").lower() else pinfo["pixelsize"]
                um_per_px = px_um * (orig_w / w)
            res = {
                "img": f"assets/{'em_atlas' if is_em else 'slidebox'}/{slug}.jpg",
                "w": w, "h": h, "origW": orig_w, "origH": orig_h,
                "umPerPx": um_per_px,
                "colorized": bool(is_em and pinfo.get("color_zif")),
            }
            with lock:
                meta_results[slug] = res
                done += 1
                if done % 25 == 0 or done == len(todo):
                    print(f"  [{'EM' if is_em else 'SB'}] {done}/{len(todo)} extraits")
        except Exception as exc:
            # Si échec sur color_zif, tenter raw_zif
            if is_em and pinfo.get("raw_zif") and not zif_url.endswith(pinfo["raw_zif"]):
                try:
                    raw_url = BASE_URL + pinfo["raw_zif"]
                    im, orig_w, orig_h = zif_reader.extract_overview(s, raw_url, max_side=768, bg=bg)
                    im.save(dest, format="JPEG", quality=qual, optimize=True, progressive=True)
                    w, h = im.size
                    with lock:
                        meta_results[slug] = {
                            "img": f"assets/em_atlas/{slug}.jpg",
                            "w": w, "h": h, "origW": orig_w, "origH": orig_h,
                            "colorized": False,
                        }
                        done += 1
                        return
                except Exception:
                    pass
            with lock:
                errors.append(f"{slug}: {exc}")
                done += 1

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        list(ex.map(worker, todo))

    if errors:
        print(f"  Avertissements extraction ({len(errors)}):", errors[:10])
    return meta_results


def pick_poi(pois: list[dict[str, Any]], patterns: list[str], target_page: int | None = None) -> dict[str, Any] | None:
    pool = [p for p in pois if target_page is None or p["page"] == target_page]
    if not pool:
        pool = pois
    # 1. Correspondance sur le label du lien
    for pat in patterns:
        rx = re.compile(re.escape(pat), re.I)
        for p in pool:
            if rx.search(p["label"]):
                return p
    # 2. Correspondance sur le texte de contexte
    for pat in patterns:
        rx = re.compile(re.escape(pat), re.I)
        for p in pool:
            if rx.search(p["context"]):
                return p
    return pool[0] if pool else None


def extract_cycle4_views(page_cache: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    themes_map = {t["id"]: t for t in c4.THEMES}
    session = zif_reader.create_session(pool_maxsize=8)
    zif_cache: dict[str, dict[str, Any]] = {}
    enriched_units: list[dict[str, Any]] = []

    print(f"Extraction HD (1200x800) des 33 unités Cycle 4...")
    for unit in c4.UNITS:
        th = themes_map[unit["theme"]]
        views_out: list[dict[str, Any]] = []
        for idx, v in enumerate(unit["views"], 1):
            pinfo = page_cache.get(v["url"], {})
            kind = v["kind"]
            fname = f"{unit['id']}_{idx:02d}.jpg"
            dest = ASSETS_C4 / fname
            is_em = kind in ("em", "em_zoom")
            bg = (12, 16, 24) if is_em else (255, 255, 255)

            if is_em:
                zif_rel = (pinfo.get("color_zif") or pinfo.get("raw_zif")) if v.get("pref_color", True) else (pinfo.get("raw_zif") or pinfo.get("color_zif"))
            else:
                files = pinfo.get("files") or []
                page_idx = v.get("page", 1) - 1
                zif_rel = files[page_idx] if 0 <= page_idx < len(files) else (files[0] if files else None)

            if not zif_rel:
                raise RuntimeError(f"ZIF introuvable pour {unit['id']} vue {idx} ({v['url']})")

            zif_url = BASE_URL + zif_rel
            if zif_url not in zif_cache:
                zif_cache[zif_url] = zif_reader.read_zif_levels(session, zif_url)
            zmeta = zif_cache[zif_url]
            w0, h0 = zmeta["levels"][0]["w"], zmeta["levels"][0]["h"]

            # Déterminer x, y, zoom_pct
            if kind == "overview":
                x, y, zoom_pct = w0 / 2.0, h0 / 2.0, -1.0
            elif kind == "em":
                x, y, zoom_pct = w0 / 2.0, h0 / 2.0, -1.0
            elif kind == "em_zoom":
                x, y = w0 * 0.5, h0 * 0.5
                zoom_pct = min(100.0, max(35.0, (1200.0 / (w0 * 0.52)) * 100.0))
            else:
                poi = pick_poi(pinfo.get("pois", []), v.get("match", []), v.get("page"))
                if not poi:
                    x, y, zoom_pct = w0 / 2.0, h0 / 2.0, -1.0
                else:
                    # Si le POI pointe vers une autre page du carousel, utiliser ce .zif !
                    poi_page = poi.get("page", 1) - 1
                    files = pinfo.get("files") or []
                    if not v.get("page") and 0 <= poi_page < len(files) and (BASE_URL + files[poi_page]) != zif_url:
                        zif_url = BASE_URL + files[poi_page]
                        if zif_url not in zif_cache:
                            zif_cache[zif_url] = zif_reader.read_zif_levels(session, zif_url)
                        zmeta = zif_cache[zif_url]
                    x, y = poi["x"], poi["y"]
                    zoom_pct = v.get("zoom_override") or poi["zoom"]

            im, crop_meta = zif_reader.extract_poi_view(
                session, zif_url, x=x, y=y, zoom_pct=zoom_pct,
                out_w=1200, out_h=800,
                pixelsize=pinfo.get("pixelsize"),
                units=pinfo.get("units", "µm"),
                bg=bg, zif_meta=zmeta,
            )

            # Vérifier la variance (éviter les recadrages vides)
            stddev = max(ImageStat.Stat(im).stddev)
            if stddev < 8.0:
                print(f"  [ALERTE] Faible contraste ({stddev:.1f}) sur {fname}, repli vue d'ensemble !")
                im, crop_meta = zif_reader.extract_poi_view(
                    session, zif_url, x=w0 / 2.0, y=h0 / 2.0, zoom_pct=-1.0,
                    out_w=1200, out_h=800,
                    pixelsize=pinfo.get("pixelsize"),
                    units=pinfo.get("units", "µm"),
                    bg=bg, zif_meta=zmeta,
                )

            im.save(dest, format="JPEG", quality=86, optimize=True, progressive=True)

            # URL publique www.HistologyGuide.org
            pub_url = v["url"].replace("https://histologyguide.com", PUBLIC_URL)
            views_out.append({
                "obj": v["obj"],
                "title": v["title"],
                "guide": v["guide"],
                "img": f"assets/cycle4/{fname}",
                "type": "em" if is_em else "optique",
                "w": crop_meta["w"],
                "h": crop_meta["h"],
                "umPerPx": round(crop_meta["um_per_px"], 5) if crop_meta["um_per_px"] else None,
                "sourceUrl": pub_url,
            })

        enriched_units.append({
            "id": unit["id"],
            "num": unit["num"],
            "title": unit["title"],
            "subtitle": unit["subtitle"],
            "theme": unit["theme"],
            "themeLabel": th["label"],
            "themeShort": th["short"],
            "themeColor": th["color"],
            "themeIcon": th["icon"],
            "niveau": unit["niveau"],
            "niveauLabel": unit["niveauLabel"],
            "cours": unit["cours"],
            "keywords": unit["keywords"],
            "quiz": unit["quiz"],
            "hgUrl": unit["hgUrl"].replace("https://histologyguide.com", PUBLIC_URL),
            "hgLabel": unit["hgLabel"],
            "thumb": views_out[0]["img"] if len(views_out) == 1 else (views_out[min(1, len(views_out) - 1)]["img"]),
            "views": views_out,
        })
        print(f"  [{unit['num']}/33] {unit['title']} ({len(views_out)} vues)")
    return enriched_units


def build_licence_file(sb_count: int, em_count: int, c4_views_count: int) -> None:
    text = f"""AUTORISATION D'UTILISATION PÉDAGOGIQUE — HISTOLOGY GUIDE
============================================================

Source des images :
www.HistologyGuide.org
T. Clark Brelje and Robert L. Sorenson
School of Medicine, University of Minnesota, Minneapolis, MN (USA)

Autorisation écrite accordée par Dr. Todd Clark Brelje (Faculty/Retired,
Department of Genetics, Cell Biology and Development, University of Minnesota)
pour l'utilisation des images de Histology Guide dans ce support pédagogique
non commercial destiné aux élèves de SVT (Collège, Cycle 4 : 5e, 4e, 3e).

Contenu intégré hors ligne dans cette application :
- 33 unités pédagogiques SVT Cycle 4 ({c4_views_count} vues HD multi-grossissements)
- Boîte à lames optique complète : 21 chapitres ({sb_count} lames / schémas uniques)
- Atlas de microscopie électronique (EM-Atlas) : {em_count} clichés uniques

Citation recommandée :
"www.HistologyGuide.org, T. Clark Brelje and Robert L. Sorenson, School of Medicine,
University of Minnesota, Minneapolis, MN"
"""
    (APP_ROOT / "LICENCE_ET_ATTRIBUTIONS.txt").write_text(text, encoding="utf-8")


def main() -> None:
    t0 = time.time()
    session = zif_reader.create_session(pool_maxsize=8)

    print("1. Crawl des chapitres Slidebox et EM-Atlas...")
    sb_chapters = crawl_slidebox(session)
    em_chapters = crawl_em_atlas(session)

    # Rassembler toutes les URLs uniques à parser
    all_urls: list[str] = []
    sb_unique_jobs: dict[str, dict[str, Any]] = {}
    em_unique_jobs: dict[str, dict[str, Any]] = {}

    for ch in sb_chapters:
        for it in ch["items"]:
            all_urls.append(it["url"])
            sb_unique_jobs.setdefault(it["slug"], it)
    for ch in em_chapters:
        for it in ch["items"]:
            all_urls.append(it["url"])
            em_unique_jobs.setdefault(it["slug"], it)
    for u in c4.UNITS:
        for v in u["views"]:
            all_urls.append(v["url"])

    all_urls = list(dict.fromkeys(all_urls))
    print(f"Total URLs uniques à analyser : {len(all_urls)}")
    page_cache = fetch_all_pages(all_urls)

    print("2. Extraction des aperçus Slidebox complets...")
    sb_meta = extract_all_overviews(list(sb_unique_jobs.values()), page_cache, is_em=False)

    print("3. Extraction des aperçus EM-Atlas complets...")
    em_meta = extract_all_overviews(list(em_unique_jobs.values()), page_cache, is_em=True)

    print("4. Extraction des vues HD Cycle 4...")
    c4_units = extract_cycle4_views(page_cache)

    # Assembler data/cycle4_data.js
    c4_payload = {
        "citationShort": "www.HistologyGuide.org",
        "citationFull": "www.HistologyGuide.org, T. Clark Brelje and Robert L. Sorenson, School of Medicine, University of Minnesota, Minneapolis, MN",
        "themes": c4.THEMES,
        "lexique": c4.LEXIQUE,
        "units": c4_units,
    }
    (DATA_DIR / "cycle4_data.js").write_text(
        "window.CYCLE4_DATA = " + json.dumps(c4_payload, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )

    # Assembler data/hg_atlas_data.js
    def pack_chapters(chapters: list[dict[str, Any]], meta_map: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
        out = []
        for ch in chapters:
            items_out = []
            for it in ch["items"]:
                m = meta_map.get(it["slug"])
                if not m:
                    continue
                items_out.append({
                    "slug": it["slug"],
                    "code": it["displayCode"],
                    "fr": it["fr"],
                    "en": it["en"],
                    "secFr": it["sectionFr"],
                    "secEn": it["sectionEn"],
                    "img": m["img"],
                    "w": m["w"],
                    "h": m["h"],
                    "umPerPx": round(m["umPerPx"], 5) if m.get("umPerPx") else None,
                    "colorized": bool(m.get("colorized", False)),
                    "isFigure": bool(it.get("isFigure", False)),
                    "url": it["url"].replace("https://histologyguide.com", PUBLIC_URL),
                })
            if items_out:
                out.append({
                    "num": ch["num"],
                    "slug": ch["slug"],
                    "fr": ch["fr"],
                    "en": ch["en"],
                    "items": items_out,
                })
        return out

    sb_packed = pack_chapters(sb_chapters, sb_meta)
    em_packed = pack_chapters(em_chapters, em_meta)

    atlas_payload = {
        "slidebox": sb_packed,
        "emAtlas": em_packed,
        "stats": {
            "slideboxUnique": len(sb_meta),
            "emUnique": len(em_meta),
            "slideboxEntries": sum(len(c["items"]) for c in sb_packed),
            "emEntries": sum(len(c["items"]) for c in em_packed),
        },
    }
    (DATA_DIR / "hg_atlas_data.js").write_text(
        "window.HG_ATLAS_DATA = " + json.dumps(atlas_payload, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )

    total_c4_views = sum(len(u["views"]) for u in c4_units)
    build_licence_file(len(sb_meta), len(em_meta), total_c4_views)

    print(
        f"\nTERMINÉ en {time.time() - t0:.1f}s : "
        f"{len(c4_units)} unités Cycle 4 ({total_c4_views} vues HD), "
        f"{len(sb_meta)} lames Slidebox, {len(em_meta)} clichés EM-Atlas."
    )


if __name__ == "__main__":
    main()
