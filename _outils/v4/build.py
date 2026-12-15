"""Génère la V4 du site Metivance dans ce dépôt.

Usage, depuis la racine du dépôt :  python3 _outils/v4/build.py

Le script est idempotent : il peut être relancé après une correction de texte.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))

import gabarit as G  # noqa: E402
import page_glossaire_ia  # noqa: E402
import pages_institution  # noqa: E402
import pages_offres  # noqa: E402
import pages_questions  # noqa: E402
import pages_securite_cas  # noqa: E402
import pages_services  # noqa: E402

R = G.RACINE

REDIRECTIONS = [
    ("/methode/", "/approche/"),
    ("/ia-metier-tete-de-reseau/", "/tetes-de-reseau/"),
    ("/ressources/", "/questions/"),
    ("/ressources/garde-fous-agent-ia/", "/questions/securiser-les-usages-de-l-ia/"),
    ("/ressources/hebergement-souverainete-ia/", "/questions/heberger-son-ia-en-europe/"),
    ("/ressources/mesurer-gain-ia-reseau/", "/questions/l-ia-fait-elle-gagner-du-temps/"),
    ("/ressources/equipes-reseau-ia/", "/tetes-de-reseau/equipes-reseau-ia/"),
    ("/ressources/responsable-donnees-franchise/", "/tetes-de-reseau/responsable-donnees-franchise/"),
    # 15 décembre 2026 : l'ancien glossaire est remplacé par le glossaire IA.
    ("/glossaire/", "/glossaire-ia/"),
]

# Pages conservées dont on remet à jour l'en-tête et le pied de page.
NE_PAS_TOUCHER = ("demi-journee-codir",)


def toutes_les_pages():
    for dossier, _, fichiers in os.walk(R):
        rel = os.path.relpath(dossier, R)
        if rel.startswith((".git", "_outils")) or rel.split(os.sep)[0] in NE_PAS_TOUCHER:
            continue
        for f in fichiers:
            if f.endswith(".html"):
                yield os.path.join(dossier, f)


def chemin_de(fichier):
    rel = os.path.relpath(fichier, R).replace(os.sep, "/")
    if rel.endswith("index.html"):
        return rel[: -len("index.html")]
    return ""  # 404.html, servi depuis la racine


def maj_entetes():
    """Navigation, pied de page, encart de rendez-vous et versions des fichiers communs, sur toutes les pages."""
    generees = {c for c, _, _ in G.PAGES_ECRITES}
    for fichier in toutes_les_pages():
        chemin = chemin_de(fichier)
        if chemin in generees and fichier.endswith("index.html"):
            continue
        with open(fichier, encoding="utf-8") as f:
            s = f.read()
        if 'http-equiv="refresh"' in s:
            continue
        s = re.sub(r'<header class="top">.*?</header>', lambda m: G.resoudre(G.entete(), chemin), s, count=1, flags=re.S)
        s = re.sub(r'<footer class="foot">.*?</footer>', lambda m: G.resoudre(G.pied(), chemin), s, count=1, flags=re.S)
        if not chemin.startswith(("fonctions/", "phares/")):
            s = re.sub(r'<aside class="rdv-slide".*?</aside>', lambda m: G.resoudre(G.RDV_SLIDE, chemin), s, count=1, flags=re.S)
        s = re.sub(r"(metivance\.css|site\.js|animations\.js|autodiag\.js)\?v=\d+", r"\1?v=" + G.VERSION_CSS, s)
        with open(fichier, "w", encoding="utf-8") as f:
            f.write(s)


def stubs_redirection():
    for ancien, nouveau in REDIRECTIONS:
        chemin = ancien.strip("/") + "/"
        cible = G.prefixe(chemin) + nouveau.strip("/") + "/index.html"
        doc = (
            '<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
            f"<title>Page déplacée | Metivance</title>\n"
            '<meta name="robots" content="noindex">\n'
            f'<link rel="canonical" href="{G.SITE}{nouveau}">\n'
            f'<meta http-equiv="refresh" content="0; url={cible}">\n'
            f"<script>location.replace({json.dumps(cible)} + location.hash);</script>\n"
            "</head>\n<body>\n"
            f'<p>Cette page a déménagé : <a href="{cible}">continuer vers la nouvelle adresse</a>.</p>\n'
            "</body>\n</html>\n"
        )
        dossier = os.path.join(R, chemin)
        os.makedirs(dossier, exist_ok=True)
        with open(os.path.join(dossier, "index.html"), "w", encoding="utf-8") as f:
            f.write(doc)


def maj_fichiers_redirection():
    marque = "# V4 (5 décembre 2026)"
    # _redirects
    p = os.path.join(R, "_redirects")
    s = open(p, encoding="utf-8").read()
    if marque not in s:
        s = s.rstrip("\n") + f"\n\n{marque}\n"
    manquantes = [(a, b) for a, b in REDIRECTIONS if not re.search(rf"^{re.escape(a)} ", s, re.M)]
    if manquantes:
        s = s.rstrip("\n") + "\n" + "".join(f"{a} {b} 301\n" for a, b in manquantes)
    open(p, "w", encoding="utf-8").write(s)
    # .htaccess
    p = os.path.join(R, ".htaccess")
    s = open(p, encoding="utf-8").read()
    regle = lambda a, b: f'  RewriteRule "^{a.strip("/")}/$" "{b}" [R=301,L]\n'
    if marque not in s:
        regles = "".join(regle(a, b) for a, b in REDIRECTIONS)
        s = s.replace("  RewriteEngine On\n", f"  RewriteEngine On\n\n  {marque}\n{regles}\n", 1)
    else:
        regles = "".join(regle(a, b) for a, b in REDIRECTIONS if f'"^{a.strip("/")}/$"' not in s)
        s = s.replace(f"  {marque}\n", f"  {marque}\n{regles}", 1)
    open(p, "w", encoding="utf-8").write(s)
    # redirects.json
    p = os.path.join(R, "redirects.json")
    data = json.load(open(p, encoding="utf-8"))
    existants = {d["from"] for d in data}
    for a, b in REDIRECTIONS:
        if a not in existants:
            data.append({"from": a, "to": b, "status": 301})
    # Les anciennes redirections qui pointaient vers une page désormais déplacée suivent le mouvement.
    finales = dict(REDIRECTIONS)
    for d in data:
        if d["to"] in finales and d["from"] != d["to"]:
            d["to"] = finales[d["to"]]
    json.dump(data, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(p, "a", encoding="utf-8").write("\n")


def pages_conservees():
    """Pages existantes indexables (hors pages générées et hors redirections)."""
    out = []
    for fichier in toutes_les_pages():
        chemin = chemin_de(fichier)
        if not fichier.endswith("index.html"):
            continue
        s = open(fichier, encoding="utf-8").read()
        if 'http-equiv="refresh"' in s or 'name="robots" content="noindex' in s:
            continue
        m = re.search(r"<title>(.*?)</title>", s, re.S)
        out.append((chemin, re.sub(r"\s*\|\s*Metivance$", "", m.group(1).strip()) if m else chemin))
    out.append(("demi-journee-codir/", "La demi-journée CODIR"))
    return out


def sitemap():
    chemins = sorted({c for c, _ in pages_conservees()}, key=lambda c: (c.count("/"), c))
    corps = "".join(f"  <url><loc>{G.SITE}/{c}</loc></url>\n" for c in chemins)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + corps + "</urlset>\n")
    open(os.path.join(R, "sitemap.xml"), "w", encoding="utf-8").write(xml)


def plan_du_site():
    titres = dict(pages_conservees())

    def groupe(nom, chemins):
        lis = "".join(f'<li><a href="@/{c}">{G.esc(titres.get(c, c))}</a></li>' for c in chemins if c in titres)
        return f'<section class="plan-group"><h2>{nom}</h2><ul>{lis}</ul></section>'

    noms = {
        "": "Accueil", "offres/": "Nos trois offres", "offres/se-familiariser/": "1. Se familiariser avec les outils et les données",
        "offres/construire-et-deployer/": "2. Construire et déployer", "offres/integrer-et-internaliser/": "3. Intégrer et internaliser",
        "tarifs/": "Tarifs", "partenaires/": "Moteurs et partenaires", "securite/": "Sécurité et données", "cas/": "Tous les cas",
        "questions/": "Toutes les questions", "services/": "Tous les services", "tetes-de-reseau/": "Têtes de réseau",
        "direction-performance-externalisee/": "Direction de la performance externalisée", "approche/": "Notre approche",
        "convictions/": "Nos convictions", "qui-sommes-nous/": "Qui sommes-nous", "entretien/": "Prendre rendez-vous",
        "autodiagnostic/": "Autodiagnostic", "glossaire-ia/": "Glossaire IA", "fonctions/": "Les 8 fonctions",
        "mentions-legales/": "Mentions légales", "confidentialite/": "Confidentialité", "cookies/": "Cookies",
        "plan-du-site/": "Plan du site",
    }
    for c, n in G.SERVICES:
        noms[c] = n
    for c, t in pages_offres.CAS.values():
        noms[c] = t
    for c, t in pages_offres.Q.values():
        noms[c] = t
    titres.update({c: n for c, n in noms.items() if c in titres or c == "plan-du-site/"})
    titres["plan-du-site/"] = "Plan du site"
    tous = sorted(titres)
    pre = lambda p: [c for c in tous if c.startswith(p) and c != p]
    grille = "".join([
        groupe("Metivance", ["", "approche/", "convictions/", "qui-sommes-nous/", "securite/", "entretien/", "autodiagnostic/", "glossaire-ia/"]),
        groupe("Nos offres", [o[0] for o in G.OFFRES]),
        groupe("Par service", ["services/"] + [s[0] for s in G.SERVICES]),
        groupe("Cas clients", ["cas/"] + pre("cas/")),
        groupe("Vos questions", ["questions/"] + [c for c, _ in pages_offres.Q.values() if c in titres]),
        groupe("Verticales", ["tetes-de-reseau/", "direction-performance-externalisee/", "demi-journee-codir/"] + pre("tetes-de-reseau/")),
        groupe("Têtes de réseau : fonctions", ["fonctions/"] + pre("fonctions/")),
        groupe("Têtes de réseau : usages phares", pre("phares/")),
        groupe("Pages légales", ["mentions-legales/", "confidentialite/", "cookies/", "plan-du-site/"]),
    ])
    corps = G.hero("Toutes les pages du site", "La carte complète, regroupée par rubrique.",
                   fil=[("plan-du-site/", "Plan du site")], baseline="Plan du site")
    corps += f'<section class="section"><div class="wrap" style="max-width:900px">\n  <div class="plan-grid">{grille}</div>\n</div></section>\n'
    G.page("plan-du-site/", "Plan du site", "Toutes les pages du site Metivance, regroupées par rubrique.", corps)


CSS_V4 = """
/* ================================================================== V4 (5 décembre 2026) */
/* navigation : six entrées, on bascule plus tôt sur le menu mobile */
@media (max-width:1080px){
  .top .nav{display:none}
  .burger{display:block}
  .burger summary{color:var(--sur-encre);cursor:pointer;list-style:none;padding:8px 12px;border:1px solid var(--filet-encre)}
  .burger summary::-webkit-details-marker{display:none}
  .burger .panel{position:fixed;left:0;right:0;top:var(--h-top);bottom:0;overflow:auto;background:var(--encre);padding:16px var(--g) 120px;border-top:1px solid var(--filet-encre)}
  .burger .panel a{display:block;color:var(--sur-encre);text-decoration:none;padding:12px 0;border-bottom:1px solid var(--filet-encre);font-size:16px}
  .burger .panel .grp{color:var(--blanc);text-transform:uppercase;font-size:12px;letter-spacing:.08em;margin:24px 0 8px}
}
.top .nav{gap:24px}

