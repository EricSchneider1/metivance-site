"""Qui sommes-nous, notre approche, nos convictions, et retouches des pages conservées
(entretien, glossaire)."""
import os
import re

from gabarit import RACINE, appel_final, bouton_rdv, engage, hero, liste, page, paras, resoudre, section
from visuels import credit, img, schema


def qui_sommes_nous():
    corps = hero("Deux compétences qui se parlent rarement.", fil=[("qui-sommes-nous/", "Qui sommes-nous")],
                 baseline="Qui sommes-nous")
    corps += section(
        "La double compétence",
        paras(
            "Écrire du code devient à la portée de tous. La difficulté n'est plus là. Elle est de comprendre un besoin, d'en mesurer la valeur, de le traduire en un projet réaliste, puis de le faire vivre dans la durée.",
            "C'est pourquoi notre équipe réunit des praticiens qui ont exercé les métiers de l'entreprise pendant des années (direction, développement, animation, pilotage, commercial) et des ingénieurs qui conçoivent, hébergent, sécurisent et maintiennent les solutions. Les premiers savent ce qui fait gagner du temps. Les seconds savent comment le construire proprement.",
        ) + schema("s6"),
    )
    corps += section(
        "Le fondateur",
        '<div class="fondateur"><div class="portrait-large" aria-hidden="true">ES</div><div>'
        '<p class="lead-encre">Eric Schneider dirige Metivance.</p>'
        "<p>Depuis plus de 30 ans, il pratique les métiers des têtes de réseau&nbsp;: développer, animer, piloter, manager. Franchise, succursales, commerce associé&nbsp;; restauration, commerce de détail, services à la personne, équipement de la maison.</p>"
        "</div></div>",
        fond="on-craie",
    )
    corps += section(
        "Notre engagement",
        '<p class="lead-encre">Si nous ne savons pas faire, nous vous le disons.</p>'
        + paras("Si nous ne sommes pas convaincus de vous apporter de la valeur, nous vous le disons aussi, et nous vous orientons vers ceux qui sauront.")
        + '<p style="margin-top:20px"><a class="link-quiet" href="@/convictions/">Nos convictions</a> &nbsp;·&nbsp; <a class="link-quiet" href="@/approche/">Notre approche</a></p>',
    )
    corps += section(
        "Vous êtes prescripteur ?",
        '<p class="lead-encre">Vous pouvez nous adresser un client sans risque.</p>'
        + paras("Si son sujet n'est pas pour nous, nous le lui disons et nous l'orientons vers ceux qui sauront. Nos cas sont présentés anonymisés : aucun client n'est cité sans son accord écrit.")
        + f'<p style="margin-top:24px">{bouton_rdv("qui")}</p>',
        intro="Expert-comptable, avocat, banquier, fédération, investisseur.",
        fond="on-craie",
    )
    corps += section(
        "La société",
        '<dl class="data" style="grid-template-columns:1fr">'
        "<div><dt>Marque</dt><dd>Metivance, marque de MAZIAXIA.</dd></div>"
        "<div><dt>Forme</dt><dd>SAS au capital de 3 000 €.</dd></div>"
        "<div><dt>Siège</dt><dd>2 T rue de la Gagnerie, 44980 Sainte-Luce-sur-Loire.</dd></div>"
        "<div><dt>Identifiants</dt><dd>SIREN 899 123 640, RCS Nantes, TVA FR73899123640.</dd></div>"
        "<div><dt>Direction</dt><dd>Eric Schneider, président.</dd></div>"
        "</dl>",
        fond="on-encre",
    )
    page("qui-sommes-nous/", "Qui sommes-nous : la compétence métier et la compétence technique",
         "Metivance réunit des praticiens qui ont exercé les métiers de l'entreprise et des ingénieurs qui conçoivent, hébergent et maintiennent les solutions.",
         corps)


