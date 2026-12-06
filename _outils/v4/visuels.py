"""Illustrations et schémas Metivance (SVG), style trait, palette de la marque."""
import os

ENCRE = "#102942"
TERRE = "#A84E30"
CRAIE = "#F4F1EA"
PIERRE = "#D8D4CB"
PIERRE_F = "#6B655A"
OCRE = "#D9A32A"
OK_BG, OK_TX = "#D4E6C8", "#1F3B10"
WA_BG, WA_TX = "#FBF4E0", "#6B4F10"
KO_BG, KO_TX = "#F4D4CA", "#5D1F0F"
FONT = "Manrope, 'Segoe UI', system-ui, sans-serif"


def svg(w, h, corps, titre):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{titre}" '
            f'font-family="{FONT}"><title>{titre}</title>{corps}</svg>')


def t(x, y, s, taille=14, poids=500, coul=ENCRE, ancre="start"):
    return f'<text x="{x}" y="{y}" font-size="{taille}" font-weight="{poids}" fill="{coul}" text-anchor="{ancre}">{s}</text>'


def lignes(x, y, liste, taille=13, coul=ENCRE, ancre="start", inter=17, poids=500):
    return "".join(t(x, y + i * inter, s, taille, poids, coul, ancre) for i, s in enumerate(liste))


def perso(x, y, e=1.0, coul=ENCRE, plein=False, trait=2.4):
    """Personnage simple : tête + buste arrondi. (x, y) = pied du buste, centré."""
    r = 9 * e
    fill = coul if plein else "none"
    return (f'<g stroke="{coul}" stroke-width="{trait}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle cx="{x}" cy="{y - 34 * e}" r="{r}"/>'
            f'<path d="M{x - 17 * e},{y} v-6 a{17 * e},{14 * e} 0 0 1 {34 * e},0 v6"/></g>')


# ---------------------------------------------------------------- S1 trois niveaux
def s1_niveaux():
    w, h = 760, 380
    c = f'<rect width="{w}" height="{h}" fill="{CRAIE}"/>'
    # marches
    marches = [(40, 300, 220, 60), (260, 230, 230, 130), (490, 160, 230, 200)]
    for i, (x, y, mw, mh) in enumerate(marches):
        c += f'<rect x="{x}" y="{y}" width="{mw}" height="{mh}" fill="#fff" stroke="{ENCRE}" stroke-width="2.4"/>'
        c += t(x + 16, y + 28, f"NIVEAU {i + 1}", 12, 800, TERRE)
    # niveau 1 : personne + livre (charte) + écran
    c += perso(90, 300, 1.1)
    c += (f'<g stroke="{ENCRE}" stroke-width="2.2" fill="none" stroke-linejoin="round">'
          f'<path d="M130,296 v-34 l22,-6 l22,6 v34 l-22,-6 z"/><path d="M152,256 v34"/></g>')
    c += lignes(56, 222, ["Charte, outils communs,", "formation"], 12, PIERRE_F, "start", 15)
    # niveau 2 : deux personnes + engrenage
    c += perso(320, 230, 1.1) + perso(370, 230, 1.1, TERRE)
    gx, gy = 440, 196
    dents = "".join(
        f'<rect x="{gx - 4}" y="{gy - 24}" width="8" height="9" fill="{ENCRE}" transform="rotate({a} {gx} {gy})"/>'
        for a in range(0, 360, 45))
    c += dents + f'<circle cx="{gx}" cy="{gy}" r="17" fill="#fff" stroke="{ENCRE}" stroke-width="2.4"/><circle cx="{gx}" cy="{gy}" r="6" fill="none" stroke="{ENCRE}" stroke-width="2.2"/>'
    c += lignes(300, 150, ["Des outils simples,", "service par service"], 12, PIERRE_F, "start", 15)
    # niveau 3 : systèmes reliés
    bx = [(540, 110), (620, 80), (690, 115)]
    for x, y in bx:
        c += f'<rect x="{x - 18}" y="{y - 14}" width="36" height="28" rx="4" fill="#fff" stroke="{ENCRE}" stroke-width="2.2"/>'
    c += f'<path d="M558,104 L602,86 M638,86 L672,108 M558,116 L672,118" stroke="{TERRE}" stroke-width="2.2" fill="none" stroke-dasharray="4 4"/>'
    c += perso(600, 160, 1.1)
    c += lignes(520, 45, ["Intégré à vos systèmes,", "sur nos serveurs ou les vôtres"], 12, PIERRE_F, "start", 15)
    # titres
    c += lignes(56, 345, ["Se familiariser"], 15, ENCRE, "start", 0, 800)
    c += t(276, 278, "Construire et déployer", 15, 800)
    c += t(506, 208, "Intégrer et internaliser", 15, 800)
    # entrée libre
    c += t(380, 376, "On peut entrer par n'importe quelle marche.", 13, 600, TERRE, "middle")
    return "s1-trois-niveaux", svg(w, h, c, "Les trois niveaux d'accompagnement, présentés comme un escalier")


