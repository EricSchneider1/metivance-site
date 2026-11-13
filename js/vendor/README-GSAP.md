# GSAP — fichiers à déposer ici

Le brief V3 impose : **GSAP self-hosté, aucun CDN externe**.

GSAP (y compris les plugins Club) est **gratuit pour usage commercial** depuis
l'acquisition par Webflow en avril 2024.

## Fichiers attendus (version 3.12.5 ou plus récente)

Déposer ces trois fichiers minifiés dans ce dossier
`site-v3/static/js/vendor/` :

| Fichier | Statut |
|---|---|
| `gsap.min.js`          | **téléchargé** (jsdelivr public) |
| `ScrollTrigger.min.js` | **téléchargé** (jsdelivr public) |
| `DrawSVGPlugin.min.js` | **à télécharger manuellement** depuis le compte GreenSock |

## Télécharger DrawSVG (optionnel)

DrawSVG est un plugin Club GreenSock, gratuit depuis l'acquisition par Webflow, mais distribué uniquement via le compte GreenSock (pas de CDN public).

1. Créer un compte gratuit : https://greensock.com/account/create/
2. Télécharger le zip « GSAP + Bonus Files » : https://greensock.com/download/
3. Dans le zip, prendre `src/minified/DrawSVGPlugin.min.js`
4. Le déposer dans ce dossier (`site-v3/static/js/vendor/`)

Sans DrawSVG, les 2 animations principales fonctionnent (jauge qui se remplit, nodes du schéma qui apparaissent en séquence). DrawSVG servirait seulement à tracer des traits progressivement.

## Si les fichiers sont absents

Le site fonctionne **sans GSAP** : les apparitions sont faites en CSS
(`.fade-in` → `.in` via IntersectionObserver), et le contenu reste lisible.
Seules les animations enrichies (jauge qui se remplit, lignes de schéma qui se
tracent) sont désactivées silencieusement.

## Règles du brief

- Toutes animations via `gsap.matchMedia()` → coupées sur `prefers-reduced-motion`.
- Animations touchent uniquement `opacity` et `transform` (fluidité mobile).
- État final affiché si JS ne charge pas (règle « contenu lisible sans JavaScript »).
- Pas de ScrollSmoother, pas de parallaxe, pas de fondu + glissement sur chaque section.