def approche():
    etapes = [
        ("Écouter", "Nous partons de votre situation et de vos équipes, souvent par un questionnaire et des entretiens."),
        ("Comprendre", "Nous analysons la valeur en jeu, service par service, et nous la traduisons en solution simple."),
        ("Prototyper", "Nous construisons une maquette qui fonctionne, sur un cas réel."),
        ("Mesurer", "Temps gagné, erreurs évitées, qualité : l'indicateur est fixé avant de construire."),
        ("Sécuriser", "Si le gain est prouvé, nous passons sur des outils professionnels et maîtrisés, avec vos données hébergées en Europe."),
        ("Déployer", "Avec vos équipes, jusqu'à ce qu'elles se l'approprient."),
    ]
    ol = '<ol class="etapes">' + "".join(
        f'<li><div class="et-head"><b>{i + 1:02d}</b><h3>{t}</h3></div><p>{d}</p></li>' for i, (t, d) in enumerate(etapes)) + "</ol>"
    corps = hero(
        "Hommes. Méthodes. Outils.",
        "Trois leviers, toujours dans cet ordre. Aucun ne tient seul.",
        fil=[("approche/", "Notre approche")], baseline="Notre approche",
        photo="p17",
    )
    corps += section(
        "Notre mission",
        paras(
            "Apporter de la performance aux entreprises, maintenant et pour longtemps. Maintenant, par des gains mesurés : du temps rendu, des erreurs évitées, des décisions mieux informées. Pour longtemps, parce que des usages maîtrisés, des données protégées et des équipes autonomes augmentent la valeur de l'entreprise elle-même.",
            "Une heure gagnée ne vaut que si elle est réinvestie : auprès d'un client, d'un collaborateur, d'un projet qui attendait. C'est pourquoi nous mesurons le temps gagné, et aussi ce qu'il devient.",
        ),
    )
    corps += section(
        "Pourquoi cet ordre",
        '<div class="tripod" style="margin-top:0">'
        '<div><img src="@/assets/pictos/picto-hommes.svg" alt=""><b>Hommes</b><p>On construit avec les équipes et pour elles. On s\'assure que l\'outil est utilisable, et utilisé.</p></div>'
        '<div><img src="@/assets/pictos/picto-methodes.svg" alt=""><b>Méthodes</b><p>On définit le problème avant de chercher l\'outil. La solution est souvent dans la définition.</p></div>'
        '<div><img src="@/assets/pictos/picto-outils.svg" alt=""><b>Outils</b><p>IA, automatisations, données. Un outil ne vaut que s\'il est utilisable, et utilisé.</p></div>'
        "</div>"
        + '<ul class="no" style="margin-top:40px">'
        "<li>Parce qu'un outil, aussi bon soit-il, doit être utilisable. Une pioche prise à l'envers donne moins de résultats.</li>"
        "<li>Parce que la performance se mesure. Sinon, elle n'existe pas.</li>"
        "<li>Parce que rien ne sert de sécuriser et de déployer ce qui n'a pas fait ses preuves.</li></ul>",
        intro="Les gisements de performance sont le plus souvent chez ceux qui font.",
        fond="on-craie",
    )
    corps += section(
        "Notre méthode",
        ol + '<p class="rule">Cette méthode n\'est pas un dogme. Nous l\'adaptons au contexte quand c\'est plus efficace. Une règle ne change pas : rien ne sert de sécuriser et de déployer ce qui n\'a pas fait ses preuves.</p>',
        intro="Six temps, dans cet ordre.",
    )
    corps += section(
        "Ce que nous pensons de l'intelligence artificielle",
        paras(
            "L'intelligence artificielle n'est pas réellement intelligente. Elle reproduit des structures et des relations observées dans ses données. Elle peut se tromper avec aplomb, s'appuyer sur des sources obsolètes, reproduire nos propres biais.",
            "Ce qui la rend utile, ce sont les assistants capables d'enchaîner des tâches : aller chercher l'information, comparer, contrôler, préparer une décision. C'est là que se trouvent les vrais gains de temps. C'est aussi là que l'erreur coûte le plus cher si personne ne vérifie.",
            "D'où deux règles de travail. Plus l'outil est puissant, plus les compétences humaines comptent. Et dans nos solutions, les chiffres sont calculés par du code, contrôlables ; l'IA rédige et analyse à partir de ces chiffres, elle ne les invente pas.",
        ),
        fond="on-encre",
    )
    corps += section(
        "Les six compétences humaines que nous cultivons",
        engage([
            ("L'esprit critique", "Analyser, évaluer et remettre en question ce que l'outil produit."),
            ("La lucidité", "Repérer les biais et les erreurs de raisonnement, y compris les sources inappropriées, obsolètes ou fausses."),
            ("La rigueur", "Relire, vérifier, réviser. Toujours."),
            ("Le sens éthique et la responsabilité", "Mesurer l'impact des données utilisées, respecter la vie privée."),
            ("L'adaptabilité", "Les outils changent en permanence ; ce qui est vrai aujourd'hui ne le sera peut-être plus demain."),
            ("Le bon sens", "Il trouve souvent la solution simple à une situation qui paraissait compliquée. Le bon sens n'est pas technique, et ne le sera jamais."),
        ]),
        intro="Plus l'outil est puissant, plus elles comptent.",
        fond="on-craie",
    )
    corps += section(
        "Ce que nous ne faisons pas",
        liste([
            "De l'IA parce que c'est la mode, ou des outils pour les outils.",
            "Ce que nous jugeons contraire à l'éthique ou à nos valeurs.",
            "Du conseil seul : nous ne parlons pas seulement, nous faisons.",
            "La responsabilité réglementaire à votre place : nous vous aidons, nous ne nous substituons pas à vos conseils.",
            "Des projets qui dépassent ce que nous savons faire. Dans ce cas, nous le disons.",
        ]),
    )
    corps += appel_final(position="approche")
    page("approche/", "Notre approche : hommes, méthodes, outils",
         "Écouter, comprendre, prototyper, mesurer, sécuriser, déployer. La méthode Metivance, ce que nous pensons de l'IA, et les six compétences humaines que nous cultivons.",
         corps)