# ---------------------------------------------------------------- S2 trois chemins
def s2_chemins():
    w, h = 760, 400
    c = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    # vos données
    c += (f'<g stroke="{ENCRE}" stroke-width="2.4" fill="#fff">'
          f'<rect x="40" y="168" width="70" height="86" rx="4"/><rect x="48" y="160" width="70" height="86" rx="4"/>'
          f'</g><path d="M60,182 h40 M60,196 h40 M60,210 h28" stroke="{PIERRE_F}" stroke-width="2"/>')
    c += lignes(83, 280, ["Vos", "données"], 14, ENCRE, "middle", 17, 800)
    ys = [80, 205, 330]
    tags = [("Le moins protégé", KO_BG, KO_TX), ("Mieux protégé", WA_BG, WA_TX), ("Le plus protégé", OK_BG, OK_TX)]
    titres = ["Compte gratuit ou personnel", "Compte entreprise", "IA hébergée pour vous, en Europe"]
    textes = [["Aucun contrat. Les conversations", "peuvent entraîner les modèles."],
              ["Pas d'entraînement. Traité chez", "l'éditeur, parfois hors d'Europe."],
              ["Un espace fermé, dédié", "à votre entreprise. Rien n'en sort."]]
    for i, y in enumerate(ys):
        dash = ' stroke-dasharray="6 6"' if i == 0 else ""
        c += f'<path d="M122,210 C200,210 200,{y} 280,{y}" stroke="{ENCRE}" stroke-width="2.2" fill="none"{dash}/>'
        c += f'<path d="M272,{y - 6} l9,6 l-9,6" stroke="{ENCRE}" stroke-width="2.2" fill="none"/>'
        # icône de destination
        ix, iy = 320, y
        if i == 0:
            c += (f'<path d="M{ix - 26},{iy + 14} a12,12 0 0 1 2,-24 a16,16 0 0 1 30,-4 a12,12 0 0 1 20,10 a10,10 0 0 1 0,18 z" '
                  f'fill="#fff" stroke="{ENCRE}" stroke-width="2.4"/>')
            # fuite
            c += f'<path d="M{ix + 30},{iy - 6} q24,-26 52,-24" stroke="{TERRE}" stroke-width="2.2" fill="none" stroke-dasharray="4 5"/><path d="M{ix + 76},{iy - 36} l8,6 l-9,4" stroke="{TERRE}" stroke-width="2.2" fill="none"/>'
        elif i == 1:
            c += (f'<g stroke="{ENCRE}" stroke-width="2.4" fill="#fff"><rect x="{ix - 22}" y="{iy - 22}" width="44" height="40"/>'
                  f'<path d="M{ix - 26},{iy - 22} h52 l-26,-14 z"/></g>'
                  f'<path d="M{ix - 12},{iy - 10} v20 M{ix},{iy - 10} v20 M{ix + 12},{iy - 10} v20" stroke="{ENCRE}" stroke-width="2"/>')
        else:
            c += (f'<rect x="{ix - 26}" y="{iy - 20}" width="52" height="40" rx="6" fill="#fff" stroke="{ENCRE}" stroke-width="2.4"/>'
                  f'<rect x="{ix - 8}" y="{iy - 4}" width="16" height="13" rx="2" fill="{ENCRE}"/>'
                  f'<path d="M{ix - 5},{iy - 4} v-5 a5,5 0 0 1 10,0 v5" stroke="{ENCRE}" stroke-width="2.2" fill="none"/>')
        tg, bg, tx = tags[i]
        c += f'<rect x="372" y="{y - 40}" width="{len(tg) * 7.4 + 18}" height="22" rx="11" fill="{bg}"/>' + t(381, y - 25, tg, 12, 700, tx)
        c += t(372, y - 2, titres[i], 16, 800)
        c += lignes(372, y + 18, textes[i], 13, PIERRE_F, "start", 17)
    # jauge
    c += f'<defs><linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{KO_BG}"/><stop offset="1" stop-color="{OK_BG}"/></linearGradient></defs>'
    c += f'<rect x="700" y="50" width="16" height="320" rx="8" fill="url(#g2)" stroke="{PIERRE}"/>'
    c += f'<path d="M708,330 v-260 M700,82 l8,-12 l8,12" stroke="{ENCRE}" stroke-width="2" fill="none"/>'
    c += t(708, 392, "protection", 11, 700, PIERRE_F, "middle")
    return "s2-trois-chemins", svg(w, h, c, "Trois chemins pour vos données, du moins protégé au plus protégé")


