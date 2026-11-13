/* Metivance V3 — autodiagnostic.
   Tout se passe dans la page : aucune donnée n'est envoyée à Metivance tant que
   l'utilisateur ne demande pas explicitement la synthèse par e-mail. */
(function () {
  const root = document.getElementById("autodiag");
  if (!root) return;
  const payload = JSON.parse(document.getElementById("autodiag-data").textContent);
  const DATA = payload.data;
  const PHARES = payload.phares;
  const AXES = DATA.axes;
  const PROFIL = DATA.profil;

  // state (chargé depuis localStorage si une sauvegarde < 7 jours existe)
  const STORAGE_KEY = "mv-autodiag-v1";
  const STORAGE_TTL = 7 * 86400000; // 7 jours
  const EMPTY = () => ({ step: 0, profil: {}, answers: AXES.map(() => []), savedAt: 0 });

  function loadSaved() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return null;
      const s = JSON.parse(raw);
      if (!s || !s.savedAt || Date.now() - s.savedAt > STORAGE_TTL) return null;
      if (!Array.isArray(s.answers) || s.answers.length !== AXES.length) return null;
      return s;
    } catch (e) { return null; }
  }

  function save() {
    try {
      state.savedAt = Date.now();
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (e) {}
  }

  function clearSaved() {
    try { localStorage.removeItem(STORAGE_KEY); } catch (e) {}
  }

  const saved = loadSaved();
  const state = saved && (saved.step > 0 || Object.keys(saved.profil || {}).length) ? saved : EMPTY();

  const stepsRoot = document.getElementById("auto-steps");
  const stage = document.getElementById("auto-stage");
  const btnPrev = document.getElementById("auto-prev");
  const btnNext = document.getElementById("auto-next");
  const btnRestart = document.getElementById("auto-restart");

  const STEPS = [
    { k: "intro",   label: "Intro" },
    { k: "profil",  label: "Profil" },
    ...AXES.map((a) => ({ k: "axe-" + a.id, label: a.label.split(" ")[0] })),
    { k: "resultat", label: "Résultat" },
  ];

  function renderSteps() {
    stepsRoot.innerHTML = STEPS.map((s, i) =>
      `<li class="${i === state.step ? "is-active" : i < state.step ? "is-done" : ""}">${s.label}</li>`
    ).join("");
  }

  function el(html) {
    const tpl = document.createElement("template");
    tpl.innerHTML = html.trim();
    return tpl.content.firstElementChild;
  }

  // -------- rendu de chaque étape
  function render() {
    renderSteps();
    stage.innerHTML = "";
    btnPrev.hidden = state.step === 0;
    btnRestart.hidden = state.step !== STEPS.length - 1;
    btnNext.hidden = false;

    const k = STEPS[state.step].k;

    if (k === "intro") {
      const hasSaved = !!loadSaved();
      stage.appendChild(el(`
        <div class="auto-card">
          <h2>Avant de commencer</h2>
          <p class="lead">10 questions, 5 minutes. À chaque étape, le radar à droite se complète. Vous pouvez revenir en arrière à tout moment.</p>
          <ul class="no" style="margin-top:20px">
            <li>Le résultat s'affiche à la fin, sans vous demander vos coordonnées.</li>
            <li>Vos réponses restent dans votre navigateur pendant 7 jours : vous pouvez reprendre sur un autre créneau.</li>
            <li>Rien n'est envoyé à Metivance tant que vous ne cliquez pas « Envoyer la synthèse ».</li>
          </ul>
          ${hasSaved ? `<p style="margin-top:20px;padding:14px 16px;background:var(--craie);border-left:2px solid var(--terre);font-size:15px;color:var(--encre)">Une saisie précédente est enregistrée dans votre navigateur. <button type="button" id="auto-resume" class="link-quiet" style="background:none;border:0;color:var(--terre);padding:0;cursor:pointer;font:inherit">Reprendre</button> ou <button type="button" id="auto-reset-saved" class="link-quiet" style="background:none;border:0;color:var(--graphite);padding:0;cursor:pointer;font:inherit">recommencer de zéro</button>.</p>` : ''}
        </div>`));
      const resumeBtn = stage.querySelector("#auto-resume");
      if (resumeBtn) resumeBtn.addEventListener("click", () => {
        const s = loadSaved();
        if (s) { Object.assign(state, s); render(); window.scrollTo({ top: root.offsetTop - 100, behavior: "smooth" }); }
      });
      const resetBtn = stage.querySelector("#auto-reset-saved");
      if (resetBtn) resetBtn.addEventListener("click", () => {
        clearSaved();
        Object.assign(state, EMPTY());
        render();
      });
      btnNext.textContent = "Commencer";
    }

    else if (k === "profil") {
      const row = (key, def) => {
        const opts = def.options.map((o) =>
          `<label><input type="radio" name="${key}" value="${o.v}" ${state.profil[key] === o.v ? "checked" : ""}><span>${o.l}</span></label>`
        ).join("");
        return `<fieldset class="auto-field"><legend>${def.label}</legend><div class="auto-opts">${opts}</div></fieldset>`;
      };
      stage.appendChild(el(`
        <div class="auto-card">
          <h2>Votre réseau</h2>
          <p>Trois questions pour cadrer. Elles restent dans votre navigateur.</p>
          <form id="auto-profil-form">
            ${row("modele", PROFIL.modele)}
            ${row("fonction", PROFIL.fonction)}
            ${row("taille", PROFIL.taille)}
          </form>
        </div>`));
      stage.querySelectorAll("input[type=radio]").forEach((inp) =>
        inp.addEventListener("change", (e) => { state.profil[e.target.name] = e.target.value; save(); updateNext(); })
      );
      btnNext.textContent = "Démarrer les questions";
      updateNext();
    }

    else if (k.startsWith("axe-")) {
      const idx = parseInt(k.split("-")[1] ? AXES.findIndex(a => a.id === k.slice(4)) : 0, 10);
      const axe = AXES[idx];
      const scaleLabels = ["", "Très faible", "Faible", "Moyen", "Fort", "Très fort"];
      const qsHtml = axe.questions.map((q, qi) => {
        const current = state.answers[idx][qi];
        const scale = [1, 2, 3, 4, 5].map((v) =>
          `<label class="scale-opt"><input type="radio" name="q-${idx}-${qi}" value="${v}" ${current === v ? "checked" : ""}><span>${v}</span></label>`
        ).join("");
        return `
          <div class="auto-question">
            <p class="q-text">${q.q}</p>
            <div class="scale">
              <span class="scale-tag">${q.faible}</span>
              <div class="scale-opts">${scale}</div>
              <span class="scale-tag right">${q.fort}</span>
            </div>
          </div>`;
      }).join("");

      stage.appendChild(el(`
        <div class="auto-card">
          <p class="axe-pos">Axe ${idx + 1} sur ${AXES.length}</p>
          <h2>${axe.label}</h2>
          <p>${axe.intro}</p>
          <form id="auto-axe-form" class="auto-questions">${qsHtml}</form>
          <div class="auto-radar-side">${radarSvg(computeScores())}</div>
        </div>`));
      stage.querySelectorAll("input[type=radio]").forEach((inp) =>
        inp.addEventListener("change", (e) => {
          const [_, i, qi] = e.target.name.split("-").map(Number);
          state.answers[i][qi] = Number(e.target.value);
          save();
          // Re-render just the radar to update progress live
          const sv = stage.querySelector(".auto-radar-side");
          if (sv) sv.innerHTML = radarSvg(computeScores());
          updateNext();
        })
      );
      btnNext.textContent = idx === AXES.length - 1 ? "Voir le résultat" : "Axe suivant";
      updateNext();
    }

    else if (k === "resultat") {
      const scores = computeScores();
      const sorted = AXES.map((a, i) => ({ axe: a, score: scores[i], i }))
                         .sort((a, b) => a.score - b.score);
      // 2 phares : prendre les 2 axes les plus bas qui ont des phares différentes
      const picked = [];
      const seen = new Set();
      for (const row of sorted) {
        for (const slug of row.axe.phares) {
          if (!seen.has(slug)) {
            picked.push({ slug, axeLabel: row.axe.label });
            seen.add(slug);
            break;
          }
        }
        if (picked.length === 2) break;
      }

      const lectureBlocks = AXES.map((axe, i) => {
        const s = Math.round(scores[i]);
        const level = Math.min(5, Math.max(1, s));
        return `
          <div class="axe-row">
            <div class="axe-head">
              <h3>${axe.label}</h3>
              <span class="axe-score">${scores[i].toFixed(1)}<small> / 5</small></span>
            </div>
            <p>${axe.lecture[level]}</p>
          </div>`;
      }).join("");

      const pharesHtml = picked.map((p) => {
        const info = PHARES[p.slug];
        const tag = info.statut === "mesure"
          ? '<span class="status">Mesuré</span>'
          : '<span class="status pending" style="color:var(--encre);border-color:var(--encre)">À mesurer</span>';
        return `
          <a href="${info.url}" class="phare-big" data-cta="autodiag-reco">
            <span class="phare-tag">Pour l'axe « ${p.axeLabel.toLowerCase()} »</span>
            <h3>${info.titre}</h3>
            <p style="margin:14px 0">${info.benefice}</p>
            <div style="padding-top:14px;border-top:1px solid var(--pierre)">${tag} &nbsp;<span style="font-size:14px;color:var(--terre)">Lire la fiche →</span></div>
          </a>`;
      }).join("");

      stage.appendChild(el(`
        <div class="auto-result">
          <div class="auto-result-top">
            <div>
              <h2>Votre lecture, en un coup d'œil</h2>
              <p>${resumeIntro(scores)}</p>
              <p style="font-size:13px;color:var(--graphite);margin-top:12px">
                Scores calculés dans votre navigateur. Aucun chiffre marché ni comparaison sectorielle inventée.
              </p>
            </div>
            <div class="auto-radar-big">${radarSvg(scores)}</div>
          </div>

          <div class="auto-result-axes">${lectureBlocks}</div>

          <div class="auto-result-reco">
            <h2>Les deux usages phares les plus pertinents pour vous</h2>
            <p>Classés selon les axes où vous avez le plus de marge.</p>
            <div class="phares-highlight" style="margin-top:24px">${pharesHtml}</div>
          </div>

          <div class="auto-result-cta">
            <h2>La suite ?</h2>
            <p>Un entretien de 30 minutes avec le fondateur, sans démonstration commerciale. Nous reprenons votre résultat et nous disons franchement s'il mérite d'être travaillé.</p>
            <div class="hero-cta" style="margin-top:20px">
              <a class="btn" href="../entretien/" data-cta="autodiag-rdv" data-calendly>Prenons 30 minutes</a>
              <button type="button" class="btn btn-ghost"
                      data-tally-form="autodiag"
                      data-tally-hidden="axe1=${scores[0].toFixed(1)},axe2=${scores[1].toFixed(1)},axe3=${scores[2].toFixed(1)},axe4=${scores[3].toFixed(1)},axe5=${scores[4].toFixed(1)},modele=${state.profil.modele||''},fonction=${state.profil.fonction||''},taille=${state.profil.taille||''}">Recevoir la synthèse par e-mail</button>
            </div>
            <p style="margin-top:14px;font-size:13px;color:var(--graphite)">Le formulaire s'ouvre par-dessus la page. Hébergé en Europe (Tally), aucune donnée n'est transmise avant que vous validiez. <noscript>JavaScript nécessaire pour ouvrir le formulaire.</noscript></p>
          </div>
        </div>`));

      /* La délégation globale dans site.js câble le bouton [data-tally-form].
         Avant la mise en service de l'URL Tally, on affiche un petit mot sous le CTA
         pour que l'utilisateur sache que c'est en cours. */
      if (!((window.METIVANCE_CONFIG || {}).tally || {}).autodiag) {
        const btn = stage.querySelector("[data-tally-form]");
        if (btn) {
          btn.addEventListener("click", (e) => {
            e.preventDefault();
            alert("Le formulaire sera disponible très prochainement. En attendant, écrivez-nous directement.");
          });
        }
      }

      btnNext.hidden = true;
    }
  }

  // -------- scoring : moyenne des 2 questions d'un axe, échelle 1-5
  function computeScores() {
    return AXES.map((_, i) => {
      const a = state.answers[i];
      if (!a.length || a.some((v) => !v)) return 0;
      return a.reduce((s, v) => s + v, 0) / a.length;
    });
  }

  // -------- radar SVG
  function radarSvg(scores) {
    const n = AXES.length;
    const cx = 180, cy = 180, r = 120;
    const angles = Array.from({ length: n }, (_, i) => -Math.PI / 2 + (2 * Math.PI * i) / n);
    const point = (i, v) => {
      const ratio = v / 5;
      return [cx + Math.cos(angles[i]) * r * ratio, cy + Math.sin(angles[i]) * r * ratio];
    };
    // grille (5 cercles concentriques en polygone)
    let grid = "";
    for (let step = 1; step <= 5; step++) {
      const pts = angles.map((_, i) => {
        const p = point(i, step);
        return p[0].toFixed(1) + "," + p[1].toFixed(1);
      }).join(" ");
      grid += `<polygon points="${pts}" fill="none" stroke="#D8D4CB" stroke-width="1"/>`;
    }
    // axes
    let axes = "";
    for (let i = 0; i < n; i++) {
      const p = point(i, 5);
      axes += `<line x1="${cx}" y1="${cy}" x2="${p[0].toFixed(1)}" y2="${p[1].toFixed(1)}" stroke="#D8D4CB" stroke-width="1"/>`;
    }
    // labels
    let labels = "";
    for (let i = 0; i < n; i++) {
      const p = point(i, 6.3);
      const anchor = p[0] < cx - 5 ? "end" : p[0] > cx + 5 ? "start" : "middle";
      const label = AXES[i].label.length > 24 ? AXES[i].label.slice(0, 22) + "…" : AXES[i].label;
      labels += `<text x="${p[0].toFixed(1)}" y="${p[1].toFixed(1)}" text-anchor="${anchor}" font-family="Manrope,sans-serif" font-size="11" font-weight="700" fill="#102942">${label}</text>`;
    }
    // zone des scores
    let fill = "";
    const hasAll = scores.every((s) => s > 0);
    if (hasAll) {
      const pts = scores.map((s, i) => {
        const p = point(i, s);
        return p[0].toFixed(1) + "," + p[1].toFixed(1);
      }).join(" ");
      fill = `<polygon points="${pts}" fill="#C86442" fill-opacity="0.25" stroke="#C86442" stroke-width="2"/>`;
      scores.forEach((s, i) => {
        const p = point(i, s);
        fill += `<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="4" fill="#C86442"/>`;
      });
    } else {
      // Afficher les points partiellement répondus
      scores.forEach((s, i) => {
        if (s > 0) {
          const p = point(i, s);
          fill += `<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="5" fill="#C86442"/>`;
        }
      });
    }
    return `<svg viewBox="0 0 360 360" role="img" aria-label="Radar des 5 axes" xmlns="http://www.w3.org/2000/svg">${grid}${axes}${fill}${labels}</svg>`;
  }

  // -------- lecture globale
  function resumeIntro(scores) {
    const avg = scores.reduce((s, v) => s + v, 0) / scores.length;
    if (avg < 2) return "Vous êtes en point de départ : les premiers gains sont souvent les plus visibles. L'entretien de 30 minutes aide à choisir par quoi commencer.";
    if (avg < 3) return "Vos fondations existent mais restent fragiles. Un travail court sur l'un des axes les plus bas libère souvent beaucoup.";
    if (avg < 4) return "Votre réseau est en route. Les gains à venir se jouent sur l'automatisation des tâches qui n'ont pas besoin d'humain.";
    return "Niveau mûr sur l'ensemble des axes. Les sujets les plus utiles pour vous relèvent de l'IA agentique et de la mesure fine.";
  }

  // -------- validation du bouton Suivant
  function updateNext() {
    const k = STEPS[state.step].k;
    let ok = true;
    if (k === "profil") {
      ok = PROFIL.modele && state.profil.modele &&
           PROFIL.fonction && state.profil.fonction &&
           PROFIL.taille && state.profil.taille;
    } else if (k.startsWith("axe-")) {
      const idx = AXES.findIndex(a => a.id === k.slice(4));
      ok = state.answers[idx].length === AXES[idx].questions.length &&
           state.answers[idx].every((v) => v > 0);
    }
    btnNext.disabled = !ok;
    btnNext.classList.toggle("is-disabled", !ok);
  }

  // -------- navigation
  btnNext.addEventListener("click", () => {
    if (state.step < STEPS.length - 1) {
      state.step++;
      save();
      render();
      window.scrollTo({ top: root.offsetTop - 100, behavior: "smooth" });
    }
  });
  btnPrev.addEventListener("click", () => {
    if (state.step > 0) {
      state.step--;
      save();
      render();
      window.scrollTo({ top: root.offsetTop - 100, behavior: "smooth" });
    }
  });
  btnRestart.addEventListener("click", () => {
    clearSaved();
    Object.assign(state, EMPTY());
    render();
    window.scrollTo({ top: root.offsetTop - 100, behavior: "smooth" });
  });

  render();
})();
