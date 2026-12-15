"""Gabarit commun du site Metivance V4.

Les liens internes s'écrivent href="@/chemin/" : le générateur les rend relatifs
(../../chemin/index.html) pour que le site marche aussi bien en ligne qu'en local.
"""
import html
import json
import os
import re

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
VERSION_CSS = "1796600000"
SITE = "https://metivance.fr"

# Mention commune à tous les prix (contenus V4, mode d'emploi).
MENTION_PRIX = "* Chaque projet est construit sur mesure : contactez-nous pour en savoir plus. Tous les prix sont hors taxes."

# Pages préparées mais non publiées (attendent les réponses techniques).
# Tant que False : pas de lien vers elles, noindex, hors plan du site.
PUBLIER_TECHNIQUE = False

PAGES_ECRITES = []   # (chemin, titre, indexable)


# ------------------------------------------------------------------ navigation
OFFRES = [
    ("offres/", "Nos trois offres", "Comparer les niveaux"),
    ("offres/se-familiariser/", "1. Se familiariser avec les outils et les données", "À partir de 2 800 € HT*"),
    ("offres/construire-et-deployer/", "2. Construire et déployer", "Hébergement à partir de 95 € HT par mois*"),
    ("offres/integrer-et-internaliser/", "3. Intégrer et internaliser", "Sur devis*"),
    ("tarifs/", "Tarifs", "Nos prix, affichés"),
    ("partenaires/", "Moteurs et partenaires", "Agnostiques, par principe"),
]
SERVICES = [
    ("services/direction-generale/", "Direction générale"),
    ("services/direction-des-operations/", "Direction des opérations"),
    ("services/commercial/", "Commercial"),
    ("services/rh-et-paie/", "Ressources humaines et paie"),
    ("services/finance-et-gestion/", "Finance et gestion"),
    ("services/marketing-et-communication/", "Marketing et communication"),
]
VERTICALES = [
    ("tetes-de-reseau/", "Têtes de réseau"),
    ("direction-performance-externalisee/", "Direction de la performance externalisée"),
]
METIVANCE = [
    ("securite/", "Sécurité et données"),
    ("questions/", "Vos questions"),
    ("cas/", "Cas clients"),
    ("approche/", "Notre approche"),
    ("convictions/", "Nos convictions"),
    ("qui-sommes-nous/", "Qui sommes-nous"),
]


def esc(t):
    return html.escape(t, quote=True)


def _menu(items, avec_small=False):
    out = []
    for it in items:
        if avec_small:
            out.append(f'<a href="@/{it[0]}">{it[1]}<small>{it[2]}</small></a>')
        else:
            out.append(f'<a href="@/{it[0]}">{it[1]}</a>')
    return "".join(out)


def entete():
    nav = (
        '<nav class="nav" aria-label="Navigation principale">'
        f'<details data-menu><summary>Nos offres</summary><div class="menu">{_menu(OFFRES, True)}</div></details>'
        f'<details data-menu><summary>Par service</summary><div class="menu">{_menu(SERVICES)}</div></details>'
        f'<details data-menu><summary>Verticales</summary><div class="menu">{_menu(VERTICALES)}</div></details>'
        '<a href="@/securite/">Sécurité</a>'
        '<a href="@/questions/">Vos questions</a>'
        '<a href="@/cas/">Cas clients</a>'
        '</nav>'
    )
    burger = (
        '<details class="burger" data-menu><summary>Menu</summary><div class="panel">\n'
        '      <a href="@/">Accueil</a>\n'
        f'      <p class="grp">Nos offres</p>{_menu([(o[0], o[1]) for o in OFFRES])}\n'
        f'      <p class="grp">Par service</p>{_menu(SERVICES)}\n'
        f'      <p class="grp">Verticales</p>{_menu(VERTICALES)}\n'
        f'      <p class="grp">Metivance</p>{_menu(METIVANCE + [("glossaire-ia/", "Glossaire IA")])}\n'
        '      <p style="margin-top:20px"><a class="btn" href="@/entretien/" data-cta="menu-mobile" data-calendly>Prenons 30 minutes</a></p>\n'
        '    </div></details>'
    )
    return (
        '<header class="top">\n  <div class="wrap">\n'
        '    <a class="logo" href="@/" aria-label="Metivance, accueil"><img src="@/assets/metivance-logo-horizontal-sombre-transparent.svg" alt="Metivance" width="142" height="34"></a>\n'
        f'    {nav}\n    {burger}\n'
        '    <a class="btn btn-sm" href="@/entretien/" data-cta="header" data-calendly>Prenons 30 minutes</a>\n'
        '  </div>\n</header>'
    )