# ---------------------------------------------------------------- S3 classement
def s3_classement():
    w, h = 760, 330
    c = f'<rect width="{w}" height="{h}" fill="{CRAIE}"/>'
    cols = [
        ("Autorisé", "✓", OK_BG, OK_TX, "Dans les outils validés",
         ["Contenus publics", "Rédaction sans nom", "ni chiffre sensible", "Idées, formules sur", "données fictives"]),
        ("Après anonymisation", "~", WA_BG, WA_TX, "Sur un compte de l'entreprise",
         ["Procédures internes", "Chiffres agrégés", "Comptes rendus", "sans noms"]),
        ("Interdit", "✕", KO_BG, KO_TX, "Dans tout outil non validé",
         ["Santé, paie, évaluations", "CV, contrats nominatifs", "Mots de passe"]),
    ]
    for i, (nom, sym, bg, tx, ou, ex) in enumerate(cols):
        x = 30 + i * 240
        c += f'<rect x="{x}" y="30" width="220" height="250" rx="10" fill="#fff" stroke="{PIERRE}" stroke-width="1.5"/>'
        c += f'<rect x="{x}" y="30" width="220" height="62" rx="10" fill="{bg}"/><rect x="{x}" y="80" width="220" height="12" fill="{bg}"/>'
        c += f'<circle cx="{x + 30}" cy="61" r="15" fill="#fff"/>' + t(x + 30, 67, sym, 17, 800, tx, "middle")
        c += t(x + 54, 66, nom, 15, 800, tx)
        c += t(x + 16, 118, ou, 13, 700, ENCRE)
        # documents
        for j, s in enumerate(ex):
            yy = 146 + j * 24
            c += f'<circle cx="{x + 22}" cy="{yy - 4}" r="3.5" fill="{tx}"/>' if not s[0].islower() else ""
            c += t(x + 34, yy, s, 13, 500, ENCRE)
    c += f'<rect x="30" y="292" width="700" height="30" rx="6" fill="{ENCRE}"/>'
    c += t(380, 312, "Règle du doute : dans le doute, la donnée va dans la catégorie la plus protégée.", 13, 700, "#fff", "middle")
    return "s3-classement-donnees", svg(w, h, c, "Classement des données en trois catégories")