def convictions():
    corps = hero("Le métier d'abord.", fil=[("convictions/", "Nos convictions")], baseline="Nos convictions")
    corps += (
        '<section class="section"><div class="wrap wrap-narrow manifeste">\n'
        + paras(
            "Nous ne vendons pas de l'intelligence artificielle. Nous partons de votre métier, et nous cherchons ce qui vous fera réellement gagner du temps, de la qualité ou de la sérénité.",
            "L'IA est déjà dans votre entreprise. Vos équipes s'en servent, souvent sur des comptes personnels, sans règle claire, avec des données qui partent on ne sait où. Le sujet n'est plus de savoir s'il faut s'y mettre. Il est de reprendre la main.",
            "Nous ne vous vendons pas du temps gagné. Nous vous rendons le temps de faire votre métier. Dans chaque service, il y a des cailloux dans la chaussure : ces tâches indispensables qui prennent des heures et n'animent personne. Nous les retirons, et vos équipes les consacrent à vos clients, à vos projets, à ce qui fait la valeur de leur travail.",
            "L'intelligence artificielle n'est pas réellement intelligente. Bien utilisée, c'est un outil remarquable. Mal utilisée, c'est une pioche prise à l'envers. Nous ne faisons pas de l'IA parce que c'est la mode : nous la mettons là où elle sert, et nous le disons quand elle ne sert à rien.",
            "Nous avançons en trois temps. D'abord, se familiariser : faire le point sur vos usages, vos outils et vos risques, choisir des outils communs, poser une charte, former vos équipes. Ensuite, construire et déployer, service par service, des outils simples qui font gagner du temps, avec vous ou pour vous. Enfin, pour ceux qui en ont besoin, intégrer et internaliser des solutions développées pour votre entreprise.",
            "Vos données ne sont pas un détail. Nous les hébergeons en Europe, sur des serveurs sécurisés, à un coût qui n'a rien à voir avec celui d'un serveur installé chez vous. Et nous expliquons à votre responsable informatique, dans son langage, où elles vont et comment elles sont protégées.",
            "Nous réunissons deux compétences qui se parlent rarement : celle de ceux qui ont exercé vos métiers, et celle de ceux qui construisent les outils. C'est ce qui nous permet de traduire un besoin en solution, puis de la tenir dans la durée.",
            "Et si nous ne savons pas faire, nous vous le disons. Si nous ne sommes pas convaincus de vous apporter de la valeur, nous vous le disons aussi.",
        )
        + '\n<p class="lead-encre" style="margin-top:32px">Metivance. Le métier d\'abord. Le reste, on s\'en occupe.</p>'
        + '\n<p style="margin-top:24px"><a class="link-quiet" href="@/approche/">Lire notre approche</a> &nbsp;·&nbsp; <a class="link-quiet" href="@/offres/">Nos trois offres</a></p>'
        + "\n</div></section>\n"
    )
    corps += appel_final(position="convictions")
    page("convictions/", "Nos convictions : le métier d'abord",
         "Le manifeste Metivance : partir du métier, reprendre la main sur l'IA, rendre aux équipes le temps de faire leur métier, protéger les données, dire quand l'IA ne sert à rien.",
         corps)