/* trois niveaux */
.niveaux{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;counter-reset:none}
@media (max-width:900px){.niveaux{grid-template-columns:1fr}}
.niveaux a{display:flex;flex-direction:column;gap:10px;height:100%;background:var(--blanc);padding:28px;border-top:3px solid var(--encre);text-decoration:none;color:var(--graphite)}
.niveaux a:hover{border-top-color:var(--terre)}
.niveaux h3{font-size:20px;color:var(--encre);margin:0}
.niveaux p{margin:0;font-size:15px;line-height:1.55}
.niv-num{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--terre)}
.niv-lien{margin-top:auto;font-weight:700;color:var(--encre);font-size:14px}
.prix{font-weight:800;color:var(--encre)!important}
.prix-note{font-size:13px;color:var(--pierre-fonce);margin-top:16px}
.on-encre .prix-note{color:var(--sur-encre)}
.hero-prix{color:var(--sur-encre);margin-top:16px}
.hero-prix b{color:var(--blanc)}
.prix-cell{font-weight:700;color:var(--encre);white-space:nowrap}
.comparatif thead th a{color:var(--encre)}
.encadre{margin-top:28px;padding:20px 24px;border-left:3px solid var(--terre);background:var(--craie)}
.encadre p{margin:0 0 8px}

/* chiffres et preuves (l'ocre reste réservé aux résultats mesurés) */
.chiffres{list-style:none;padding:0;margin:0 0 24px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.chiffres-2{grid-template-columns:repeat(2,1fr)}
@media (max-width:720px){.chiffres,.chiffres-2{grid-template-columns:1fr}}
.chiffres li{border-top:3px solid var(--ocre);padding-top:14px}
.chiffres b{display:block;font-size:clamp(28px,3vw,40px);color:var(--ocre-text);font-weight:800;line-height:1.1}
.chiffres span{font-size:15px;color:var(--graphite)}
.preuve{display:flex;align-items:baseline;gap:16px;flex-wrap:wrap;margin:24px 0 12px}
.preuve b{font-size:clamp(40px,5vw,64px);font-weight:800;color:var(--ocre);line-height:1}
.preuve span{color:var(--sur-encre);font-size:17px;max-width:40ch}
.preuve-clair b{color:var(--ocre-text)}
.preuve-clair span{color:var(--graphite)}
.estime-txt{color:var(--pierre-fonce);font-size:.92em}

/* cailloux par service */
.cailloux{list-style:none;padding:0;margin:0}
.cailloux li{border-top:1px solid var(--pierre)}
.cailloux li:last-child{border-bottom:1px solid var(--pierre)}
.cailloux a{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:20px;padding:18px 0;text-decoration:none;color:var(--graphite)}
@media (max-width:600px){.cailloux a{grid-template-columns:1fr;gap:4px}}
.cailloux b{color:var(--encre)}
.cailloux a:hover b{color:var(--terre-fonce)}
.on-encre .cailloux li{border-color:var(--filet-encre)}
.on-encre .cailloux b{color:var(--blanc)}
.on-encre .cailloux span{color:var(--sur-encre)}

/* trois chemins et classement des données : libellé + symbole, jamais la couleur seule */
.chemins{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
@media (max-width:900px){.chemins{grid-template-columns:1fr}}
.chemins li{background:var(--craie);padding:24px}
.on-craie .chemins li{background:var(--blanc)}
.chemins h3{font-size:18px;color:var(--encre);margin:12px 0 8px}
.chemins p{margin:0;font-size:15px}
.classement{list-style:none;padding:0;margin:0}
.classement li{display:grid;grid-template-columns:200px 1fr;gap:20px;align-items:start;padding:16px 0;border-top:1px solid var(--pierre)}
@media (max-width:600px){.classement li{grid-template-columns:1fr;gap:8px}}
.classement p{margin:0}
.classement .niv-tag{justify-self:start}

/* réponse courte, garde-fous, avertissement, blocs pliés */
.reponse-courte,.garde-fou{background:var(--craie);border-left:4px solid var(--terre);padding:24px 28px;max-width:72ch}
.garde-fou{margin-top:24px;background:var(--blanc);border:1px solid var(--pierre);border-left:4px solid var(--terre)}
.reponse-courte p{margin:0;font-size:18px;color:var(--encre);line-height:1.55}
.reponse-courte p+p{margin-top:8px}
.rc-titre{font-size:12px!important;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--terre-fonce)!important;margin-bottom:8px!important}
.avertissement{margin-top:16px;padding:12px 16px;border:1px solid var(--sur-encre);color:var(--blanc);font-size:15px;max-width:70ch}
.bloc-it{margin-top:28px;border-top:1px solid var(--pierre);border-bottom:1px solid var(--pierre)}
.bloc-it summary{cursor:pointer;padding:18px 32px 18px 0;font-weight:700;color:var(--encre);position:relative;list-style:none}
.bloc-it summary::-webkit-details-marker{display:none}
.bloc-it summary::after{content:"+";position:absolute;right:0;top:50%;transform:translateY(-50%);font-size:22px;color:var(--terre)}
.bloc-it[open] summary::after{content:"−"}
.bloc-it .a{padding:0 0 18px}

/* questions par thème */
.themes{display:grid;grid-template-columns:repeat(2,1fr);gap:32px 48px}
@media (max-width:800px){.themes{grid-template-columns:1fr}}
.theme h3{font-size:18px;color:var(--encre);margin-bottom:8px}
.liens-q{list-style:none;padding:0;margin:0}
.liens-q li{border-top:1px solid var(--pierre)}
.liens-q li:last-child{border-bottom:1px solid var(--pierre)}
.liens-q a{display:block;padding:14px 24px 14px 0;color:var(--encre);text-decoration:none;font-weight:600;position:relative}
.liens-q a::after{content:"→";position:absolute;right:0;color:var(--terre)}
.liens-q a:hover{color:var(--terre-fonce)}
.dix{margin:0;padding-left:1.4em;columns:2;column-gap:40px}
@media (max-width:600px){.dix{columns:1}}
.dix li{padding:6px 0;color:var(--encre);font-weight:600}

/* cartes et filtres des cas */
.carte-texte{margin:0;font-size:15px;color:var(--graphite);line-height:1.5}
.filtres{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:24px}
.filtres button{font:inherit;font-size:14px;font-weight:600;padding:8px 14px;border:1px solid var(--encre);background:var(--blanc);color:var(--encre);cursor:pointer}
.filtres button[aria-pressed="true"]{background:var(--encre);color:var(--blanc)}
.filtres button:focus-visible{outline:3px solid var(--terre);outline-offset:2px}
.cas-liste li[hidden]{display:none}

/* tableau avant / après à trois colonnes */
.ba3 tbody th{font-weight:700;color:var(--encre);width:24%}

/* fiches de données sur fond clair */
section:not(.on-encre) .data>div{border-top-color:var(--pierre)}
section:not(.on-encre) .data dt{color:var(--encre)}
section:not(.on-encre) .data dd{color:var(--graphite)}

/* manifeste */
.manifeste p{font-size:19px;line-height:1.65;color:var(--graphite);margin-bottom:20px}

/* pages en préparation (non publiées) */
.en-attente{display:inline-block;margin-top:16px;padding:6px 12px;background:var(--ocre);color:var(--encre);font-weight:800;font-size:13px;text-transform:uppercase;letter-spacing:.04em}
.a-fournir{font-weight:700;color:var(--terre-fonce)}

/* ------------------------------------------------------------------ visuels (6 décembre 2026) */
/* bandeau d'ouverture avec photo */
.hero-photo .wrap{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(32px,5vw,72px);align-items:center}
.hero-photo h1{max-width:20ch}
.hero-img{margin:0;position:relative}
.hero-img img{display:block;width:100%;aspect-ratio:4/3.4;object-fit:cover;border-radius:4px;box-shadow:-14px 14px 0 var(--terre)}
.hero-img figcaption{margin-top:20px;font-size:12px;color:var(--sur-encre)}
.hero-img figcaption a{color:var(--sur-encre)}
@media (max-width:900px){
  .hero-photo .wrap{grid-template-columns:1fr}
  .hero-img{order:-1;margin-bottom:8px}
  .hero-img img{aspect-ratio:16/9;box-shadow:-8px 8px 0 var(--terre)}
}
/* photos dans le corps */
.photo{margin:0}
.photo img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:4px}
.photo figcaption,.schema figcaption{margin-top:8px;font-size:12px;color:var(--pierre-fonce)}
.photo figcaption a{color:inherit}
.on-encre .photo figcaption,.on-encre .schema figcaption{color:var(--sur-encre)}
.bande-photos{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:40px}
.bande-photos .photo:nth-child(2) img{aspect-ratio:4/3.6}
@media (max-width:700px){.bande-photos{grid-template-columns:1fr 1fr}.bande-photos .photo:nth-child(3){display:none}}
.section-bande{padding:0 0 clamp(48px,6vw,80px)}
.section-bande .bande-photos{margin-top:0}
/* schémas (classe .visuel : neutralise l'ancien cadre .schema) */
.schema.visuel{margin:0 0 32px;background:none;padding:0;overflow:visible}
.section .schema.visuel:not(:first-child){margin-top:32px}
.schema svg{display:block;width:100%;height:auto;border-radius:6px;border:1px solid var(--pierre)}
.on-encre .schema svg{border-color:var(--filet-encre)}
.on-craie .schema svg{border-color:transparent}
@media (max-width:700px){
  .rail>*,.wrap>*{min-width:0}
  .schema.visuel{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%}
  .schema.visuel svg{min-width:640px}
  .schema.visuel::after{content:"Faites glisser pour voir tout le schéma";display:block;font-size:12px;color:var(--pierre-fonce);margin-top:6px;position:sticky;left:0}
  .on-encre .schema.visuel::after{color:var(--sur-encre)}
}
/* pictogrammes dans les listes de services */
.cailloux a:has(.picto){grid-template-columns:48px minmax(0,1fr) minmax(0,2fr);align-items:center}
.cailloux .picto{width:44px;height:44px;object-fit:contain}
.on-encre .cailloux .picto{filter:brightness(0) invert(1);opacity:.85}
@media (max-width:600px){
  .cailloux a:has(.picto){grid-template-columns:44px 1fr;column-gap:14px}
  .cailloux a:has(.picto) span{grid-column:2}
}