# ---------------------------------------------------------------- S4 grilles de 20 personnes (chiffres mesurés)
def s4_vingt():
    w, h = 760, 300
    c = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    lignes_ = [(18, "18 sur 20", "utilisaient déjà une IA dans leur travail"),
               (10, "la moitié", "le faisaient sur un compte gratuit ou perso."),
               (19, "19 sur 20", "ne connaissaient aucune règle sur ce qui est permis")]
    for r, (n, chiffre, txt) in enumerate(lignes_):
        y0 = 70 + r * 95
        for k in range(20):
            x = 30 + k * 20
            on = k < n
            c += perso(x, y0, 0.55, OCRE if on else PIERRE, plein=on, trait=1.6)
        c += t(450, y0 - 22, chiffre, 22, 800, ENCRE)
        c += t(450, y0, txt, 12.5, 500, PIERRE_F)
    return "s4-vingt-personnes", svg(w, h, c, "Sur 20 personnes interrogées : 18 utilisaient une IA, la moitié sur un compte personnel, 19 ne connaissaient aucune règle")


# ---------------------------------------------------------------- S5 cailloux
def s5_cailloux():
    w, h = 760, 300
    c = f'<rect width="{w}" height="{h}" fill="{CRAIE}"/>'
    c += f'<path d="M20,220 C200,200 360,240 520,215 S700,200 740,210" stroke="{PIERRE}" stroke-width="26" fill="none" stroke-linecap="round"/>'
    noms = ["Direction", "Opérations", "Commercial", "RH et paie", "Finance", "Marketing"]
    xs = [120, 220, 320, 420, 520, 620]
    for i, (x, n) in enumerate(zip(xs, noms)):
        y = 214 + (6 if i % 2 else -4)
        rx = 26 + (i % 3) * 3
        retire = i in (1, 3, 4)
        style = f'fill="none" stroke="{PIERRE_F}" stroke-dasharray="4 4"' if retire else f'fill="#fff" stroke="{ENCRE}"'
        c += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="16" {style} stroke-width="2.2"/>'
        c += t(x, y + 46, n, 12.5, 700, ENCRE, "middle")
        # flèche « on les retire »
        if i in (1, 3, 4):
            c += f'<ellipse cx="{x}" cy="{y - 88}" rx="{rx}" ry="16" fill="#fff" stroke="{ENCRE}" stroke-width="2.2"/>'
            c += f'<path d="M{x},{y - 22} v-46" stroke="{TERRE}" stroke-width="2.2" stroke-dasharray="4 4"/><path d="M{x - 6},{y - 60} l6,-10 l6,10" stroke="{TERRE}" stroke-width="2.2" fill="none"/>'
    c += perso(50, 205, 1.2)
    c += lignes(30, 50, ["Les cailloux dans la chaussure :", "les tâches indispensables qui prennent des heures."], 15, ENCRE, "start", 21, 700)
    c += t(700, 112, "Nous les retirons,", 13, 700, TERRE, "end") + t(700, 129, "un par un.", 13, 700, TERRE, "end")
    return "s5-cailloux", svg(w, h, c, "Les cailloux dans la chaussure, service par service")


# ---------------------------------------------------------------- S6 double compétence
def s6_double():
    w, h = 760, 340
    c = f'<rect width="{w}" height="{h}" fill="#fff"/>'
    c += f'<circle cx="290" cy="170" r="140" fill="{CRAIE}" stroke="{ENCRE}" stroke-width="2.4"/>'
    c += f'<circle cx="470" cy="170" r="140" fill="{CRAIE}" fill-opacity=".6" stroke="{TERRE}" stroke-width="2.4"/>'
    c += perso(230, 110, 1.1) + perso(530, 110, 1.1, TERRE)
    c += lignes(225, 145, ["Praticiens", "des métiers"], 15, ENCRE, "middle", 19, 800)
    c += lignes(225, 196, ["comprendre le besoin,", "mesurer la valeur"], 12.5, PIERRE_F, "middle", 16)
    c += lignes(535, 145, ["Ingénieurs"], 15, TERRE, "middle", 19, 800)
    c += lignes(535, 176, ["concevoir, héberger,", "maintenir"], 12.5, PIERRE_F, "middle", 16)
    c += lignes(380, 160, ["Un projet", "qui tient", "dans la durée"], 13.5, ENCRE, "middle", 18, 800)
    return "s6-double-competence", svg(w, h, c, "La double compétence : praticiens des métiers et ingénieurs")


