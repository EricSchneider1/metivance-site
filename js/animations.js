/* Metivance V3 — animations enrichies GSAP (optionnelles).
   Si GSAP n'est pas chargé (fichiers vendor/ absents), ce script ne fait rien :
   le site reste parfaitement fonctionnel grâce aux apparitions CSS fade-in. */
(function () {
  if (typeof window.gsap === "undefined") return;
  const gsap = window.gsap;
  if (window.ScrollTrigger) gsap.registerPlugin(window.ScrollTrigger);
  if (window.DrawSVGPlugin) gsap.registerPlugin(window.DrawSVGPlugin);

  // Tout tourne via matchMedia → coupé sur prefers-reduced-motion.
  const mm = gsap.matchMedia();

  mm.add("(prefers-reduced-motion: no-preference)", () => {
    const ST = window.ScrollTrigger;

    // 1 · Jauge temps rendu : la barre ocre se remplit une fois à l'entrée en vue.
    document.querySelectorAll(".schema svg rect[fill='#D9A32A']").forEach((bar) => {
      const w = bar.getAttribute("width");
      bar.setAttribute("width", "0");
      gsap.to(bar, {
        attr: { width: w }, duration: 1.1, ease: "power2.out",
        scrollTrigger: ST ? { trigger: bar.closest(".schema"), start: "top 80%", once: true } : undefined,
      });
    });

    // 2 · Chaîne IA : les étapes et les flèches apparaissent dans l'ordre.
    document.querySelectorAll(".schema svg").forEach((svg) => {
      const nodes = svg.querySelectorAll("rect, text, line, polyline, circle");
      if (nodes.length < 4 || nodes.length > 80) return;
      gsap.fromTo(nodes, { opacity: 0, y: 6 }, {
        opacity: 1, y: 0, duration: 0.4, stagger: 0.03, ease: "power2.out",
        scrollTrigger: ST ? { trigger: svg, start: "top 80%", once: true } : undefined,
      });
    });

    // 3 · Trait DrawSVG sur les éventuelles lignes marquées [data-draw].
    if (window.DrawSVGPlugin) {
      document.querySelectorAll("[data-draw]").forEach((el) => {
        gsap.from(el, {
          drawSVG: "0%", duration: 1.0, ease: "power2.out",
          scrollTrigger: ST ? { trigger: el, start: "top 85%", once: true } : undefined,
        });
      });
    }

    // Si ScrollTrigger est absent, lancer tout de suite les animations déjà déclarées
    if (!ST) gsap.globalTimeline.play(0);
  });
})();