/* ------------------------------------------------------------------ glossaire IA (15 décembre 2026) */
.gl-maj{margin-top:20px;font-size:14px;font-weight:600;color:var(--sur-encre)}
.gl-maj time{color:var(--blanc)}
.gl-sommaire{list-style:none;padding:0;margin:8px 0 28px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
@media (max-width:900px){.gl-sommaire{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.gl-sommaire{grid-template-columns:1fr}}
.gl-sommaire a{display:grid;grid-template-columns:auto 1fr;column-gap:12px;padding:14px 16px;background:var(--craie);border-top:3px solid var(--encre);text-decoration:none;color:var(--encre);height:100%}
.gl-sommaire a:hover{border-top-color:var(--terre)}
.gl-num{grid-row:span 2;font-size:24px;font-weight:800;color:var(--terre);line-height:1}
.gl-sommaire b{font-size:16px}
.gl-nb{font-size:13px;color:var(--pierre-fonce)}
.gl-outils{position:sticky;top:var(--h-top);z-index:20;background:var(--blanc);border-top:1px solid var(--pierre);border-bottom:1px solid var(--pierre);padding:16px 0 10px}
.gl-champ input{width:100%;font:inherit;font-size:17px;padding:12px 16px;border:2px solid var(--encre);border-radius:0;background:var(--blanc);color:var(--encre)}
.gl-champ input:focus-visible{outline:3px solid var(--terre);outline-offset:2px}
.gl-filtres{margin:12px 0 0;gap:6px}
@media (max-width:900px){.gl-filtres{flex-wrap:nowrap;overflow-x:auto;padding-bottom:6px;-webkit-overflow-scrolling:touch}}
.gl-filtres button{white-space:nowrap;font-size:13px;padding:6px 12px}
.gl-compte{margin:4px 0 0;font-size:13px;color:var(--pierre-fonce)}
@media (max-width:600px){
  .gl-outils{padding:10px 0 6px}
  .gl-champ input{font-size:16px;padding:9px 12px}
  .gl-filtres{margin-top:8px}
  .gl-compte{font-size:12px;margin:0}
  .gl-rubrique,.gl-terme{scroll-margin-top:calc(var(--h-top) + 140px)}
}
.gl-rubrique[hidden],.gl-terme[hidden],.gl-cta-milieu[hidden],#gl-vide[hidden]{display:none}
.gl-num-grand{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--terre);margin:0 0 8px}
.gl-liste{margin:0}
.gl-terme{padding:18px 0;border-top:1px solid var(--pierre)}
.gl-terme:last-child{border-bottom:1px solid var(--pierre)}
.gl-terme dt{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:0 0 6px}
.gl-lien{font-size:19px;font-weight:750;color:var(--encre);text-decoration:none;letter-spacing:-.01em}
.gl-lien:hover{color:var(--terre-fonce);text-decoration:underline}
.gl-copier{font-size:12px;font-weight:600;color:var(--pierre-fonce);background:none;border:1px solid var(--pierre);padding:2px 8px;cursor:pointer;opacity:0;transition:opacity .15s}
.gl-terme:hover .gl-copier,.gl-terme:focus-within .gl-copier,.gl-cible .gl-copier{opacity:1}
@media (hover:none){.gl-copier{opacity:1}}
.gl-copier:hover{color:var(--terre-fonce);border-color:var(--terre)}
.gl-terme dd{margin:0}
.gl-terme dd p{margin:0 0 8px;font-size:16px;line-height:1.6}
.gl-pratique{padding-left:14px;border-left:3px solid var(--pierre);color:var(--graphite)}
.gl-pratique span{display:block;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--terre-fonce);margin-bottom:2px}
.gl-cible{background:var(--craie);box-shadow:0 0 0 12px var(--craie)}
.gl-cible .gl-pratique{border-left-color:var(--terre)}
.gl-rubrique,.gl-terme{scroll-margin-top:calc(var(--h-top) + 190px)}
.gl-sources{margin-top:24px;font-size:13px;color:var(--pierre-fonce)}
.gl-cta{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:32px;align-items:center;border-left:4px solid var(--terre);padding:8px 0 8px 28px}
.gl-cta h2{font-size:clamp(24px,2.6vw,34px);margin:4px 0 12px}
.gl-cta p{margin:0}
.gl-cta .baseline{color:var(--terre-fonce);font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;margin:0}
@media (max-width:820px){.gl-cta{grid-template-columns:1fr}}
"""


def maj_css():
    p = os.path.join(R, "css", "metivance.css")
    s = open(p, encoding="utf-8").read()
    i = s.find("/* ================================================================== V4")
    if i >= 0:
        s = s[:i].rstrip("\n") + "\n"
    open(p, "w", encoding="utf-8").write(s + CSS_V4)


def main():
    maj_css()
    # Les articles réseau sont lus dans /ressources/ avant que ces adresses ne deviennent des redirections.
    pages_services.tout()
    pages_offres.tout()
    pages_securite_cas.tout()
    pages_questions.tout()
    pages_institution.tout()
    page_glossaire_ia.tout()
    stubs_redirection()
    maj_fichiers_redirection()
    maj_entetes()
    plan_du_site()
    sitemap()
    print(f"{len(G.PAGES_ECRITES)} pages générées.")
    for c, t, ok in G.PAGES_ECRITES:
        if not ok:
            print(f"  non publiée (noindex) : /{c}")


if __name__ == "__main__":
    main()