# ---------------------------------------------------------------- S7 temps rendu au terrain (chiffre mesuré)
def s7_temps():
    w, h = 760, 280
    c = f'<rect width="{w}" height="{h}" fill="{ENCRE}"/>'
    cx, cy, r = 160, 130, 72
    c += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#C9D3DF" stroke-width="3"/>'
    # part de 25 % (milieu de la fourchette 20-30 %)
    c += f'<path d="M{cx},{cy} L{cx},{cy - r} A{r},{r} 0 0 1 {cx + r},{cy} Z" fill="{OCRE}"/>'
    c += f'<path d="M{cx},{cy} L{cx},{cy - r + 16}" stroke="{ENCRE}" stroke-width="3"/><path d="M{cx},{cy} L{cx - 40},{cy + 26}" stroke="#C9D3DF" stroke-width="3"/>'
    c += f'<circle cx="{cx}" cy="{cy}" r="5" fill="#C9D3DF"/>'
    # flèche vers le terrain
    c += f'<path d="M270,120 C350,80 420,80 480,118" stroke="{OCRE}" stroke-width="2.6" fill="none"/><path d="M470,108 l12,12 l-16,4" stroke="{OCRE}" stroke-width="2.6" fill="none"/>'
    # point de vente
    c += (f'<g stroke="#fff" stroke-width="2.4" fill="none" stroke-linejoin="round"><path d="M520,200 v-70 h140 v70 z"/>'
          f'<path d="M510,130 l20,-30 h120 l20,30 z"/><rect x="545" y="150" width="34" height="50"/><rect x="600" y="150" width="40" height="28"/></g>')
    c += perso(690, 200, 1.0, "#fff")
    c += t(390, 62, "20 à 30 %", 28, 800, OCRE, "middle")
    c += t(380, 250, "du temps des animateurs récupéré, réinvesti sur le terrain", 14, 600, "#fff", "middle")
    return "s7-temps-rendu", svg(w, h, c, "20 à 30 % du temps des animateurs récupéré et réinvesti sur le terrain")


# ---------------------------------------------------------------- S8 l'humain garde la main
def s8_boucle():
    w, h = 760, 300
    c = f'<rect width="{w}" height="{h}" fill="{CRAIE}"/>'
    etapes = [("L'outil prépare", "rassemble, rédige un 1er jet"),
              ("La personne vérifie", "corrige, complète, décide"),
              ("La personne valide", "rien ne part sans elle")]
    for i, (a, b) in enumerate(etapes):
        x = 60 + i * 240
        coul = ENCRE if i == 0 else TERRE
        c += f'<rect x="{x}" y="90" width="200" height="110" rx="12" fill="#fff" stroke="{coul}" stroke-width="2.4"/>'
        if i == 0:
            c += (f'<rect x="{x + 80}" y="104" width="40" height="30" rx="4" fill="none" stroke="{ENCRE}" stroke-width="2.2"/>'
                  f'<path d="M{x + 88},{116} h24 M{x + 88},{124} h16" stroke="{ENCRE}" stroke-width="2"/>')
        else:
            c += perso(x + 100, 140, 0.8, TERRE)
        c += t(x + 100, 162, a, 14.5, 800, coul, "middle")
        c += t(x + 100, 182, b, 11.5, 500, PIERRE_F, "middle")
        if i < 2:
            c += f'<path d="M{x + 206},145 h28" stroke="{ENCRE}" stroke-width="2.4"/><path d="M{x + 226},139 l8,6 l-8,6" stroke="{ENCRE}" stroke-width="2.4" fill="none"/>'
    c += t(380, 50, "Exemple de circuit : l'outil assiste, l'humain décide.", 16, 800, ENCRE, "middle")
    c += t(380, 250, "Schéma de principe, à adapter à chaque cas.", 12, 500, PIERRE_F, "middle")
    return "s8-humain-decide", svg(w, h, c, "Circuit de principe : l'outil prépare, la personne vérifie et valide")



