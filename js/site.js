/* Metivance V3 — script commun.
   Formulaires Tally optionnels : tant que leurs URL sont vides, les boutons ouvrent un e-mail. */
const METIVANCE_CONFIG = {
  calendlyUrl: "https://calendly.com/contact-metivance/30min",
  email: "contact@metivance.com",
  calendlyColors: { primary_color: "C86442", text_color: "102942", background_color: "FFFFFF" },
  rdvSlide: {
    enabled: true,
    scrollThreshold: 0.5,      // 50 % de défilement
    timeThreshold: 20000,      // ou 20 s
    dismissDays: 14            // ne pas réafficher pendant 14 jours
  },
  /* Tally — 3 formulaires à créer sur https://tally.so/
     Chaque URL est de la forme "https://tally.so/r/xxxxx" (le lien « Share » de Tally).
     Tant qu'une URL reste vide, le bouton correspondant retombe en mailto. */
  tally: {
    autodiag: "",   // Formulaire « Recevoir la synthèse de l'autodiagnostic »
    ecrire:   "",   // Formulaire « Nous écrire » (page /entretien/)
    rappel:   ""    // Formulaire « Demander un rappel » (page /entretien/)
  }
};

(function () {
  const C = METIVANCE_CONFIG;
  const body = document.body;
  const sujet = body.dataset.sujet || "Entretien métier";
  const usage = body.dataset.usage || "site";

  /* -------- Calendly : fenêtre par-dessus la page --------
     Les boutons qui portent data-calendly ouvrent la fenêtre Calendly
     sans quitter la page. Si le widget ne se charge pas (bloqueur, hors ligne),
     le clic reste et conduit à la page /entretien/ : la navigation ne casse jamais. */
  const calBtns = () => document.querySelectorAll("a[data-calendly], button[data-calendly]");
  if (C.calendlyUrl) {
    const buildUrl = (position) => {
      const u = new URL(C.calendlyUrl);
      const page = new URLSearchParams(location.search);
      ["utm_source", "utm_medium", "utm_campaign", "utm_term"].forEach(k => { if (page.get(k)) u.searchParams.set(k, page.get(k)); });
      u.searchParams.set("utm_content", page.get("utm_content") || (usage + (position ? ":" + position : "")));
      Object.entries(C.calendlyColors || {}).forEach(([k, v]) => u.searchParams.set(k, v));
      u.searchParams.set("hide_gdpr_banner", "1");
      return u.toString();
    };
    /* Chargement du widget officiel (JS + CSS), une seule fois, à la demande. */
    let loaded = null;
    const loadWidget = () => loaded || (loaded = new Promise((res, rej) => {
      const css = document.createElement("link");
      css.rel = "stylesheet"; css.href = "https://assets.calendly.com/assets/external/widget.css";
      document.head.appendChild(css);
      const sc = document.createElement("script");
      sc.src = "https://assets.calendly.com/assets/external/widget.js"; sc.async = true;
      sc.onload = () => res(window.Calendly); sc.onerror = () => rej(new Error("calendly"));
      document.head.appendChild(sc);
    }));
    const openPopup = (position) => {
      track("rdv_fenetre_ouverte", { position });
      loadWidget().then(C => { if (C && C.initPopupWidget) C.initPopupWidget({ url: buildUrl(position) }); })
                  .catch(() => { location.href = calBtns()[0]?.getAttribute("href") || "/entretien/"; });
    };
    calBtns().forEach(el => {
      el.addEventListener("click", (e) => {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return; /* laisse « ouvrir dans un onglet » */
        e.preventDefault();
        openPopup(el.dataset.cta || el.dataset.calendly || "");
      });
    });
    /* Écoute les événements du widget pour la mesure. */
    window.addEventListener("message", e => {
      if (e.origin !== "https://calendly.com" || !e.data || typeof e.data.event !== "string") return;
      if (e.data.event === "calendly.date_and_time_selected") track("rdv_creneau_choisi");
      if (e.data.event === "calendly.event_scheduled") track("rdv_confirme");
    });
  }

  /* -------- Tally : fenêtre par-dessus la page (popup widget officiel) --------
     Un bouton porte data-tally-form="autodiag|ecrire|rappel".
     Si l'URL correspondante dans C.tally est renseignée, le clic ouvre le popup Tally.
     Sinon on retombe silencieusement sur son href/mailto, pour ne jamais casser la navigation.
     Délégation sur document → fonctionne aussi sur les boutons créés plus tard (autodiag). */
  let tallyLoaded = null;
  function loadTally() {
    return tallyLoaded || (tallyLoaded = new Promise((res, rej) => {
      if (window.Tally) return res(window.Tally);
      const sc = document.createElement("script");
      sc.src = "https://tally.so/widgets/embed.js"; sc.async = true;
      sc.onload = () => res(window.Tally); sc.onerror = () => rej(new Error("tally"));
      document.head.appendChild(sc);
    }));
  }
  function openTally(formUrl, hidden) {
    track("tally_fenetre_ouverte", { form: formUrl });
    loadTally().then((T) => {
      if (T && T.openPopup) {
        const id = (formUrl.match(/tally\.so\/r\/([^?#/]+)/) || [])[1];
        if (!id) return;
        T.openPopup(id, { layout: "modal", width: 700, hiddenFields: hidden || {}, autoClose: 3000 });
      }
    }).catch(() => {});
  }
  document.addEventListener("click", (e) => {
    const el = e.target.closest("a[data-tally-form], button[data-tally-form]");
    if (!el) return;
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return;
    const key = el.dataset.tallyForm;
    const url = (C.tally || {})[key];
    if (!url) return; /* repli : laisser le href/mailto natif agir */
    e.preventDefault();
    const hidden = {};
    if (el.dataset.tallyHidden) {
      el.dataset.tallyHidden.split(",").forEach(p => {
        const [k, v] = p.split("=").map(s => s && s.trim());
        if (k && v) hidden[k] = v;
      });
    }
    openTally(url, hidden);
  });

  /* -------- mailto de repli -------- */
  const mailto = "mailto:" + C.email
    + "?subject=" + encodeURIComponent("Entretien métier : " + sujet)
    + "&body=" + encodeURIComponent("Bonjour,\n\nJe souhaite un entretien de 30 minutes au sujet de : " + sujet + ".\n\nRéseau ou entreprise : \nMa fonction : \nCréneaux possibles : \n\nCordialement,");
  document.querySelectorAll("[data-mailto]").forEach(a => { a.href = mailto; });

  /* -------- mesure (dataLayer, Plausible, Matomo…) -------- */
  window.dataLayer = window.dataLayer || [];
  const track = (event, data) => { try { window.dataLayer.push(Object.assign({ event, usage }, data || {})); } catch (e) {} };
  document.querySelectorAll("[data-cta]").forEach(el => el.addEventListener("click", () => track("cta_click", { position: el.dataset.cta })));

  /* -------- fermeture menus -------- */
  document.addEventListener("click", e => {
    document.querySelectorAll("details[data-menu][open]").forEach(d => { if (!d.contains(e.target)) d.open = false; });
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape") document.querySelectorAll("details[data-menu][open]").forEach(d => { d.open = false; });
  });

  /* -------- apparitions discrètes (coupées sur reduced-motion par le CSS) -------- */
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.15 });
    document.querySelectorAll(".fade-in").forEach(el => io.observe(el));
  }

  /* -------- encart RDV glissant -------- */
  const slide = document.querySelector(".rdv-slide");
  const bar = document.querySelector(".mobile-cta");
  const hero = document.querySelector(".hero,.page-hero");
  if (slide && C.rdvSlide.enabled && !body.classList.contains("no-rdv-slide")) {
    const dismissed = (() => {
      try { const t = +localStorage.getItem("mv-rdv-dismissed") || 0; return (Date.now() - t) < C.rdvSlide.dismissDays * 86400000; }
      catch (e) { return false; }
    })();
    if (!dismissed) {
      const show = () => { slide.classList.add("visible"); track("rdv_slide_vu"); };
      let shown = false;
      const trigger = () => { if (shown) return; shown = true; show(); window.removeEventListener("scroll", onScroll); clearTimeout(timer); };
      const onScroll = () => {
        const h = document.documentElement;
        const pct = (h.scrollTop + window.innerHeight) / h.scrollHeight;
        if (pct > C.rdvSlide.scrollThreshold) trigger();
      };
      window.addEventListener("scroll", onScroll, { passive: true });
      const timer = setTimeout(trigger, C.rdvSlide.timeThreshold);
      slide.querySelector(".close")?.addEventListener("click", () => {
        slide.classList.remove("visible");
        try { localStorage.setItem("mv-rdv-dismissed", Date.now()); } catch (e) {}
        track("rdv_slide_ferme");
      });
    }
  }

  /* -------- barre mobile -------- */
  if (bar && hero && "IntersectionObserver" in window) {
    new IntersectionObserver(([e]) => { bar.classList.toggle("visible", !e.isIntersecting); }).observe(hero);
  }
})();