# ------------------------------------------------------------------ retouches de pages conservées
def _lire(chemin):
    with open(os.path.join(RACINE, chemin, "index.html"), encoding="utf-8") as f:
        return f.read()


def _ecrire(chemin, contenu):
    with open(os.path.join(RACINE, chemin, "index.html"), "w", encoding="utf-8") as f:
        f.write(contenu)


def _remplacer(s, ancien, nouveau, obligatoire=True):
    if ancien not in s:
        if obligatoire:
            raise ValueError(f"Introuvable : {ancien[:80]}")
        return s
    return s.replace(ancien, nouveau)


def retouche_entretien():
    s = _lire("entretien/")
    s = _remplacer(s, "<h1>Un problème réel, pas une démonstration commerciale</h1>", "<h1>Prenons 30 minutes.</h1>", obligatoire=False)
    s = re.sub(r'(<section class="hero">.*?<p class="lead">).*?(</p>)',
               r"\1Un échange pour comprendre où vous en êtes, ce qui vous coûte du temps, et si nous pouvons vous aider. Si ce n'est pas pour nous, nous vous le dirons.\2",
               s, count=1, flags=re.S)
    s = s.replace("Comment fonctionne votre réseau", "Comment fonctionne votre entreprise")
    s = s.replace("La taille de votre réseau", "La taille de votre entreprise")
    s = s.replace("votre réseau", "votre entreprise")
    s = s.replace("pendant l'entretien — et nous", "pendant l'entretien, et nous")
    s = s.replace("../methode/index.html\">Lire la méthode complète", "../approche/index.html\">Lire notre approche")
    s = s.replace("Lire la méthode complète", "Lire notre approche")
    if "hero-photo" not in s:
        fig = resoudre(f'<figure class="hero-img">{img("p16", eager=True, sizes="(max-width: 900px) 100vw, 45vw")}'
                       f'<figcaption>{credit("p16")}</figcaption></figure>\n', "entretien/")
        s = re.sub(r'<section class="hero"><div class="wrap">\n(.*?)</div></section>',
                   lambda m: ('<section class="hero hero-photo"><div class="wrap">\n<div class="hero-texte">\n'
                              + m.group(1) + "</div>\n" + fig + "</div></section>"),
                   s, count=1, flags=re.S)
    _ecrire("entretien/", s)


def retouche_glossaire():
    s = _lire("glossaire/")
    s = _remplacer(s, "Programme public d'accompagnement à la transformation numérique des TPE/PME.",
                   "Programme public d'accompagnement des entreprises dans leur transformation numérique.", obligatoire=False)
    s = _remplacer(s, "Troisième étape du parcours Metivance\u00a0: 4 à 6 semaines pour construire une maquette qui fonctionne sur un cas réel, et mesurer le gain sur l'indicateur fixé au départ.",
                   "Maquette qui fonctionne sur un cas réel, construite pour mesurer le gain sur l'indicateur fixé au départ, avant tout déploiement.", obligatoire=False)
    s = _remplacer(s, "Interlocuteur habituel de Metivance.", "L'une des verticales de Metivance.", obligatoire=False)
    s = s.replace('<li><a href="../ressources/index.html">Ressources</a></li>', '<li><a href="../questions/index.html">Vos questions</a></li>')
    s = s.replace('<a href="../ressources/index.html">← Toutes les ressources</a>', '<a href="../questions/index.html">← Toutes les questions</a>')
    s = s.replace("Doit être relue si le résultat quitte votre réseau.", "Doit être relue si le résultat quitte l'entreprise.")
    s = s.replace("Les 49 autres usages recensés se traitent lors de l'entretien de 30 minutes.",
                  "Les autres usages recensés se traitent lors de l'entretien de 30 minutes.")
    _ecrire("glossaire/", s)