TOUS = [s1_niveaux, s2_chemins, s3_classement, s4_vingt, s5_cailloux, s6_double, s7_temps, s8_boucle]
_CACHE = {}


def schema(code, legende=""):
    """Schéma SVG en ligne. code : 's1' à 's8'."""
    if not _CACHE:
        for f in TOUS:
            nom, contenu = f()
            _CACHE[nom[:2]] = contenu
    cap = f"<figcaption>{legende}</figcaption>" if legende else ""
    return f'<figure class="schema visuel">{_CACHE[code]}{cap}</figure>'


# ------------------------------------------------------------------ photos (licence Unsplash)
PHOTOS = {
    "p01": ("Mains qui organisent des post-its sur une table d'atelier", "FORTYTWO", "MDu-53qRVr4"),
    "p02": ("Groupe au travail autour d'une table couverte de documents", "FORTYTWO", "dEcBKGZS0P8"),
    "p03": ("Trois personnes en séance de travail autour d'une table", "CoWomen", "3ALW9V3jNkc"),
    "p04": ("Personne au travail sur un ordinateur portable", "Luke Southern", "9yCYGgPe5Kg"),
    "p05": ("Mains sur le clavier d'un ordinateur portable", "Štefan Štefančík", "5p_7M5MP2Iw"),
    "p06": ("Commerçant souriant au comptoir avec une cliente", "Clay Banks", "Ox6SW103KtM"),
    "p07": ("Barista souriante derrière le comptoir d'un café", "Brooke Cagle", "8jp-6SjVibM"),
    "p08": ("Boulanger derrière la vitrine de sa boutique", "Anh Tran", "qPQqZ0y-rJ0"),
    "p09": ("Gérant dans les rayons de son magasin", "Centre for Ageing Better", "FsQ0fGd4Xfw"),
    "p10": ("Gérante debout devant le comptoir de son commerce", "Vitaly Gariev", "QGg-vsPYbu8"),
    "p11": ("Fleuriste au travail dans sa boutique", "Ellicia", "24HcJhf0u6M"),
    "p12": ("Accueil d'une cliente au comptoir, avec une tablette", "Blake Wisz", "GFrBMipOd_E"),
    "p13": ("Une animatrice présente devant un groupe attentif", "Vitaly Gariev", "H5yZPwHtNgk"),
    "p14": ("Présentation à des collègues en salle de réunion", "Vitaly Gariev", "SvYifX5HkeQ"),
    "p15": ("Grande table de réunion, chacun devant son ordinateur", "Christina @ wocintechchat.com", "faEfWCdOKIg"),
    "p16": ("Deux personnes face à face, une tasse à la main", "Priscilla Du Preez", "K8XYGbw4Ahg"),
    "p17": ("Échange autour d'un café", "Priscilla Du Preez", "3gAiajAfjXI"),
}


def credit(code):
    _, auteur, ident = PHOTOS[code]
    return (f'Photo : <a href="https://unsplash.com/photos/{ident}" rel="noopener">{auteur}</a> / Unsplash')


def img(code, cls="", eager=False, sizes="(max-width: 900px) 100vw, 50vw"):
    alt = PHOTOS[code][0]
    charge = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="@/assets/photos/{code}-1600.jpg" '
            f'srcset="@/assets/photos/{code}-800.jpg 800w, @/assets/photos/{code}-1600.jpg 1600w" '
            f'sizes="{sizes}" alt="{alt}" {charge} decoding="async">')


def photo(code, cls="", eager=False):
    return (f'<figure class="photo{(" " + cls) if cls else ""}">{img(code, eager=eager)}'
            f'<figcaption>{credit(code)}</figcaption></figure>')


def bande(codes):
    """Mosaïque de photos sur toute la largeur."""
    return ('<div class="bande-photos">' + "".join(photo(c) for c in codes) + "</div>")


PICTOS_SERVICES = {
    "services/direction-generale/": "cap",
    "services/direction-des-operations/": "reseau",
    "services/commercial/": "echange",
    "services/rh-et-paie/": "hommes",
    "services/finance-et-gestion/": "carnet",
    "services/marketing-et-communication/": "sourire",
}
