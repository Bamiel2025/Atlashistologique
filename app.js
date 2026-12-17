(function () {
  "use strict";

  const C4 = window.CYCLE4_DATA || { themes: [], lexique: [], units: [], citationFull: "www.HistologyGuide.org" };
  const HG = window.HG_ATLAS_DATA || { slidebox: [], emAtlas: [], stats: {} };
  const STORE_KEY = "hg-cycle4-atlas-v2";

  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => Array.from(document.querySelectorAll(sel));

  const SYNONYMS = {
    microbe: ["globule blanc", "phagocyte", "lymphocyte", "peau", "ganglion", "trachée", "cils"],
    maladie: ["globule blanc", "ganglion", "peau", "immunité", "athérosclérose"],
    defendre: ["immunité", "globule blanc", "ganglion", "peau", "thymus"],
    defense: ["immunité", "globule blanc", "ganglion", "peau", "thymus"],
    respirer: ["poumon", "alvéole", "trachée", "cils"],
    souffle: ["poumon", "alvéole", "trachée"],
    air: ["poumon", "alvéole", "trachée"],
    oxygene: ["poumon", "globule rouge", "muscle cardiaque", "artère"],
    dioxygene: ["poumon", "globule rouge", "muscle cardiaque"],
    coeur: ["cardiaque", "artère", "veine", "sang", "athérosclérose"],
    sang: ["frottis", "globule rouge", "globule blanc", "artère", "veine", "rein", "moelle"],
    regles: ["utérus", "muqueuse", "ovaire"],
    bebe: ["utérus", "ovaire", "testicule", "ovule", "spermatozoïde", "placenta"],
    grossesse: ["placenta", "utérus", "ovaire"],
    manger: ["intestin", "villosité", "estomac", "foie", "pancréas"],
    digerer: ["intestin", "villosité", "estomac", "foie", "pancréas"],
    bouger: ["muscle", "nerf", "neurone", "cervelet", "os"],
    cerveau: ["cerveau", "cortex", "cervelet", "neurone", "synapse", "moelle"],
    oeil: ["œil", "rétine", "lumière", "vision"],
    entendre: ["oreille", "cochlée", "son"],
    bruit: ["oreille", "cochlée", "surdité"],
    pipi: ["rein", "glomérule", "urine"],
    urine: ["rein", "glomérule"],
    sucre: ["pancréas", "îlot", "foie", "insuline"],
    tabac: ["trachée", "poumon", "athérosclérose", "placenta"],
    plante: ["végétal", "oignon", "racine", "paroi"],
    adn: ["noyau", "chromosome", "mitose"],
    plaie: ["peau", "épiderme", "plaquette", "phagocyte"]
  };

  function norm(s) {
    return String(s || "")
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase();
  }

  function esc(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  // Persistance élève
  let store = { solved: [], bestQuiz: {}, dys: false, proj: false };
  try {
    const raw = JSON.parse(localStorage.getItem(STORE_KEY) || "null");
    if (raw && typeof raw === "object") {
      store.solved = Array.isArray(raw.solved) ? raw.solved : [];
      store.bestQuiz = raw.bestQuiz && typeof raw.bestQuiz === "object" ? raw.bestQuiz : {};
      store.dys = !!raw.dys;
      store.proj = !!raw.proj;
    }
  } catch (_) {}

  function saveStore() {
    try {
      localStorage.setItem(STORE_KEY, JSON.stringify(store));
    } catch (_) {}
  }

  function updateProgressUI() {
    const total = C4.units.length || 33;
    const n = store.solved.filter((id) => C4.units.some((u) => u.id === id)).length;
    $("#progressText").textContent = `${n} / ${total}`;
  }

  // État global de l'interface
  const state = {
    tab: "cycle4",
    c4Lvl: "all",
    c4Theme: "all",
    c4Query: "",
    c4Filtered: [],
    scopeUnitIdx: 0,
    scopeViewIdx: 0,
    scopeZoom: 1,
    scopePanX: 0,
    scopePanY: 0,

    atlasCol: "slidebox",
    atlasCh: "all",
    atlasQuery: "",
    atlasLimit: 48,
    atlasFiltered: [],
    lbIdx: 0,
    lbZoom: 1,
    lbPanX: 0,
    lbPanY: 0,

    quiz: null
  };

  // ==================== NAVIGATION ONGLETS & PREFERENCES ====================
  function setTab(tabId) {
    state.tab = tabId;
    $$(".tab").forEach((b) => {
      const on = b.dataset.tab === tabId;
      b.classList.toggle("active", on);
      b.setAttribute("aria-selected", on ? "true" : "false");
    });
    $$(".panel").forEach((p) => {
      p.classList.toggle("active", p.id === `panel-${tabId}`);
    });
  }

  $$(".tab").forEach((btn) => {
    btn.addEventListener("click", () => setTab(btn.dataset.tab));
  });

  function applyPrefs() {
    document.body.classList.toggle("dys", store.dys);
    $("#dysBtn").setAttribute("aria-pressed", store.dys ? "true" : "false");
    document.body.classList.toggle("proj-mode", store.proj);
    $("#projModeBtn").setAttribute("aria-pressed", store.proj ? "true" : "false");
  }

  $("#dysBtn").addEventListener("click", () => {
    store.dys = !store.dys;
    applyPrefs();
    saveStore();
  });

  $("#projModeBtn").addEventListener("click", () => {
    store.proj = !store.proj;
    applyPrefs();
    saveStore();
    $("#profFeedback").textContent = store.proj
      ? "Mode projection activé : scène microscope agrandie."
      : "Mode projection désactivé.";
  });

  $("#resetProgressBtn").addEventListener("click", () => {
    store.solved = [];
    store.bestQuiz = {};
    saveStore();
    updateProgressUI();
    renderC4Grid();
    renderQuizBest();
    $("#profFeedback").textContent = "Progression élève réinitialisée.";
  });

  // ==================== ONGLET 1 : LAMES CYCLE 4 ====================
  function filterC4Units() {
    const q = norm(state.c4Query.trim());
    const words = q ? q.split(/\s+/) : [];
    return C4.units.filter((u) => {
      if (state.c4Lvl !== "all" && !u.niveau.includes(state.c4Lvl)) return false;
      if (state.c4Theme !== "all" && u.theme !== state.c4Theme) return false;
      if (!words.length) return true;
      const hay = norm(
        [
          u.num,
          u.title,
          u.subtitle,
          u.themeLabel,
          u.niveauLabel,
          u.cours,
          ...(u.keywords || []),
          ...(u.views || []).map((v) => v.title + " " + v.guide)
        ].join(" ")
      );
      return words.every((w) => {
        if (hay.includes(w)) return true;
        const syns = SYNONYMS[w] || [];
        return syns.some((s) => hay.includes(norm(s)));
      });
    });
  }

  function renderThemeChips() {
    const lvlPool = C4.units.filter((u) => state.c4Lvl === "all" || u.niveau.includes(state.c4Lvl));
    const chips = [
      `<button class="t-chip ${state.c4Theme === "all" ? "active" : ""}" style="${
        state.c4Theme === "all" ? "background:#16221d" : ""
      }" data-theme="all">Toutes (${lvlPool.length})</button>`
    ];
    C4.themes.forEach((th) => {
      const cnt = lvlPool.filter((u) => u.theme === th.id).length;
      if (cnt === 0 && state.c4Lvl !== "all") return;
      const on = state.c4Theme === th.id;
      chips.push(
        `<button class="t-chip ${on ? "active" : ""}" style="${on ? "background:" + th.color : ""}" data-theme="${th.id}">` +
          `<span class="dot" style="background:${on ? "#fff" : th.color}"></span>${th.icon} ${esc(th.short)} (${cnt})</button>`
      );
    });
    const box = $("#themeChips");
    box.innerHTML = chips.join("");
    box.querySelectorAll(".t-chip").forEach((b) => {
      b.addEventListener("click", () => {
        state.c4Theme = b.dataset.theme;
        renderThemeChips();
        renderC4Grid();
      });
    });
  }

  function renderC4Grid() {
    state.c4Filtered = filterC4Units();
    const list = state.c4Filtered;
    $("#c4Count").textContent = `${list.length} lame${list.length > 1 ? "s" : ""}`;
    $("#c4Empty").hidden = list.length > 0;

    const grid = $("#c4Grid");
    grid.innerHTML = list
      .map((u, idx) => {
        const hasEm = u.views.some((v) => v.type === "em");
        const solved = store.solved.includes(u.id);
        return (
          `<button class="c4-card" type="button" data-idx="${idx}">` +
          `<div class="card-thumb">` +
          `<img src="${esc(u.thumb)}" alt="${esc(u.title)}"${idx >= 12 ? ' loading="lazy"' : ""}>` +
          `<span class="badge-tl">${esc(u.niveauLabel)}</span>` +
          `<span class="badge-tr">${u.views.length} zooms${hasEm ? " + ME" : ""}</span>` +
          (solved ? `<span class="badge-done">⭐ Validée</span>` : "") +
          `</div>` +
          `<div class="card-body">` +
          `<div class="card-meta">` +
          `<span class="card-num">LAME ${esc(u.num)}</span>` +
          `<span class="card-theme-tag" style="background:${esc(u.themeColor)}">${u.themeIcon} ${esc(u.themeShort)}</span>` +
          `</div>` +
          `<h3>${esc(u.title)}</h3>` +
          `<p>${esc(u.subtitle)}</p>` +
          `</div>` +
          `</button>`
        );
      })
      .join("");

    grid.querySelectorAll(".c4-card").forEach((card) => {
      card.addEventListener("click", () => {
        openScopeByUnit(list[Number(card.dataset.idx)].id, 0);
      });
    });
  }

  $$(".lvl-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.c4Lvl = btn.dataset.lvl;
      $$(".lvl-btn").forEach((b) => b.classList.toggle("active", b === btn));
      renderThemeChips();
      renderC4Grid();
    });
  });

  $("#c4Search").addEventListener("input", (e) => {
    state.c4Query = e.target.value;
    $("#c4Clear").hidden = !state.c4Query;
    renderC4Grid();
  });
  $("#c4Clear").addEventListener("click", () => {
    $("#c4Search").value = "";
    state.c4Query = "";
    $("#c4Clear").hidden = true;
    renderC4Grid();
  });
  $("#c4ResetFilters").addEventListener("click", () => {
    state.c4Lvl = "all";
    state.c4Theme = "all";
    state.c4Query = "";
    $("#c4Search").value = "";
    $("#c4Clear").hidden = true;
    $$(".lvl-btn").forEach((b) => b.classList.toggle("active", b.dataset.lvl === "all"));
    renderThemeChips();
    renderC4Grid();
  });

  // ==================== BARRE D'ECHELLE SCIENTIFIQUE ====================
  const SCALE_STEPS_UM = [20000, 10000, 5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1, 0.5, 0.2, 0.1, 0.05];

  function formatScaleLabel(um) {
    if (um >= 1000) return `${um / 1000} mm`;
    if (um >= 1) return `${um} µm`;
    return `${Math.round(um * 1000)} nm`;
  }

  function updateScaleHud(imgEl, umPerPx, zoom, hudEl, lineEl, labelEl) {
    if (!umPerPx || umPerPx <= 0 || !imgEl.naturalWidth || !imgEl.clientWidth) {
      hudEl.hidden = true;
      return;
    }
    const baseRatio = imgEl.clientWidth / imgEl.naturalWidth;
    const effectiveUmPerPx = umPerPx / (baseRatio * zoom);
    let chosenUm = SCALE_STEPS_UM[SCALE_STEPS_UM.length - 1];
    let barPx = 0;
    for (const step of SCALE_STEPS_UM) {
      const px = step / effectiveUmPerPx;
      if (px >= 54 && px <= 140) {
        chosenUm = step;
        barPx = px;
        break;
      }
    }
    if (barPx === 0) {
      let bestDiff = Infinity;
      for (const step of SCALE_STEPS_UM) {
        const px = step / effectiveUmPerPx;
        const diff = Math.abs(px - 90);
        if (diff < bestDiff && px >= 24 && px <= 200) {
          bestDiff = diff;
          chosenUm = step;
          barPx = px;
        }
      }
    }
    if (barPx <= 0) {
      hudEl.hidden = true;
      return;
    }
    lineEl.style.width = `${Math.round(barPx)}px`;
    labelEl.textContent = formatScaleLabel(chosenUm);
    hudEl.hidden = false;
  }

  // Utilitaire générique Pan & Zoom pour une scène
  function attachZoomPan(stageEl, imgEl, getState, setState, onTransform) {
    let dragging = false;
    let startX = 0;
    let startY = 0;
    let basePanX = 0;
    let basePanY = 0;

    stageEl.addEventListener("pointerdown", (e) => {
      if (e.target.closest("button")) return;
      dragging = true;
      stageEl.classList.add("dragging");
      stageEl.setPointerCapture(e.pointerId);
      const st = getState();
      startX = e.clientX;
      startY = e.clientY;
      basePanX = st.panX;
      basePanY = st.panY;
    });

    stageEl.addEventListener("pointermove", (e) => {
      if (!dragging) return;
      const dx = e.clientX - startX;
      const dy = e.clientY - startY;
      setState({ panX: basePanX + dx, panY: basePanY + dy });
      onTransform();
    });

    const endDrag = () => {
      dragging = false;
      stageEl.classList.remove("dragging");
    };
    stageEl.addEventListener("pointerup", endDrag);
    stageEl.addEventListener("pointercancel", endDrag);

    stageEl.addEventListener(
      "wheel",
      (e) => {
        e.preventDefault();
        const st = getState();
        const factor = e.deltaY < 0 ? 1.18 : 1 / 1.18;
        const nextZoom = Math.min(3.5, Math.max(0.5, Number((st.zoom * factor).toFixed(2))));
        setState({ zoom: nextZoom });
        onTransform();
      },
      { passive: false }
    );

    stageEl.addEventListener("dblclick", (e) => {
      if (e.target.closest("button")) return;
      const st = getState();
      if (st.zoom > 1.2) {
        setState({ zoom: 1, panX: 0, panY: 0 });
      } else {
        setState({ zoom: 2, panX: 0, panY: 0 });
      }
      onTransform();
    });
  }

  // ==================== MODALE 1 : MICROSCOPE VIRTUEL CYCLE 4 ====================
  function openScopeByUnit(unitId, viewIdx = 0) {
    let idx = state.c4Filtered.findIndex((u) => u.id === unitId);
    if (idx < 0) {
      state.c4Filtered = C4.units.slice();
      idx = state.c4Filtered.findIndex((u) => u.id === unitId);
    }
    state.scopeUnitIdx = Math.max(0, idx);
    state.scopeViewIdx = viewIdx;
    renderScope();
    $("#scopeModal").hidden = false;
    document.body.style.overflow = "hidden";
  }

  function closeScope() {
    $("#scopeModal").hidden = true;
    document.body.style.overflow = "";
    if (document.fullscreenElement) {
      document.exitFullscreen().catch(() => {});
    }
  }

  function applyScopeTransform() {
    const img = $("#scopeImg");
    img.style.transform = `translate(${state.scopePanX}px, ${state.scopePanY}px) scale(${state.scopeZoom})`;
    $("#zoomReadout").textContent = `${Math.round(state.scopeZoom * 100)} %`;
    const unit = state.c4Filtered[state.scopeUnitIdx];
    const view = unit && unit.views[state.scopeViewIdx];
    if (view) {
      updateScaleHud(img, view.umPerPx, state.scopeZoom, $("#scaleHud"), $("#scaleBarLine"), $("#scaleBarLabel"));
    }
  }

  function selectScopeView(viewIdx) {
    const unit = state.c4Filtered[state.scopeUnitIdx];
    if (!unit) return;
    state.scopeViewIdx = Math.max(0, Math.min(unit.views.length - 1, viewIdx));
    state.scopeZoom = 1;
    state.scopePanX = 0;
    state.scopePanY = 0;

    const view = unit.views[state.scopeViewIdx];
    const img = $("#scopeImg");
    img.onload = () => applyScopeTransform();
    img.src = view.img;
    img.alt = `${unit.title} — ${view.title}`;

    $("#stageCaption").innerHTML = `<strong>${esc(view.obj)} · ${esc(view.title)}</strong> — ${esc(view.guide)}`;
    $("#scopeHgLink").href = view.sourceUrl || unit.hgUrl;

    $$("#turretBar .obj-btn").forEach((b, i) => {
      const on = i === state.scopeViewIdx;
      b.classList.toggle("active", on);
      b.setAttribute("aria-selected", on ? "true" : "false");
    });
    $$("#guideSteps .g-step").forEach((s, i) => {
      s.classList.toggle("active", i === state.scopeViewIdx);
    });

    applyScopeTransform();
  }

  function renderScope() {
    const list = state.c4Filtered;
    const unit = list[state.scopeUnitIdx];
    if (!unit) return;

    $("#scopeLvl").textContent = unit.niveauLabel;
    $("#scopeTheme").textContent = `${unit.themeIcon} ${unit.themeShort}`;
    $("#scopeTheme").style.background = unit.themeColor;
    $("#scopeTitle").textContent = `${unit.num}. ${unit.title}`;
    $("#scopeStep").textContent = `${state.scopeUnitIdx + 1} / ${list.length}`;

    // Barillet d'objectifs
    $("#turretBar").innerHTML = unit.views
      .map(
        (v, i) =>
          `<button class="obj-btn ${i === state.scopeViewIdx ? "active" : ""}" role="tab" aria-selected="${
            i === state.scopeViewIdx ? "true" : "false"
          }" data-v="${i}">${esc(v.obj)}</button>`
      )
      .join("");
    $$("#turretBar .obj-btn").forEach((b) => {
      b.addEventListener("click", () => selectScopeView(Number(b.dataset.v)));
    });

    // Étapes guidées
    $("#guideSteps").innerHTML = unit.views
      .map(
        (v, i) =>
          `<button class="g-step ${i === state.scopeViewIdx ? "active" : ""}" type="button" data-v="${i}">` +
          `<span class="g-num">${i + 1}</span>` +
          `<span class="g-txt"><strong>${esc(v.obj)} — ${esc(v.title)}</strong><span>${esc(v.guide)}</span></span>` +
          `</button>`
      )
      .join("");
    $$("#guideSteps .g-step").forEach((b) => {
      b.addEventListener("click", () => selectScopeView(Number(b.dataset.v)));
    });

    $("#scopeCours").innerHTML = unit.cours;

    // Mini-quiz
    renderMiniQuiz(unit);
    selectScopeView(state.scopeViewIdx);
  }

  function renderMiniQuiz(unit) {
    const q = unit.quiz;
    const box = $("#miniQuizBox");
    const alreadySolved = store.solved.includes(unit.id);
    const shuffledChoices = q.choices.map((c, idx) => ({ text: c, isRight: idx === q.answerIndex }));
    const ordered = shuffle(shuffledChoices);

    box.innerHTML =
      `<h3>✅ Mini-quiz de la lame ${alreadySolved ? "⭐" : ""}</h3>` +
      `<p class="mq-q">${esc(q.question)}</p>` +
      `<div class="mq-choices">` +
      ordered
        .map(
          (ch, idx) =>
            `<button class="mq-btn" type="button" data-right="${ch.isRight ? "1" : "0"}" data-i="${idx}">${esc(ch.text)}</button>`
        )
        .join("") +
      `</div>` +
      `<p class="mq-exp" id="mqExp" hidden></p>`;

    box.querySelectorAll(".mq-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const isRight = btn.dataset.right === "1";
        box.querySelectorAll(".mq-btn").forEach((b) => {
          b.disabled = true;
          if (b.dataset.right === "1") b.classList.add("ok");
        });
        if (!isRight) btn.classList.add("ko");
        const exp = $("#mqExp");
        exp.hidden = false;
        exp.textContent = (isRight ? "Bravo ! " : "Pas tout à fait : ") + q.explanation;

        if (isRight && !store.solved.includes(unit.id)) {
          store.solved.push(unit.id);
          saveStore();
          updateProgressUI();
          renderC4Grid();
          box.querySelector("h3").textContent = "✅ Mini-quiz de la lame ⭐";
        }
      });
    });
  }

  attachZoomPan(
    $("#opticStage"),
    $("#scopeImg"),
    () => ({ zoom: state.scopeZoom, panX: state.scopePanX, panY: state.scopePanY }),
    (upd) => {
      if (upd.zoom !== undefined) state.scopeZoom = upd.zoom;
      if (upd.panX !== undefined) state.scopePanX = upd.panX;
      if (upd.panY !== undefined) state.scopePanY = upd.panY;
    },
    applyScopeTransform
  );

  $("#zoomInBtn").addEventListener("click", () => {
    state.scopeZoom = Math.min(3.5, Number((state.scopeZoom * 1.25).toFixed(2)));
    applyScopeTransform();
  });
  $("#zoomOutBtn").addEventListener("click", () => {
    state.scopeZoom = Math.max(0.5, Number((state.scopeZoom / 1.25).toFixed(2)));
    applyScopeTransform();
  });
  $("#zoomResetBtn").addEventListener("click", () => {
    state.scopeZoom = 1;
    state.scopePanX = 0;
    state.scopePanY = 0;
    applyScopeTransform();
  });
  $("#scopeFsBtn").addEventListener("click", () => {
    const el = $("#opticStage");
    if (!document.fullscreenElement) {
      el.requestFullscreen?.().catch(() => {});
    } else {
      document.exitFullscreen?.().catch(() => {});
    }
  });

  $("#scopePrev").addEventListener("click", () => {
    const n = state.c4Filtered.length;
    state.scopeUnitIdx = (state.scopeUnitIdx - 1 + n) % n;
    state.scopeViewIdx = 0;
    renderScope();
  });
  $("#scopeNext").addEventListener("click", () => {
    const n = state.c4Filtered.length;
    state.scopeUnitIdx = (state.scopeUnitIdx + 1) % n;
    state.scopeViewIdx = 0;
    renderScope();
  });
  $("#scopeClose").addEventListener("click", closeScope);
  $("#scopeModal").addEventListener("click", (e) => {
    if (e.target === $("#scopeModal")) closeScope();
  });

  $("#scopePrintBtn").addEventListener("click", () => {
    const unit = state.c4Filtered[state.scopeUnitIdx];
    const view = unit.views[state.scopeViewIdx];
    $("#printSheet").innerHTML =
      `<h1>Fiche SVT Cycle 4 (${esc(unit.niveauLabel)}) — ${esc(unit.num)}. ${esc(unit.title)}</h1>` +
      `<div class="p-meta">${esc(unit.themeLabel)} · Objectif affiché : <b>${esc(view.obj)} — ${esc(view.title)}</b></div>` +
      `<img src="${esc(view.img)}" alt="${esc(unit.title)}">` +
      `<div class="p-box"><strong>🧭 Points d'observation :</strong><ul>` +
      unit.views.map((v) => `<li><b>${esc(v.obj)} (${esc(v.title)}) :</b> ${esc(v.guide)}</li>`).join("") +
      `</ul></div>` +
      `<div class="p-box"><strong>💡 À retenir pour le cours :</strong><p style="margin:6px 0 0">${unit.cours}</p></div>` +
      `<div class="p-credit">Source des images : ${esc(C4.citationFull)} · Lien : ${esc(view.sourceUrl)}</div>`;
    window.print();
  });

  // ==================== ONGLET 2 : QUIZ & DEFIS ====================
  function renderQuizBest() {
    const bv = store.bestQuiz.visual;
    const bc = store.bestQuiz.course;
    const parts = [];
    if (bv) parts.push(`🔎 Visuel : ${bv.score}/${bv.total}`);
    if (bc) parts.push(`🧠 Cours : ${bc.score}/${bc.total}`);
    $("#quizBestBox").textContent = parts.length ? "Meilleurs scores — " + parts.join(" · ") : "Prêt pour un premier défi ?";
  }

  function startQuiz() {
    const mode = $("#quizMode").value;
    const lvl = $("#quizLevel").value;
    const pool = C4.units.filter((u) => lvl === "all" || u.niveau.includes(lvl));
    const chosen = shuffle(pool).slice(0, Math.min(8, pool.length));

    const questions = chosen.map((u) => {
      if (mode === "visual") {
        const view = u.views[Math.min(1, u.views.length - 1)];
        const distractors = shuffle(C4.units.filter((x) => x.id !== u.id)).slice(0, 3);
        const choices = shuffle([u, ...distractors]).map((x) => ({
          label: x.title,
          isRight: x.id === u.id
        }));
        return {
          unit: u,
          img: view.img,
          prompt: "Quelle structure ou quel organe observe-t-on sur cette lame ?",
          choices,
          explanation: `${u.title} (${u.niveauLabel}) : ${view.guide}`
        };
      }
      const view = u.views[Math.min(1, u.views.length - 1)];
      const choices = shuffle(
        u.quiz.choices.map((c, idx) => ({ label: c, isRight: idx === u.quiz.answerIndex }))
      );
      return {
        unit: u,
        img: view.img,
        prompt: u.quiz.question,
        choices,
        explanation: u.quiz.explanation
      };
    });

    state.quiz = { mode, lvl, idx: 0, score: 0, questions };
    renderQuizQuestion();
  }

  function renderQuizQuestion() {
    const qz = state.quiz;
    const stage = $("#quizStage");
    if (!qz) {
      stage.innerHTML = `<p class="muted-p">Choisis un mode ci-dessus puis clique sur <b>Lancer une série</b>.</p>`;
      return;
    }

    if (qz.idx >= qz.questions.length) {
      const total = qz.questions.length;
      const prev = store.bestQuiz[qz.mode];
      if (!prev || qz.score > prev.score) {
        store.bestQuiz[qz.mode] = { score: qz.score, total };
        saveStore();
        renderQuizBest();
      }
      const pct = Math.round((qz.score / total) * 100);
      stage.innerHTML =
        `<div class="pedago-box" style="text-align:center;padding:28px">` +
        `<h3 style="font-size:1.35rem;margin-bottom:8px">Série terminée : ${qz.score} / ${total} (${pct} %)</h3>` +
        `<p class="muted-p">${pct >= 75 ? "Excellent travail d'observation !" : "Continue à explorer les lames au microscope pour progresser."}</p>` +
        `<button class="primary-btn" id="quizRestartBtn" type="button">Rejouer une nouvelle série</button>` +
        `</div>`;
      $("#quizRestartBtn").addEventListener("click", startQuiz);
      return;
    }

    const q = qz.questions[qz.idx];
    const pct = Math.round((qz.idx / qz.questions.length) * 100);
    stage.innerHTML =
      `<div class="quiz-progress-bar"><div class="quiz-progress-fill" style="width:${pct}%"></div></div>` +
      `<div class="quiz-card-active">` +
      `<div class="quiz-photo"><img src="${esc(q.img)}" alt="Lame à identifier"></div>` +
      `<div>` +
      `<div style="font-size:0.82rem;font-weight:800;color:var(--muted);margin-bottom:6px">Question ${qz.idx + 1} / ${qz.questions.length} · Score : ${qz.score}</div>` +
      `<h3 style="margin:0;font-size:1.1rem">${esc(q.prompt)}</h3>` +
      `<div class="quiz-choices">` +
      q.choices
        .map(
          (ch, i) =>
            `<button class="q-choice" type="button" data-right="${ch.isRight ? "1" : "0"}" data-i="${i}">${esc(ch.label)}</button>`
        )
        .join("") +
      `</div>` +
      `<div id="qFbBox" hidden></div>` +
      `</div>` +
      `</div>`;

    stage.querySelectorAll(".q-choice").forEach((btn) => {
      btn.addEventListener("click", () => {
        const ok = btn.dataset.right === "1";
        if (ok) qz.score += 1;
        stage.querySelectorAll(".q-choice").forEach((b) => {
          b.disabled = true;
          if (b.dataset.right === "1") b.classList.add("ok");
        });
        if (!ok) btn.classList.add("ko");

        const fb = $("#qFbBox");
        fb.hidden = false;
        fb.innerHTML =
          `<div class="q-feedback ${ok ? "ok" : "ko"}">` +
          `<strong>${ok ? "Exact !" : "Pas tout à fait."}</strong> ${esc(q.explanation)}` +
          `</div>` +
          `<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px">` +
          `<button class="primary-btn" id="qNextBtn" type="button">${qz.idx + 1 < qz.questions.length ? "Question suivante →" : "Voir mon résultat"}</button>` +
          `<button class="secondary-btn" id="qViewSlideBtn" type="button">🔬 Revoir cette lame au microscope</button>` +
          `</div>`;

        $("#qNextBtn").addEventListener("click", () => {
          qz.idx += 1;
          renderQuizQuestion();
        });
        $("#qViewSlideBtn").addEventListener("click", () => {
          openScopeByUnit(q.unit.id, 0);
        });
      });
    });
  }

  $("#startQuizBtn").addEventListener("click", startQuiz);

  // ==================== ONGLET 3 : TOUT HISTOLOGY GUIDE ====================
  function getActiveChapters() {
    return state.atlasCol === "emAtlas" ? HG.emAtlas || [] : HG.slidebox || [];
  }

  function renderAtlasControls() {
    const chapters = getActiveChapters();
    const sel = $("#atlasChapterSelect");
    const totalCount = chapters.reduce((acc, c) => acc + c.items.length, 0);

    sel.innerHTML =
      `<option value="all">Tous les chapitres (${chapters.length} · ${totalCount} images)</option>` +
      chapters.map((ch) => `<option value="${esc(ch.slug)}">${esc(ch.num)}. ${esc(ch.fr)} (${ch.items.length})</option>`).join("");
    sel.value = state.atlasCh;

    const pills = [
      `<button class="ch-pill ${state.atlasCh === "all" ? "active" : ""}" data-ch="all">Tous (${totalCount})</button>`
    ].concat(
      chapters.map(
        (ch) =>
          `<button class="ch-pill ${state.atlasCh === ch.slug ? "active" : ""}" data-ch="${esc(ch.slug)}">${esc(ch.num)} · ${esc(ch.fr)}</button>`
      )
    );
    const pillsBox = $("#atlasChapterPills");
    pillsBox.innerHTML = pills.join("");
    pillsBox.querySelectorAll(".ch-pill").forEach((p) => {
      p.addEventListener("click", () => {
        state.atlasCh = p.dataset.ch;
        state.atlasLimit = 48;
        renderAtlasControls();
        renderAtlasGrid();
      });
    });
  }

  function renderAtlasGrid() {
    const chapters = getActiveChapters();
    const q = norm(state.atlasQuery.trim());
    const words = q ? q.split(/\s+/) : [];
    const items = [];

    chapters.forEach((ch) => {
      if (state.atlasCh !== "all" && ch.slug !== state.atlasCh) return;
      ch.items.forEach((it) => {
        if (words.length) {
          const hay = norm([ch.fr, ch.en, it.code, it.slug, it.fr, it.en, it.secFr, it.secEn].join(" "));
          if (!words.every((w) => hay.includes(w))) return;
        }
        items.push({ ...it, chNum: ch.num, chFr: ch.fr, chEn: ch.en, isEm: state.atlasCol === "emAtlas" });
      });
    });

    state.atlasFiltered = items;
    const shown = items.slice(0, state.atlasLimit);
    $("#atlasCount").textContent = `${items.length} image${items.length > 1 ? "s" : ""}`;

    const grid = $("#atlasGrid");
    if (!shown.length) {
      grid.innerHTML = `<div class="empty-box" style="grid-column:1/-1">Aucune image trouvée dans ce chapitre pour « ${esc(state.atlasQuery)} ».</div>`;
      $("#atlasMoreBox").hidden = true;
      return;
    }

    grid.innerHTML = shown
      .map(
        (it, idx) =>
          `<button class="atlas-card" type="button" data-i="${idx}">` +
          `<div class="atlas-thumb ${it.isEm ? "em" : ""}">` +
          `<img src="${esc(it.img)}" alt="${esc(it.fr)}"${idx >= 12 ? ' loading="lazy"' : ""}>` +
          `<span class="atlas-code">${esc(it.code)}</span>` +
          (it.colorized ? `<span class="atlas-color-tag">Colorisée</span>` : "") +
          `</div>` +
          `<div class="atlas-body">` +
          `<span class="atlas-sec">${esc(it.chNum)} · ${esc(it.secFr || it.chFr)}</span>` +
          `<span class="atlas-fr">${esc(it.fr)}</span>` +
          `<span class="atlas-en">${esc(it.en)}</span>` +
          `</div>` +
          `</button>`
      )
      .join("");

    grid.querySelectorAll(".atlas-card").forEach((c) => {
      c.addEventListener("click", () => openLightbox(Number(c.dataset.i)));
    });

    const remain = items.length - shown.length;
    $("#atlasMoreBox").hidden = remain <= 0;
    if (remain > 0) {
      $("#atlasMoreBtn").textContent = `Afficher encore ${Math.min(48, remain)} images (${remain} restantes)`;
    }
  }

  $$(".switch-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.atlasCol = btn.dataset.collection;
      state.atlasCh = "all";
      state.atlasLimit = 48;
      $$(".switch-btn").forEach((b) => b.classList.toggle("active", b === btn));
      renderAtlasControls();
      renderAtlasGrid();
    });
  });

  $("#atlasChapterSelect").addEventListener("change", (e) => {
    state.atlasCh = e.target.value;
    state.atlasLimit = 48;
    renderAtlasControls();
    renderAtlasGrid();
  });

  $("#atlasSearch").addEventListener("input", (e) => {
    state.atlasQuery = e.target.value;
    state.atlasLimit = 48;
    $("#atlasClear").hidden = !state.atlasQuery;
    renderAtlasGrid();
  });
  $("#atlasClear").addEventListener("click", () => {
    $("#atlasSearch").value = "";
    state.atlasQuery = "";
    $("#atlasClear").hidden = true;
    renderAtlasGrid();
  });
  $("#atlasMoreBtn").addEventListener("click", () => {
    state.atlasLimit += 48;
    renderAtlasGrid();
  });

  // ==================== MODALE 2 : LIGHTBOX TOUT HISTOLOGY GUIDE ====================
  function openLightbox(idx) {
    state.lbIdx = idx;
    renderLightbox();
    $("#lightboxModal").hidden = false;
    document.body.style.overflow = "hidden";
  }

  function closeLightbox() {
    $("#lightboxModal").hidden = true;
    document.body.style.overflow = "";
  }

  function applyLbTransform() {
    const img = $("#lbImg");
    img.style.transform = `translate(${state.lbPanX}px, ${state.lbPanY}px) scale(${state.lbZoom})`;
    $("#lbZoomReadout").textContent = `${Math.round(state.lbZoom * 100)} %`;
    const item = state.atlasFiltered[state.lbIdx];
    if (item) {
      updateScaleHud(img, item.umPerPx, state.lbZoom, $("#lbScaleHud"), $("#lbScaleBarLine"), $("#lbScaleBarLabel"));
    }
  }

  function renderLightbox() {
    const item = state.atlasFiltered[state.lbIdx];
    if (!item) return;
    state.lbZoom = 1;
    state.lbPanX = 0;
    state.lbPanY = 0;

    $("#lbCode").textContent = item.code;
    $("#lbChapter").textContent = `${item.chNum}. ${item.chFr} · ${item.secFr}`;
    $("#lbColorBadge").hidden = !item.colorized;
    $("#lbTitle").textContent = item.fr;
    $("#lbEn").textContent = item.en;
    $("#lbStep").textContent = `${state.lbIdx + 1} / ${state.atlasFiltered.length}`;
    $("#lbHgLink").href = item.url;

    const stage = $("#lbStage");
    stage.style.background = item.isEm ? "#060a14" : "#f8fafc";
    const img = $("#lbImg");
    img.onload = () => applyLbTransform();
    img.src = item.img;
    img.alt = item.fr;
    applyLbTransform();
  }

  attachZoomPan(
    $("#lbStage"),
    $("#lbImg"),
    () => ({ zoom: state.lbZoom, panX: state.lbPanX, panY: state.lbPanY }),
    (upd) => {
      if (upd.zoom !== undefined) state.lbZoom = upd.zoom;
      if (upd.panX !== undefined) state.lbPanX = upd.panX;
      if (upd.panY !== undefined) state.lbPanY = upd.panY;
    },
    applyLbTransform
  );

  $("#lbZoomIn").addEventListener("click", () => {
    state.lbZoom = Math.min(3.5, Number((state.lbZoom * 1.25).toFixed(2)));
    applyLbTransform();
  });
  $("#lbZoomOut").addEventListener("click", () => {
    state.lbZoom = Math.max(0.5, Number((state.lbZoom / 1.25).toFixed(2)));
    applyLbTransform();
  });
  $("#lbZoomReset").addEventListener("click", () => {
    state.lbZoom = 1;
    state.lbPanX = 0;
    state.lbPanY = 0;
    applyLbTransform();
  });
  $("#lbPrev").addEventListener("click", () => {
    const n = state.atlasFiltered.length;
    state.lbIdx = (state.lbIdx - 1 + n) % n;
    renderLightbox();
  });
  $("#lbNext").addEventListener("click", () => {
    const n = state.atlasFiltered.length;
    state.lbIdx = (state.lbIdx + 1) % n;
    renderLightbox();
  });
  $("#lbClose").addEventListener("click", closeLightbox);
  $("#lightboxModal").addEventListener("click", (e) => {
    if (e.target === $("#lightboxModal")) closeLightbox();
  });

  // Clavier global (Échap + flèches dans les modales)
  document.addEventListener("keydown", (e) => {
    if (!$("#scopeModal").hidden) {
      if (e.key === "Escape") closeScope();
      else if (e.key === "ArrowLeft") $("#scopePrev").click();
      else if (e.key === "ArrowRight") $("#scopeNext").click();
    } else if (!$("#lightboxModal").hidden) {
      if (e.key === "Escape") closeLightbox();
      else if (e.key === "ArrowLeft") $("#lbPrev").click();
      else if (e.key === "ArrowRight") $("#lbNext").click();
    }
  });

  window.addEventListener("resize", () => {
    if (!$("#scopeModal").hidden) applyScopeTransform();
    if (!$("#lightboxModal").hidden) applyLbTransform();
  });

  // ==================== ONGLET 4 : LEXIQUE & PROF ====================
  function renderLexique(q = "") {
    const nq = norm(q.trim());
    const list = (C4.lexique || []).filter((item) => {
      if (!nq) return true;
      return norm(item.term + " " + item.def).includes(nq);
    });
    $("#lexCount").textContent = `${list.length} termes`;
    $("#lexList").innerHTML = list
      .map((item) => {
        const jumps = (item.units || [])
          .map((uid) => C4.units.find((u) => u.id === uid))
          .filter(Boolean)
          .map((u) => `<button class="lex-jump" type="button" data-uid="${esc(u.id)}">🔬 ${esc(u.num)}. ${esc(u.title)}</button>`)
          .join("");
        return (
          `<div class="lex-item">` +
          `<h4>${esc(item.term)}</h4>` +
          `<p>${esc(item.def)}</p>` +
          `<div class="lex-links">${jumps}</div>` +
          `</div>`
        );
      })
      .join("");

    $$("#lexList .lex-jump").forEach((b) => {
      b.addEventListener("click", () => openScopeByUnit(b.dataset.uid, 0));
    });
  }

  $("#lexSearch").addEventListener("input", (e) => renderLexique(e.target.value));

  function renderBoTable() {
    $("#boTableBody").innerHTML = C4.units
      .map(
        (u) =>
          `<tr>` +
          `<td><code>${esc(u.num)}</code></td>` +
          `<td><span class="lvl-pill" style="background:${esc(u.themeColor)}">${esc(u.niveauLabel)}</span></td>` +
          `<td>${u.themeIcon} ${esc(u.themeShort)}</td>` +
          `<td><strong>${esc(u.title)}</strong></td>` +
          `<td>${u.cours}</td>` +
          `<td><button class="lex-jump bo-open" type="button" data-uid="${esc(u.id)}">🔬 Ouvrir</button></td>` +
          `</tr>`
      )
      .join("");

    $$(".bo-open").forEach((b) => {
      b.addEventListener("click", () => openScopeByUnit(b.dataset.uid, 0));
    });
  }

  // ==================== INITIALISATION ====================
  function init() {
    applyPrefs();
    updateProgressUI();

    const sbUnique = HG.stats.slideboxUnique || 0;
    const emUnique = HG.stats.emUnique || 0;
    $("#badgeC4").textContent = String(C4.units.length);
    $("#badgeAtlas").textContent = String(sbUnique + emUnique);
    $("#cntSlidebox").textContent = `(${sbUnique})`;
    $("#cntEm").textContent = `(${emUnique})`;

    renderThemeChips();
    renderC4Grid();
    renderQuizBest();
    renderQuizQuestion();
    renderAtlasControls();
    renderAtlasGrid();
    renderLexique();
    renderBoTable();
  }

  init();
})();
