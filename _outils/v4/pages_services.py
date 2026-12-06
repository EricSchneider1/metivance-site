"""Pages service (gabarit : le caillou, les tâches avant/après, ce que l'humain garde, cas, questions,
niveau conseillé), index des services, verticale têtes de réseau et ses articles."""
import os
import re

from gabarit import (RACINE, appel_final, ba, bouton_rdv, carte, cartes, engage, hero, liste, mention_prix,
                     page, paras, section, section_large, statut_a_mesurer, statut_mesure, statut_neutre)
from pages_offres import CAS, carte_cas, liens_questions
from visuels import PICTOS_SERVICES, bande, schema

PHOTOS_SERVICES = {
    "services/direction-generale/": "p02",
    "services/direction-des-operations/": "p09",
    "services/commercial/": "p12",
    "services/rh-et-paie/": "p04",
    "services/finance-et-gestion/": "p15",
    "services/marketing-et-communication/": "p07",
}

CARTES_CAS = {
    "animateurs": lambda: carte_cas("animateurs", "Niveau 2 · Direction des opérations", statut_mesure("Mesuré : 20 à 30 % de temps rendu")),
    "prospects": lambda: carte_cas("prospects", "Niveau 2 · Commercial", statut_mesure("Mesuré : conversion doublée")),
    "siege": lambda: carte_cas("siege", "Niveau 1 · Direction générale", statut_neutre("Constat mesuré, gains constatés")),
    "reseaux": lambda: carte_cas("reseaux", "Niveau 2 · Deux réseaux en franchise", statut_neutre("Preuve de concept, gain à mesurer")),
}

NIVEAU_2 = ('<p class="lead-encre">Niveau conseillé : <a href="@/offres/construire-et-deployer/">2, construire et déployer</a>.</p>'
            '<p>Si vos équipes n\'ont pas encore d\'outils communs ni de règles claires, commencez par le '
            '<a href="@/offres/se-familiariser/">niveau 1</a>.</p>')