def pied():
    li = lambda items: "".join(f'<li><a href="@/{i[0]}">{i[1]}</a></li>' for i in items)
    return (
        '<footer class="foot">\n  <div class="wrap">\n    <div class="foot-grid">\n'
        '      <div>\n'
        '        <img src="@/assets/metivance-logo-horizontal-sombre-transparent.svg" alt="Metivance" width="120" height="28">\n'
        '        <p class="signature" style="margin-top:16px">Le métier d\'abord.</p>\n'
        '        <p style="font-size:13px;color:var(--sur-encre);margin:4px 0 0">Hommes. Méthodes. Outils.</p>\n'
        '      </div>\n'
        f'      <div><h2>Nos offres</h2><ul>{li([(o[0], o[1]) for o in OFFRES])}</ul></div>\n'
        f'      <div><h2>Par service</h2><ul>{li(SERVICES)}</ul><h2 style="margin-top:24px">Verticales</h2><ul>{li(VERTICALES)}</ul></div>\n'
        f'      <div><h2>Metivance</h2><ul>{li(METIVANCE)}<li><a href="@/glossaire-ia/">Glossaire IA</a></li></ul>'
        '<h2 style="margin-top:24px">Nous parler</h2><ul>'
        '<li><a href="@/entretien/">Prendre rendez-vous (30 min)</a></li>'
        '<li><a href="@/autodiagnostic/">Faire l\'autodiagnostic</a></li>'
        '<li><a href="#" data-mailto>Écrire un e-mail</a></li></ul></div>\n'
        '    </div>\n'
        '    <div class="legal">\n'
        '      <span>Metivance est une marque Maziaxia.</span>\n'
        '      <a href="@/mentions-legales/">Mentions légales</a>\n'
        '      <a href="@/confidentialite/">Confidentialité</a>\n'
        '      <a href="@/cookies/">Cookies</a>\n'
        '      <a href="@/plan-du-site/">Plan du site</a>\n'
        '    </div>\n  </div>\n</footer>'
    )


RDV_SLIDE = (
    '<aside class="rdv-slide" role="complementary" aria-label="Prendre rendez-vous">\n'
    '  <button class="close" aria-label="Fermer">×</button>\n'
    '  <p class="rdv-slide-eyebrow">Prochaine étape</p>\n'
    '  <p>Un entretien de 30 minutes pour parler de votre entreprise.</p>\n'
    '  <a class="btn btn-sm" href="@/entretien/" data-cta="rdv-slide" data-calendly>Réserver l\'entretien</a>\n'
    '</aside>'
)

SCRIPTS = (
    '<div class="mobile-cta"><a class="btn" href="@/entretien/" data-cta="mobile" data-calendly>Prenons 30 minutes</a></div>\n'
    '<script src="@/js/site.js?v=' + VERSION_CSS + '"></script>\n'
    '<!-- GSAP self-hosté (vendor/ · optionnel · voir vendor/README-GSAP.md). Erreur 404 silencieuse si absent. -->\n'
    '<script src="@/js/vendor/gsap.min.js" defer onerror="this.remove()"></script>\n'
    '<script src="@/js/vendor/ScrollTrigger.min.js" defer onerror="this.remove()"></script>\n'
    '<script src="@/js/animations.js?v=' + VERSION_CSS + '" defer></script>'
)


# ------------------------------------------------------------------ chemins relatifs
def prefixe(chemin):
    profondeur = len([p for p in chemin.strip("/").split("/") if p])
    return "../" * profondeur


def resoudre(texte, chemin):
    p = prefixe(chemin)

    def rep(m):
        attr, cible, ancre = m.group(1), m.group(2), m.group(3) or ""
        if cible == "" or cible.endswith("/"):
            cible = cible + "index.html"
        return f'{attr}="{p}{cible}{ancre}"'

    texte = re.sub(r'srcset="([^"]*)"', lambda m: 'srcset="' + m.group(1).replace("@/", p) + '"', texte)
    return re.sub(r'(href|src)="@/([^"#]*)(#[^"]*)?"', rep, texte)