def retouche_fonctions_phares():
    """Fil d'Ariane rattaché à la verticale, mot proscrit retiré, liens vers l'ancienne méthode mis à jour."""
    for dossier in ("fonctions", "phares"):
        base = os.path.join(RACINE, dossier)
        for sous in sorted(os.listdir(base)):
            chemin = f"{dossier}/{sous}/"
            if not os.path.isfile(os.path.join(RACINE, chemin, "index.html")):
                continue
            s = _lire(chemin)
            ancre = '<li><a href="../../index.html">Accueil</a></li>'
            if ancre in s and "Têtes de réseau</a></li>" not in s:
                s = s.replace(ancre, ancre + '\n    <li><a href="../../tetes-de-reseau/index.html">Têtes de réseau</a></li>', 1)
            s = s.replace("dirigeant de PME", "dirigeant d'entreprise")
            s = s.replace("../../methode/index.html", "../../approche/index.html")
            s = s.replace("../../ressources/index.html", "../../questions/index.html")
            _ecrire(chemin, s)
    # Index des fonctions
    s = _lire("fonctions/")
    ancre = '<li><a href="../index.html">Accueil</a></li>'
    if ancre in s and "Têtes de réseau</a></li>" not in s:
        s = s.replace(ancre, ancre + '\n    <li><a href="../tetes-de-reseau/index.html">Têtes de réseau</a></li>', 1)
    _ecrire("fonctions/", s)


def retouche_404():
    """La page 404 est servie depuis n'importe quelle adresse : ses liens partent de la racine (<base href="/">)."""
    import os as _os
    p = _os.path.join(RACINE, "404.html")
    s = open(p, encoding="utf-8").read()
    nouveau = (
        '<section class="hero"><div class="wrap">\n'
        '  <p class="baseline">Erreur 404</p>\n'
        "  <h1>Cette page n'existe pas, ou plus.</h1>\n"
        '  <p class="lead">Si vous êtes arrivé par un ancien lien, le site Metivance a changé : vous retrouverez l\'essentiel ci-dessous.</p>\n'
        "</div></section>\n"
        '<section class="section"><div class="wrap rail">\n'
        '  <div class="head"><h2>Où aller</h2></div>\n'
        "  <div>\n"
        '    <ul class="no" style="margin-top:0">\n'
        '      <li><a href="index.html">L\'accueil</a> : le métier d\'abord, nos trois offres</li>\n'
        '      <li><a href="offres/index.html">Nos offres</a> : trois niveaux, prix affichés</li>\n'
        '      <li><a href="questions/index.html">Vos questions</a> : risques, données, coûts, équipes</li>\n'
        '      <li><a href="tetes-de-reseau/index.html">Têtes de réseau</a> : fonctions et usages phares</li>\n'
        '      <li><a href="entretien/index.html">Prendre rendez-vous</a> : 30 minutes, sans engagement</li>\n'
        "    </ul>\n"
        "  </div>\n"
        "</div></section>\n"
    )
    i = s.index('<main id="contenu">') + len('<main id="contenu">')
    j = s.index("</main>")
    s = s[:i] + "\n\n" + nouveau + "\n" + s[j:]
    open(p, "w", encoding="utf-8").write(s)


def tout():
    retouche_404()
    qui_sommes_nous()
    approche()
    convictions()
    retouche_entretien()
    retouche_glossaire()
    retouche_fonctions_phares()