SERVICES = [
    {
        "chemin": "services/direction-generale/",
        "nom": "Direction générale",
        "titre": "Le tableau de bord du comité de direction, assemblé à la main chaque mois.",
        "caillou": "Chaque mois, les mêmes extractions, vérifiées une à une avant le comité de direction. Le temps passé à assembler les chiffres ne sert pas à les comprendre, ni à décider.",
        "taches": [
            ("Le tableau de bord mensuel", "Assemblé à la main, extraction par extraction, vérifié une à une avant le comité.", "Produit automatiquement à partir de vos données, les chiffres calculés par du code, prêt avant le comité."),
            ("La synthèse de la semaine", "Chacun cherche ce qui a bougé dans ses propres outils.", "Chaque lundi, ce qui a bougé, en une page."),
            ("Le suivi des décisions du comité", "Les décisions se perdent d'un comité à l'autre.", "Chaque décision a un responsable et une échéance, et son suivi est prêt pour le comité suivant."),
            ("La veille sur le marché", "Une veille que personne n'a le temps de lire.", "Une sélection courte, préparée pour être lue par la direction."),
        ],
        "humain": ["Les décisions du comité de direction.", "La lecture et l'interprétation des chiffres.", "Ce qui est communiqué, en interne comme à l'extérieur."],
        "cas": ["siege", "reseaux"],
        "questions": ["risques", "couts", "temps"],
        "niveau": NIVEAU_2,
        "desc": "Direction générale : le tableau de bord du comité de direction, la synthèse de la semaine, le suivi des décisions et la veille, sans assemblage à la main.",
    },
    {
        "chemin": "services/direction-des-operations/",
        "nom": "Direction des opérations",
        "titre": "Les remontées du terrain qui arrivent tard, incomplètes, à relancer.",
        "caillou": "Les chiffres du terrain arrivent quand ils arrivent, et il faut relancer pour les avoir complets. Les visites se préparent la veille au soir, les comptes rendus se tapent après coup, et les plans d'action restent déclaratifs.",
        "taches": [
            ("Les remontées de chiffres", "Des chiffres qui arrivent tard, incomplets, à relancer un par un.", "Des remontées complètes et à l'heure : ce qui manque est signalé, les doublons écartés."),
            ("La préparation des visites et les comptes rendus", "La visite préparée la veille au soir, le compte rendu tapé après coup, de mémoire.", "Une fiche de visite prête avant le rendez-vous, un compte rendu dicté, structuré et relu avant d'être partagé."),
            ("Repérer un site qui décroche", "On s'en aperçoit quand ça se voit dans les comptes.", "Les écarts sont signalés tôt, à partir des indicateurs suivis."),
            ("Les audits", "Des audits notés, rangés, rarement suivis.", "Chaque écart d'audit suivi jusqu'à sa correction."),
            ("Les plans d'action", "Une liste d'intentions, des relances oubliées.", "Des actions datées, attribuées et relancées à l'échéance."),
        ],
        "mesure": "Sur la préparation des visites et les comptes rendus, une enseigne en réseau a rendu à ses animateurs 20 à 30 % de leur temps.",
        "humain": ["La visite, le conseil et la relation avec le terrain.", "Le diagnostic et la décision sur chaque site.", "La relecture de chaque compte rendu, et l'envoi de chaque relance."],
        "cas": ["animateurs", "reseaux"],
        "questions": ["temps", "securiser", "soi-meme"],
        "niveau": NIVEAU_2,
        "apres": '<p>Le terrain des réseaux (visites, points de vente, franchisés) est aussi traité dans notre verticale <a href="@/tetes-de-reseau/">Têtes de réseau</a>.</p>',
        "desc": "Direction des opérations : remontées du terrain complètes et à l'heure, visites préparées, sites qui décrochent repérés tôt, audits et plans d'action suivis.",
    },
    {
        "chemin": "services/commercial/",
        "nom": "Commercial",
        "titre": "Des prospects appelés dans l'ordre d'arrivée.",
        "caillou": "Le fichier de prospects s'appelle de haut en bas, avec le même discours pour tous, sans savoir lesquels ont une raison de répondre. Les bons prospects attendent leur tour au milieu des autres.",
        "taches": [
            ("Prioriser les prospects", "Un fichier à plat, appelé dans l'ordre d'arrivée.", "Des prospects classés selon leurs signaux d'intérêt, et une fiche de contexte avant chaque appel."),
            ("Les propositions commerciales", "Chaque proposition repart d'une page blanche.", "Une proposition qui part de ce que vous avez déjà gagné, relue par le commercial."),
            ("Les clients qui ne reviennent plus", "Ils partent sans qu'on le remarque.", "Les clients inactifs repérés, une relance préparée, envoyée par vous."),
            ("Les demandes clients", "Elles attendent dans une boîte commune.", "Chaque demande transmise au bon interlocuteur, et suivie jusqu'à la réponse."),
        ],
        "mesure": "Sur la priorisation des prospects, la conversion a doublé sur les prospects qualifiés par leurs signaux, comparés aux autres.",
        "humain": ["Le choix de qui appeler, et ce qui se dit.", "La relecture de chaque proposition.", "L'envoi de chaque message : l'outil ne contacte personne."],
        "cas": ["prospects"],
        "questions": ["temps", "outil", "soi-meme"],
        "niveau": NIVEAU_2,
        "desc": "Commercial : prospects priorisés selon leurs signaux d'intérêt, propositions qui partent de ce qui a déjà été gagné, clients inactifs relancés, demandes bien orientées.",
    },
    {
        "chemin": "services/rh-et-paie/",
        "nom": "Ressources humaines et paie",
        "titre": "Les fichiers d'import de paie préparés à la main.",
        "caillou": "Chaque mois, les variables de paie se rassemblent et se saisissent à la main. Les mêmes questions arrivent trente fois, les e-mails se trient un à un, et chaque nouvel arrivant s'intègre comme on peut.",
        "taches": [
            ("Les fichiers d'import des variables de paie", "Préparés à la main chaque mois, à partir de plusieurs sources.", "Préparés et contrôlés automatiquement, validés par la personne en charge de la paie avant l'import."),
            ("Les questions récurrentes", "Les mêmes questions posées trente fois.", "Des réponses tirées de votre base de connaissances."),
            ("Le tri des e-mails et le planning", "Des e-mails triés un à un, reportés à la main dans le planning.", "Les e-mails triés, et les éléments utiles proposés pour le planning, validés par l'équipe."),
            ("L'intégration des nouveaux arrivants", "Chaque arrivée se prépare de mémoire.", "Un parcours d'intégration prêt pour chaque arrivée."),
        ],
        "garde_fou": (
            '<div class="garde-fou"><p class="rc-titre">Garde-fou</p>'
            "<p>Les données de paie et les données RH sont classées interdites dans tout outil non validé. Elles ne se traitent que dans un environnement validé, comme une IA hébergée pour vous, en Europe.</p>"
            '<p>Les usages RH de recrutement et d\'évaluation sont soumis à des règles renforcées. Voir <a href="@/questions/obligations-ia-employeur/">« Quelles sont mes obligations ? »</a>.</p></div>'
        ),
        "humain": ["Toute décision sur une personne.", "La validation de la paie avant import.", "Les réponses qui engagent l'entreprise."],
        "cas": ["siege"],
        "questions": ["obligations", "confier", "charte"],
        "niveau": ('<p class="lead-encre">Niveau conseillé : commencez par le <a href="@/offres/se-familiariser/">niveau 1</a>.</p>'
                   '<p>Vos données sont parmi les plus sensibles de l\'entreprise : classez-les avant tout. Le <a href="@/offres/construire-et-deployer/">niveau 2</a>, avec une IA hébergée en Europe, prend ensuite le relais.</p>'),
        "desc": "Ressources humaines et paie : fichiers d'import de paie, questions récurrentes, tri des e-mails, intégration des nouveaux arrivants. Avec les garde-fous qu'imposent vos données.",
    },
    {
        "chemin": "services/finance-et-gestion/",
        "nom": "Finance et gestion",
        "titre": "Le contrôle qui casse dès qu'un nom de fichier change.",
        "caillou": "Les rapprochements de factures se font à la main, ou reposent sur des contrôles fragiles qui cassent dès qu'un fichier change de nom. Les documents financiers reçus en PDF attendent d'être lus.",
        "taches": [
            ("Le contrôle et le rapprochement des factures", "À la main, ou par des contrôles qui cassent dès qu'un fichier change de nom.", "Des rapprochements calculés par du code, les écarts signalés pour vérification."),
            ("Les documents financiers reçus en PDF", "Reçus, rangés, rarement lus en entier.", "Les chiffres clés extraits et rassemblés, à vérifier."),
            ("Comprendre pourquoi un site gagne plus qu'un autre", "Des écarts de marge constatés, rarement expliqués.", "Une comparaison des sites qui fait ressortir les écarts."),
            ("Les prévisions", "Refaites à la main à chaque changement.", "Recalculées à partir des données à jour."),
        ],
        "garde_fou": ('<div class="garde-fou"><p class="rc-titre">Notre règle de fiabilité</p>'
                      "<p>Les chiffres sont calculés par du code, contrôlable. L'IA rédige et analyse à partir de ces chiffres : elle ne les invente pas.</p></div>"),
        "humain": ["La validation des écritures et des contrôles.", "L'interprétation des écarts.", "Les décisions financières."],
        "cas": [],
        "questions": ["temps", "couts", "europe"],
        "niveau": NIVEAU_2,
        "desc": "Finance et gestion : rapprochement des factures, lecture des documents financiers reçus en PDF, comparaison des sites, prévisions. Les chiffres calculés par du code.",
    },
    {
        "chemin": "services/marketing-et-communication/",
        "nom": "Marketing et communication",
        "titre": "Des contacts qui arrivent par cinq canaux et ne se retrouvent dans aucun tableau.",
        "caillou": "Formulaire du site, e-mail, téléphone, réseaux sociaux : les contacts arrivent de partout et ne se retrouvent nulle part. Les avis clients s'accumulent, les supports attendent leur validation, et personne ne sait ce qu'une campagne a rapporté.",
        "taches": [
            ("Les contacts entrants", "Dispersés entre cinq canaux.", "Un seul tableau, à jour, de tous les contacts entrants."),
            ("Les avis clients", "Lus au hasard, rarement traités.", "Rassemblés et classés, une réponse préparée et relue."),
            ("Les supports conformes à la charte", "Des validations qui prennent des semaines.", "Une première vérification de conformité à la charte, avant la validation humaine."),
            ("La mesure des campagnes", "Ce qu'une campagne a rapporté reste inconnu.", "Les résultats de chaque campagne mesurés et comparés."),
        ],
        "humain": ["Ce qui est publié au nom de l'entreprise.", "Les réponses aux clients.", "La validation finale de chaque support."],
        "cas": [],
        "questions": ["confier", "outil", "temps"],
        "niveau": NIVEAU_2,
        "desc": "Marketing et communication : un tableau unique des contacts entrants, des avis clients traités, des supports validés vite, des campagnes mesurées.",
    },
]