# ------------------------------------------------------------------ page complète
def page(chemin, titre, description, corps, sujet="Entretien métier", jsonld=None,
         indexable=True, extra_head=""):
    titre_complet = titre if "Metivance" in titre else f"{titre} | Metivance"
    head = [
        "<!doctype html>", '<html lang="fr">', "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{esc(titre_complet)}</title>",
        f'<meta name="description" content="{esc(description)}">',
    ]
    if not indexable:
        head.append('<meta name="robots" content="noindex, nofollow">')
    head += [
        f'<link rel="canonical" href="{SITE}/{chemin}">',
        f'<meta property="og:title" content="{esc(titre_complet)}">',
        f'<meta property="og:description" content="{esc(description)}">',
        '<meta property="og:type" content="website">',
        '<link rel="icon" type="image/svg+xml" href="@/assets/metivance-favicon.svg">',
        '<link rel="icon" type="image/png" href="@/assets/favicon.png">',
        '<link rel="apple-touch-icon" href="@/assets/apple-touch-icon.png">',
        '<link rel="preload" href="@/assets/fonts/ManropeV5VF.woff2" as="font" type="font/woff2" crossorigin>',
        f'<link rel="stylesheet" href="@/css/metivance.css?v={VERSION_CSS}">',
    ]
    if jsonld:
        head.append('<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>")
    if extra_head:
        head.append(extra_head)
    head.append("</head>")
    doc = "\n".join(head) + "\n" + (
        f'<body class="" data-sujet="{esc(sujet)}" data-usage="site">\n'
        '<a class="sr-only skip" href="#contenu">Aller au contenu</a>\n'
        f"{entete()}\n<main id=\"contenu\">\n{corps}\n</main>\n\n{RDV_SLIDE}\n{pied()}\n{SCRIPTS}\n</body>\n</html>\n"
    )
    doc = resoudre(doc, chemin)
    cible = os.path.join(RACINE, chemin, "index.html")
    os.makedirs(os.path.dirname(cible), exist_ok=True)
    with open(cible, "w", encoding="utf-8") as f:
        f.write(doc)
    PAGES_ECRITES.append((chemin, titre, indexable))


# ------------------------------------------------------------------ composants
def hero(titre, lead="", fil=None, baseline="", cta=None, extra="", photo=None):
    crumbs = ""
    if fil:
        lis = ['<li><a href="@/">Accueil</a></li>']
        for lien, nom in fil[:-1]:
            lis.append(f'<li><a href="@/{lien}">{nom}</a></li>')
        lis.append(f"<li>{fil[-1][1]}</li>")
        crumbs = '  <nav aria-label="Fil d\'Ariane"><ol class="crumbs">\n    ' + "\n    ".join(lis) + "\n  </ol></nav>\n"
    if photo:
        from visuels import img, credit
        out = (f'<section class="hero hero-photo"><div class="wrap">\n<div class="hero-texte">\n{crumbs}')
    else:
        out = f'<section class="hero"><div class="wrap">\n{crumbs}'
    if baseline:
        out += f'  <p class="baseline">{baseline}</p>\n'
    out += f"  <h1>{titre}</h1>\n"
    if lead:
        out += f'  <p class="lead">{lead}</p>\n'
    out += extra
    if cta:
        out += '  <div class="hero-cta">' + "".join(cta) + "</div>\n"
    if photo:
        out += (f'</div>\n<figure class="hero-img">{img(photo, eager=True, sizes="(max-width: 900px) 100vw, 45vw")}'
                f'<figcaption>{credit(photo)}</figcaption></figure>\n')
    out += "</div></section>\n"
    return out


def bouton_rdv(position, texte="Prenons 30 minutes", ghost=False):
    cls = "btn btn-ghost" if ghost else "btn"
    return f'<a class="{cls}" href="@/entretien/" data-cta="{position}" data-calendly>{texte}</a>'


def bouton(lien, texte, position, ghost=True):
    cls = "btn btn-ghost" if ghost else "btn"
    return f'<a class="{cls}" href="@/{lien}" data-cta="{position}">{texte}</a>'


def section(titre, contenu, intro="", fond="", ident=""):
    cls = "section" + (f" {fond}" if fond else "")
    idattr = f' id="{ident}"' if ident else ""
    tete = f"<h2>{titre}</h2>" + (f"\n    <p>{intro}</p>" if intro else "")
    return (f'<section class="{cls}"{idattr}><div class="wrap rail">\n'
            f'  <div class="head">{tete}</div>\n  <div>\n{contenu}\n  </div>\n</div></section>\n')


def section_large(titre, contenu, intro="", fond="", ident=""):
    cls = "section" + (f" {fond}" if fond else "")
    idattr = f' id="{ident}"' if ident else ""
    tete = f"<h2>{titre}</h2>" + (f"\n    <p>{intro}</p>" if intro else "")
    return (f'<section class="{cls}"{idattr}><div class="wrap">\n'
            f'  <div class="rail" style="margin-bottom:32px"><div class="head">{tete}</div><div></div></div>\n'
            f"{contenu}\n</div></section>\n")


def paras(*textes):
    return "\n".join(f"<p>{t}</p>" for t in textes)


def liste(items, cls="no"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def engage(items, colonnes=2):
    style = ' style="grid-template-columns:1fr"' if colonnes == 1 else ""
    return f'<ul class="engage"{style}>' + "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in items) + "</ul>"


def faq(questions):
    blocs = "".join(
        f'<details><summary>{q}</summary><div class="a"><p>{r}</p></div></details>' for q, r in questions
    )
    return f'<div class="faq">{blocs}</div>'


def faq_jsonld(questions):
    def brut(t):
        return html.unescape(re.sub(r"<[^>]+>", "", t))
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": brut(q), "acceptedAnswer": {"@type": "Answer", "text": brut(r)}}
            for q, r in questions
        ],
    }