def service(s):
    lignes = [(t, a, b) for t, a, b in s["taches"]]
    corps = hero(s["titre"], fil=[("services/", "Par service"), (s["chemin"], s["nom"])], baseline=f"Par service · {s['nom']}",
                 cta=[bouton_rdv("service-hero")], photo=PHOTOS_SERVICES[s["chemin"]])
    corps += section("Le caillou", paras(s["caillou"]) + s.get("garde_fou", ""))
    mesure = ""
    if s.get("mesure"):
        mesure = f'<p class="src" style="margin-top:20px">{statut_mesure()} &nbsp;{s["mesure"]}</p>'
    corps += section_large(
        "Ce que l'on peut retirer",
        ba(lignes) + f'<p class="src" style="margin-top:16px">{statut_a_mesurer()} &nbsp;Les gains se mesurent chez vous : l\'indicateur est fixé avant de construire.</p>' + mesure,
        intro="Tâche par tâche, ce qui change.",
        fond="on-craie",
    )
    corps += section("Ce que l'humain garde", liste(s["humain"]) + schema("s8"))
    if s["cas"]:
        corps += section_large("Les cas liés", cartes([CARTES_CAS[c]() for c in s["cas"]]), fond="on-craie")
    corps += section("Vos questions", liens_questions(s["questions"]) + s.get("apres", ""))
    corps += section("Par où commencer", s["niveau"] + mention_prix(), fond="on-craie")
    corps += appel_final(position="service")
    page(s["chemin"], f"IA et {s['nom'].lower()} : {s['titre'].rstrip('.')}", s["desc"], corps)


def services_index():
    lis = "".join(f'<li><a href="@/{s["chemin"]}"><img class="picto" src="@/assets/pictos/picto-{PICTOS_SERVICES[s["chemin"]]}.svg" alt=""><b>{s["nom"]}</b><span>{s["titre"]}</span></a></li>' for s in SERVICES)
    corps = hero("Où se cachent vos cailloux ?",
                 "Dans chaque service, il y a des tâches indispensables qui prennent des heures et n'animent personne. Nous les retirons.",
                 fil=[("services/", "Par service")], baseline="Par service", photo="p04")
    corps += section("Six services", schema("s5") + f'<ul class="cailloux">{lis}</ul>')
    corps += appel_final(position="services")
    page("services/", "L'IA par service : direction, opérations, commercial, RH, finance, marketing",
         "Direction générale, opérations, commercial, ressources humaines et paie, finance, marketing : les tâches que l'on peut retirer, service par service.",
         corps)


# ------------------------------------------------------------------ verticale têtes de réseau
FONCTIONS = [
    ("fonctions/developpement/", "Développement"), ("fonctions/animation/", "Animation"),
    ("fonctions/savoir-faire/", "Savoir-faire et formation"), ("fonctions/commerce/", "Commerce"),
    ("fonctions/pilotage/", "Pilotage"), ("fonctions/performance-financiere/", "Performance financière"),
    ("fonctions/juridique/", "Juridique et conformité"), ("fonctions/organisation/", "Organisation de la tête de réseau"),
]
PHARES = [
    ("phares/assistant-franchises/", "Assistant des franchisés", "Équipes centrées sur la valeur ajoutée"),
    ("phares/suivre-le-parcours-candidat/", "Suivre le parcours candidat", "Plus de candidats signés"),
    ("phares/preparer-les-ouvertures/", "Préparer les ouvertures", "Ouvertures à la date prévue"),
    ("phares/comparer-les-points-de-vente/", "Comparer les points de vente", "Plus de CA et de rentabilité"),
    ("phares/audits-qualite/", "Audits qualité", "Excellence opérationnelle"),
    ("phares/tableau-de-bord-reseau/", "Tableau de bord réseau", "Ne plus oublier les processus essentiels"),
]
ARTICLES = [
    ("equipes-reseau-ia", "Comment embarquer les équipes du siège et les franchisés dans un projet IA",
     "L'outil ne vaut que s'il est utilisable et utilisé. Comment construire avec les équipes, former sans jargon, et mesurer l'appropriation."),
    ("responsable-donnees-franchise", "Franchiseur et franchisés : qui est responsable des données quand l'IA circule dans le réseau ?",
     "Un rappel RGPD utile avant de brancher un outil d'IA qui touche aux franchisés ou à leurs clients."),
]