def mention_prix():
    return f'<p class="prix-note">{MENTION_PRIX}</p>'


def carte(lien, titre, tag="", statut="", texte=""):
    out = f'<li><a href="@/{lien}" class="phare-card">'
    if tag:
        out += f'<span class="phare-tag">{tag}</span>'
    out += f"<h3>{titre}</h3>"
    if texte:
        out += f'<p class="carte-texte">{texte}</p>'
    if statut:
        out += statut
    return out + "</a></li>"


def cartes(items):
    return '<ul class="phares-grid">' + "".join(items) + "</ul>"


def statut_mesure(texte="Mesuré"):
    return f'<span class="status">{texte}</span>'


def statut_a_mesurer():
    return '<span class="status pending" style="color:var(--encre);border-color:var(--encre)">À mesurer</span>'


def statut_neutre(texte):
    return f'<span class="status estime">{texte}</span>'


def appel_final(titre="Parlons de votre entreprise.",
                texte="Trente minutes pour comprendre où vous en êtes et ce qui vous ferait vraiment gagner du temps. Sans engagement.",
                position="final"):
    return (
        '<section class="section on-encre"><div class="wrap" style="text-align:center">\n'
        f'  <h2 style="max-width:28ch;margin:0 auto;font-size:clamp(32px,4vw,52px)">{titre}</h2>\n'
        f'  <p class="lead" style="max-width:50ch;margin:24px auto 36px">{texte}</p>\n'
        '  <div class="hero-cta" style="justify-content:center">\n'
        f'    {bouton_rdv(position + "-rdv")}\n'
        f'    <a class="btn btn-ghost" href="#" data-mailto data-cta="{position}-email">Poser une question par e-mail</a>\n'
        "  </div>\n</div></section>\n"
    )


def ba(lignes, avant="Aujourd'hui", apres="Avec l'outil"):
    corps = "".join(
        f'<tr><th scope="row">{t}</th><td class="before">{a}</td><td class="after">{b}</td></tr>' for t, a, b in lignes
    )
    return (
        '<div class="table-wrap"><table class="ba ba3"><thead><tr><th scope="col">Tâche</th>'
        f'<th scope="col">{avant}</th><th scope="col" class="after">{apres}</th></tr></thead>'
        f"<tbody>{corps}</tbody></table></div>"
    )