def tetes_de_reseau():
    fonctions = "".join(f'<li><a href="@/{l}" class="phare-card"><h3>{n}</h3></a></li>' for l, n in FONCTIONS)
    phares_big = (
        '<div class="phares-highlight">'
        '<a href="@/phares/preparer-les-visites/" class="phare-big" data-cta="phare-ani01"><span class="phare-tag">Équipes centrées sur la valeur ajoutée</span>'
        '<h3>Préparer les visites</h3><div class="phare-big-proof"><span class="status">Mesuré</span><b>20 à 30 %</b><span>de temps rendu aux animateurs</span></div>'
        "<p>Préparation, comptes rendus et plans d'action outillés. L'animateur garde la relation ; l'outil tient l'administratif.</p></a>"
        '<a href="@/phares/qualifier-les-prospects/" class="phare-big" data-cta="phare-com01"><span class="phare-tag">Activité B2B pour enseigne B2C</span>'
        '<h3>Qualifier les prospects</h3><div class="phare-big-proof"><span class="status">Mesuré</span><b>×2</b><span>de conversion sur prospects qualifiés</span></div>'
        "<p>Repérer les entreprises qui ont une raison de répondre, avant d'appeler. Pour l'activité B2B d'une enseigne B2C.</p></a>"
        "</div>"
    )
    phares_petits = cartes([carte(l, n, tag, statut_a_mesurer()) for l, n, tag in PHARES])
    articles = cartes([carte(f"tetes-de-reseau/{slug}/", titre, "Article", texte=desc) for slug, titre, desc in ARTICLES])

    corps = hero(
        "Nous avons pratiqué ces métiers avant de les outiller.",
        "Franchise, succursales, commerce associé. Développement, animation, pilotage, performance financière : pendant plus de trente ans.",
        fil=[("tetes-de-reseau/", "Têtes de réseau")], baseline="Verticale · Têtes de réseau",
        cta=[bouton_rdv("tdr-hero"), '<a class="btn btn-ghost" href="@/demi-journee-codir/" data-cta="tdr-codir">La demi-journée CODIR</a>'],
        photo="p08",
    )
    corps += section(
        "Pourquoi partir du métier, pas de l'outil",
        paras(
            "Dans un réseau, la performance se joue sur des tâches concrètes : préparer une visite, suivre un candidat, répondre à un franchisé, consolider des bilans. L'IA n'est utile que lorsqu'elle enlève du temps à ces tâches sans en retirer la décision.",
            "Partir de l'outil, c'est acheter une solution générique et chercher ensuite où la caser. Partir du métier, c'est lister ce qui pèse chez vous et ne garder que les tâches qu'une machine peut faire mieux ou plus vite, sans jamais remplacer le jugement.",
        ),
    )
    corps += f'<section class="section section-bande"><div class="wrap">{bande(["p06", "p10", "p12"])}</div></section>\n'
    corps += section_large("Les 8 fonctions d'une tête de réseau", f'<ul class="phares-grid">{fonctions}</ul>',
                           intro="Chaque fonction a sa page, avec ses usages.", fond="on-craie")
    corps += section_large(
        "Les 8 usages phares",
        phares_big + phares_small_wrap(phares_petits),
        intro="Deux usages ont déjà produit un résultat mesuré. Les six autres affichent l'indicateur à suivre, sans chiffre inventé.",
        ident="phares",
    )
    corps += section_large(
        "Les cas en réseau",
        cartes([CARTES_CAS["animateurs"](), CARTES_CAS["reseaux"](), CARTES_CAS["siege"]()]),
        fond="on-craie",
    )
    corps += section(
        "Franchiseur et franchisés : deux responsables de traitement distincts",
        engage([
            ("Deux périmètres étanches", "Les données du franchiseur et celles des franchisés ne se mélangent pas. Chacun garde la responsabilité de son traitement."),
            ("Des accès nommés", "Chaque personne qui accède aux données est désignée. Qui voit quoi, où, avec quels droits."),
            ("Un délégué à la protection des données associé", "Nous travaillons avec votre DPO. La conformité reste de votre responsabilité et de la sienne."),
        ], colonnes=1),
        intro="Nous cloisonnons dès le cadrage, et nous écrivons qui accède à quoi avant de construire.",
        fond="on-encre",
    )
    corps += section(
        "La demi-journée CODIR",
        paras("Une demi-journée de travail pour le comité de direction d'un réseau : vous apportez un vrai problème, nous le traitons ensemble avec l'IA dans un environnement sécurisé. Le soir, le résultat est prêt à servir.")
        + '<p><a class="link-quiet" href="@/demi-journee-codir/">Découvrir la demi-journée CODIR</a></p>',
    )
    corps += section_large("À lire", articles, fond="on-craie")
    corps += appel_final("Parlons de votre réseau.",
                         "Trente minutes pour comprendre où en est votre réseau et ce qui ferait vraiment gagner du temps à vos équipes. Sans engagement.",
                         position="tdr")
    page("tetes-de-reseau/", "IA métier pour les têtes de réseau : franchise, succursales, commerce associé",
         "Développement, animation, pilotage, performance financière : Metivance a pratiqué les métiers des têtes de réseau avant de les outiller. 8 fonctions, 8 usages phares, des cas mesurés.",
         corps, sujet="Entretien métier : tête de réseau")


def phares_small_wrap(html_cartes):
    return f'<div style="margin-top:16px">{html_cartes}</div>'


def articles_reseau():
    """Reprend les deux articles réseau de /ressources/ sous la verticale (même profondeur de dossier)."""
    for slug, titre, desc in ARTICLES:
        source = os.path.join(RACINE, "ressources", slug, "index.html")
        with open(source, encoding="utf-8") as f:
            s = f.read()
        if 'http-equiv="refresh"' in s:  # relance : l'ancienne adresse est déjà une redirection
            with open(os.path.join(RACINE, "tetes-de-reseau", slug, "index.html"), encoding="utf-8") as f:
                s = f.read()
        main = s[s.index('<main id="contenu">') + len('<main id="contenu">'): s.index("</main>")].strip("\n")
        main = main.replace('<a href="../index.html">Ressources</a>', '<a href="../index.html">Têtes de réseau</a>')
        main = main.replace("← Toutes les ressources", "← Têtes de réseau")
        main = main.replace("../../methode/index.html", "../../approche/index.html")
        main = re.sub(r"\s—\s", " : ", main)
        page(f"tetes-de-reseau/{slug}/", titre, desc, main, sujet="Entretien métier : tête de réseau")


def tout():
    services_index()
    for s in SERVICES:
        service(s)
    tetes_de_reseau()
    articles_reseau()
