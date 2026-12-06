"""Accueil, offres, trois niveaux, tarifs, moteurs et partenaires, performance externalisée."""
from gabarit import (PUBLIER_TECHNIQUE, appel_final, bouton, bouton_rdv, carte, cartes, engage, faq,
                     faq_jsonld, hero, liste, mention_prix, page, paras, section, section_large,
                     statut_mesure, statut_neutre)
from visuels import PICTOS_SERVICES, bande, photo, schema

CAS = {
    "animateurs": ("cas/rendre-l-animateur-a-son-terrain/", "Rendre l'animateur à son terrain"),
    "prospects": ("cas/appeler-d-abord-les-bons-prospects/", "Appeler d'abord les prospects qui ont une raison de répondre"),
    "siege": ("cas/reprendre-la-main-sur-l-ia/", "Reprendre la main sur l'IA dans un siège de vingt personnes"),
    "reseaux": ("cas/pilotage-et-visites-preparees/", "Un tableau de bord de pilotage et des visites préparées, pour deux réseaux"),
}

Q = {
    "risques": ("questions/risques-ia-entreprise/", "Mes équipes utilisent ChatGPT : quels risques pour mon entreprise ?"),
    "donnees": ("questions/ou-vont-mes-donnees/", "Où vont mes données quand mes équipes utilisent une IA ?"),
    "obligations": ("questions/obligations-ia-employeur/", "Quelles sont mes obligations quand mes salariés utilisent l'IA ?"),
    "charte": ("questions/charte-ia-entreprise/", "Faut-il une charte d'utilisation de l'IA, et que doit-elle contenir ?"),
    "confier": ("questions/quelles-donnees-confier-a-une-ia/", "Quelles données peut-on confier à une IA ?"),
    "outil": ("questions/choisir-un-outil-ia/", "Quel outil d'IA choisir pour mon entreprise ?"),
    "couts": ("questions/maitriser-les-couts-de-l-ia/", "Comment maîtriser les coûts de l'IA dans mon entreprise ?"),
    "modeste": ("questions/ia-securisee-cout-modeste/", "Peut-on avoir une IA sécurisée sans gros investissement ?"),
    "europe": ("questions/heberger-son-ia-en-europe/", "Héberger son IA en Europe : pourquoi, et comment ?"),
    "securiser": ("questions/securiser-les-usages-de-l-ia/", "Comment sécuriser les usages de l'IA de mes équipes ?"),
    "prestataire": ("questions/questions-a-poser-prestataire-ia/", "Quelles questions votre responsable informatique doit-il poser à un prestataire d'IA ?"),
    "former": ("questions/former-ses-equipes-a-l-ia/", "Comment former mes équipes à l'IA, selon leur niveau ?"),
    "temps": ("questions/l-ia-fait-elle-gagner-du-temps/", "L'IA fait-elle vraiment gagner du temps ? Comment le mesurer ?"),
    "soi-meme": ("questions/faire-soi-meme-ou-se-faire-accompagner/", "Faire soi-même ou se faire accompagner ?"),
}

NIVEAUX = [
    ("1", "offres/se-familiariser/", "Se familiariser avec les outils et les données",
     "Faire le point, choisir des outils communs, poser une charte, former vos équipes. Un kit clé en main pour reprendre la main.",
     "À partir de 2 800 € HT*"),
    ("2", "offres/construire-et-deployer/", "Construire et déployer",
     "Service par service, des outils simples qui font gagner du temps, construits avec vous ou pour vous, hébergés en Europe.",
     "Hébergement à partir de 95 € HT par mois*"),
    ("3", "offres/integrer-et-internaliser/", "Intégrer et internaliser",
     "Des solutions développées pour votre entreprise, intégrées à vos systèmes, sur nos serveurs ou les vôtres.",
     "Sur devis*"),
]


def bloc_niveaux():
    out = '<ol class="niveaux">'
    for num, lien, titre, texte, prix in NIVEAUX:
        out += (f'<li><a href="@/{lien}"><span class="niv-num">Niveau {num}</span><h3>{titre}</h3>'
                f'<p>{texte}</p><p class="prix">{prix}</p><span class="niv-lien">Voir le niveau {num}</span></a></li>')
    return out + "</ol>"


def lien_question(cle):
    lien, titre = Q[cle]
    return f'<a href="@/{lien}">{titre}</a>'


def liens_questions(cles):
    return '<ul class="liens-q">' + "".join(f"<li>{lien_question(c)}</li>" for c in cles) + "</ul>"


def carte_cas(cle, tag, statut):
    lien, titre = CAS[cle]
    return carte(lien, titre, tag, statut)


def bloc_it(texte_html):
    return (f'<details class="bloc-it"><summary>Pour votre responsable informatique</summary>'
            f'<div class="a">{texte_html}</div></details>')


# ------------------------------------------------------------------ accueil
def accueil():
    cailloux = [
        ("services/direction-generale/", "Direction générale", "le tableau de bord du comité de direction assemblé à la main chaque mois."),
        ("services/direction-des-operations/", "Direction des opérations", "les remontées du terrain qui arrivent tard, incomplètes, à relancer."),
        ("services/commercial/", "Commercial", "les prospects appelés dans l'ordre d'arrivée, sans savoir lesquels ont une raison de répondre."),
        ("services/rh-et-paie/", "Ressources humaines et paie", "les fichiers d'import préparés à la main, les mêmes questions posées trente fois."),
        ("services/finance-et-gestion/", "Finance et gestion", "les contrôles et rapprochements qui cassent dès qu'un fichier change de nom."),
        ("services/marketing-et-communication/", "Marketing et communication", "des contacts qui arrivent par cinq canaux et ne se retrouvent dans aucun tableau."),
    ]
    lis = "".join(f'<li><a href="@/{l}"><img class="picto" src="@/assets/pictos/picto-{PICTOS_SERVICES[l]}.svg" alt=""><b>{n}</b><span>{t}</span></a></li>' for l, n, t in cailloux)

    corps = hero(
        "Le métier d'abord.",
        "L'IA est déjà dans votre entreprise. Nous vous aidons à en reprendre la main, puis à en tirer un vrai gain, service par service, avec vos données hébergées en Europe.",
        cta=[bouton_rdv("hero"), bouton("offres/", "Voir nos trois offres", "hero-offres")],
        photo="p01",
    )
    corps += section(
        "Vos équipes n'ont pas attendu.",
        schema("s4")
        + paras("Ce n'est pas une exception. C'est la situation de la plupart des entreprises aujourd'hui : un usage massif, sans cadre, avec des données qui partent on ne sait où.")
        + f'<p class="src">{statut_mesure()} &nbsp;Source : questionnaire mené chez un client, septembre 2026, 20 répondants. Chiffres mesurés.</p>'
        + '<p style="margin-top:20px"><a class="link-quiet" href="@/cas/reprendre-la-main-sur-l-ia/">Lire le cas complet</a></p>',
        intro="Dans le siège d'une vingtaine de personnes où nous avons mené l'état des lieux cet automne :",
    )
    corps += section_large(
        "Trois niveaux, à votre rythme.",
        schema("s1") + bloc_niveaux() + mention_prix(),
        intro="On peut entrer par n'importe lequel. La plupart de nos clients commencent par le premier.",
        fond="on-craie",
    )
    corps += section(
        "Nous ne vous vendons pas du temps gagné. Nous vous rendons le temps de faire votre métier.",
        paras("Dans chaque service, il y a des cailloux dans la chaussure : ces tâches indispensables qui prennent des heures et n'animent personne. Nous les retirons.")
        + schema("s7")
        + f'<p class="src" style="color:var(--sur-encre)">{statut_mesure()} &nbsp;Cas client anonymisé, temps mesuré avant et après.</p>'
        + '<p style="margin-top:20px"><a class="link-quiet" href="@/cas/rendre-l-animateur-a-son-terrain/">Lire le cas</a></p>',
        fond="on-encre",
    )
    corps += section(
        "Où se cachent vos cailloux ?",
        schema("s5") + f'<ul class="cailloux">{lis}</ul>',
        intro="Service par service, les tâches qui prennent des heures et que l'on peut retirer.",
    )
    corps += section(
        "Vos données ne sont pas un détail.",
        paras(
            "Un compte gratuit peut servir à entraîner les modèles. Un compte d'entreprise vous protège mieux, mais vos données sont traitées chez l'éditeur. Une IA hébergée pour vous, en Europe, garde tout dans un espace fermé.",
            "Ce dernier niveau n'est pas réservé aux grands groupes : il démarre à <strong>95 € HT par mois</strong>, sans serveur à acheter.",
        )
        + schema("s2")
        + '<p style="margin-top:24px"><a class="link-quiet" href="@/questions/ou-vont-mes-donnees/">Où vont vos données</a>'
        + ' &nbsp;·&nbsp; <a class="link-quiet" href="@/securite/#responsable-informatique">Pour votre responsable informatique</a></p>',
        intro="La sécurité, en clair.",
        fond="on-craie",
    )
    corps += section(
        "Ceux qui connaissent vos métiers. Ceux qui construisent les outils.",
        paras("Écrire du code devient à la portée de tous. Ce qui reste difficile, c'est de comprendre le besoin, d'en mesurer la valeur et d'en faire un projet qui tient dans la durée. Notre équipe réunit les deux : des praticiens qui ont exercé les métiers de l'entreprise pendant des années, et des ingénieurs qui conçoivent, hébergent et maintiennent les solutions.")
        + schema("s6")
        + '<p style="margin-top:20px"><a class="link-quiet" href="@/qui-sommes-nous/">Qui sommes-nous</a></p>',
        intro="La double compétence.",
    )
    corps += section(
        "Des accompagnements dédiés.",
        engage([
            ('<a href="@/tetes-de-reseau/">Têtes de réseau</a>', "Franchise, succursales, commerce associé : nous avons pratiqué ces métiers avant de les outiller."),
            ('<a href="@/direction-performance-externalisee/">Direction de la performance externalisée</a>', "Nous restons dans la durée pour que les outils déployés livrent ce qu'on attend d'eux."),
        ]) + bande(["p06", "p08", "p11"]),
        intro="Nos verticales.",
        fond="on-craie",
    )
    corps += section_large(
        "Nos cas clients",
        cartes([
            carte_cas("animateurs", "Niveau 2 · Direction des opérations", statut_mesure("Mesuré : 20 à 30 % de temps rendu")),
            carte_cas("prospects", "Niveau 2 · Commercial", statut_mesure("Mesuré : conversion doublée")),
            carte_cas("siege", "Niveau 1 · Direction générale", statut_neutre("Constat mesuré, gains constatés")),
        ]) + '<p style="margin-top:24px"><a class="link-quiet" href="@/cas/">Voir tous les cas</a></p>',
        intro="Des cas réels, anonymisés. Un chiffre n'apparaît que s'il a été mesuré.",
    )
    corps += section(
        "Les questions qu'on nous pose le plus.",
        liens_questions(["risques", "donnees", "obligations", "couts", "modeste", "outil"])
        + '<p style="margin-top:20px"><a class="link-quiet" href="@/questions/">Toutes les questions</a></p>',
        intro="Vos questions.",
        fond="on-craie",
    )
    corps += section(
        "Pour qui ce n'est pas",
        liste([
            "Si votre problème n'est pas un sujet d'outil, mais d'organisation ou de management.",
            "Si vous cherchez de l'IA pour faire de l'IA, sans gain attendu.",
            "Si votre besoin dépasse ce que nous savons faire : nous vous orienterons vers ceux qui sauront.",
        ]),
        intro="Nous vous le dirons.",
    )
    corps += appel_final(position="accueil")
    page("", "Metivance : le métier d'abord. L'IA utile, maîtrisée et hébergée en Europe",
         "L'IA est déjà dans votre entreprise. Metivance vous aide à en reprendre la main, puis à en tirer un vrai gain, service par service, avec vos données hébergées en Europe.",
         corps)


# ------------------------------------------------------------------ comparatif des offres
def offres():
    lignes = [
        ("Pour qui", "Vos équipes utilisent déjà l'IA, avec ou sans règles", "Vos usages sont cadrés, vous voulez un gain réel",
         "Un besoin spécifique, des volumes importants, une maîtrise complète"),
        ("Ce que vous obtenez", "Un kit clé en main : état des lieux, données sensibles identifiées, charte, formation",
         "Des outils simples qui font gagner du temps, hébergés en Europe", "Des solutions développées pour vous, intégrées et maintenues"),
        ("Qui fait", "Nous, avec vos équipes", "Vous, nous, ou ensemble", "Une équipe projet de bout en bout"),
        ("Prix", "À partir de 2 800 € HT*", "Hébergement à partir de 95 € HT par mois*", "Sur devis*"),
    ]
    thead = ('<thead><tr><th scope="col"><span class="sr-only">Critère</span></th>'
             '<th scope="col"><a href="@/offres/se-familiariser/">1. Se familiariser</a></th>'
             '<th scope="col"><a href="@/offres/construire-et-deployer/">2. Construire et déployer</a></th>'
             '<th scope="col"><a href="@/offres/integrer-et-internaliser/">3. Intégrer et internaliser</a></th></tr></thead>')
    tbody = "".join(f'<tr><th scope="row">{l[0]}</th><td>{l[1]}</td><td>{l[2]}</td><td>{l[3]}</td></tr>' for l in lignes)
    tableau = f'<div class="table-wrap"><table class="sous-traitants comparatif">{thead}<tbody>{tbody}</tbody></table></div>'

    corps = hero("Trois niveaux, une même logique : le métier d'abord.",
                 "Chaque entreprise part d'un point différent. Nos trois niveaux se suivent, mais on peut entrer par n'importe lequel.",
                 fil=[("offres/", "Nos offres")], baseline="Nos offres", photo="p02")
    corps += section_large("Les trois niveaux", schema("s1") + bloc_niveaux())
    corps += section_large("Comparer les niveaux", tableau + mention_prix(), fond="on-craie")
    corps += section(
        "Comment choisir ?",
        paras("Si vous ne savez pas qui utilise quoi dans votre entreprise, commencez par le niveau 1. Si vos équipes ont des outils communs et des règles claires, passez au niveau 2. Le niveau 3 ne correspond qu'à certains besoins : nous vous dirons si c'est le vôtre.")
        + '<div class="encadre"><p>Nous travaillons avec tous les moteurs d\'IA, sans parti pris. Nous choisissons celui qui convient à l\'usage et à la sensibilité de vos données.</p>'
        + '<p><a class="link-quiet" href="@/partenaires/">Moteurs et partenaires</a></p></div>'
        + f'<p style="margin-top:28px">{bouton_rdv("offres")} &nbsp; <a class="link-quiet" href="@/tarifs/">Voir les tarifs</a></p>',
    )
    page("offres/", "Nos offres : trois niveaux pour maîtriser et rentabiliser l'IA",
         "Se familiariser avec les outils et les données, construire et déployer, intégrer et internaliser : trois niveaux d'accompagnement, prix affichés.",
         corps)


# ------------------------------------------------------------------ niveau 1
def niveau1():
    qs = [
        ("Combien de temps cela prend-il ?", "Une journée avec vos équipes, puis cinq à six jours de travail jusqu'à la restitution."),
        ("Faut-il déjà utiliser l'IA ?", "Non. Mais dans la plupart des entreprises, vos équipes l'utilisent déjà, souvent sans que vous le sachiez."),
        ("La charte est-elle prête à l'emploi ?", "Elle est livrée complète, en dix rubriques. Vous la personnalisez et la faites relire par votre conseil avant de la diffuser."),
        ("Faut-il consulter le CSE ?", "Dans les entreprises d'au moins 50 salariés, l'introduction d'une nouvelle technologie peut l'imposer. Nous vous aidons à le préparer. Voir la page <a href=\"@/questions/obligations-ia-employeur/\">« Quelles sont mes obligations ? »</a>."),
        ("Allez-vous nous imposer un outil ?", "Non. Nous comparons les outils au regard de vos usages, de vos données et de votre budget, et nous vous recommandons un socle. Vous décidez."),
        ("Et après ?", "Le <a href=\"@/offres/construire-et-deployer/\">niveau 2</a> prend le relais : construire, service par service, des outils qui font gagner du temps."),
    ]
    it = ("<p>Nous recensons les outils et les comptes existants, nous proposons un socle administrable de façon centralisée "
          "(connexion unique, attribution et retrait des licences), et nous vérifions les conditions contractuelles de chaque éditeur : "
          "localisation, non-entraînement sur vos données, contrat de sous-traitance.</p>")
    if PUBLIER_TECHNIQUE:
        it += '<p><a href="@/securite/technique/">La page technique</a></p>'

    corps = hero(
        "Reprenez la main sur l'IA dans votre entreprise.",
        "Un kit clé en main pour savoir où vous en êtes, choisir vos outils, poser des règles claires et former vos équipes.",
        fil=[("offres/", "Nos offres"), ("offres/se-familiariser/", "Se familiariser")],
        baseline="Niveau 1 · Se familiariser avec les outils et les données",
        extra='  <p class="hero-prix">Pour toute entreprise dont les équipes utilisent déjà l\'IA, avec ou sans règles. <b>À partir de 2 800 € HT*</b></p>\n',
        cta=[bouton_rdv("niveau1-hero"), bouton("tarifs/", "Voir les tarifs", "niveau1-tarifs")],
        photo="p13",
    )
    corps += section(
        "Le caillou",
        paras(
            "Vos équipes se servent de l'IA tous les jours. Certaines sur un compte gratuit, d'autres sur un abonnement qu'elles paient elles-mêmes. Personne ne sait vraiment quelles données sont parties, ni ce que tout cela coûte. Et la plupart pensent que l'outil vérifie ses réponses sur Internet, alors que ce n'est pas le cas.",
            "Former sans cadrer accélérerait le risque. Cadrer sans former ne changerait rien. Il faut faire les deux, dans le bon ordre.",
        ) + schema("s3", "Le classement des données que nous posons avec vous, appliqué dans la charte."),
    )
    corps += section(
        "Ce que nous faisons",
        engage([
            ("État des lieux", "Un questionnaire à vos équipes : qui utilise quoi, sur quel compte, pour quelles tâches, avec quel niveau de compréhension."),
            ("Audit des outils et des risques", "Outils utilisés, comptes personnels, données exposées, coûts invisibles."),
            ("Identification des données sensibles", "Nous classons vos données selon leur sensibilité, et nous disons lesquelles peuvent aller dans quel outil."),
            ("Choix d'outils communs", "Un socle d'outils professionnels, des comptes au nom de l'entreprise, des coûts suivis."),
            ("Charte d'utilisation", "Dix rubriques, pour vos salariés et vos prestataires : ce qui est permis, ce qui ne l'est pas, qui valide."),
            ("Formation", "Une séance par groupe de niveau, sur les fondamentaux et les risques liés aux données, sur des cas réels de leur poste."),
            ("Appui à la mise en conformité", "RGPD, règlement européen sur l'IA, consultation des représentants du personnel quand elle s'impose."),
        ]),
        fond="on-craie",
    )
    corps += section(
        "Ce que vous recevez",
        '<p class="lead-encre">Un kit clé en main pour mettre le pied à l\'étrier :</p>'
        + liste([
            "les questionnaires à diffuser à vos équipes, et leur analyse ;",
            "l'état des lieux de vos usages, de vos outils et de vos risques ;",
            "la proposition d'identification de vos données sensibles ;",
            "la charte d'utilisation en dix rubriques, que vous personnalisez ;",
            "une séance de formation par groupe, avec ses supports.",
        ]),
    )
    corps += section(
        "Déroulé et mesure",
        '<dl class="data" style="grid-template-columns:1fr">'
        "<div><dt>Déroulé</dt><dd>Une journée avec vos équipes, puis cinq à six jours de travail de notre côté, jusqu'à la restitution.</dd></div>"
        "<div><dt>Ce qui est mesuré</dt><dd>La part des usages sur des comptes de l'entreprise, la connaissance des règles par les équipes, le coût réel des outils.</dd></div>"
        "<div><dt>Prix</dt><dd>À partir de 2 800 € HT*</dd></div>"
        "</dl>" + mention_prix() + bloc_it(it),
        fond="on-craie",
    )
    corps += section(
        "Ce que nous ne faisons pas",
        paras("Nous vous aidons à vous mettre en conformité. Nous ne la promettons pas, et nous ne portons pas la responsabilité réglementaire à votre place : elle reste la vôtre, avec votre conseil juridique et votre délégué à la protection des données."),
    )
    corps += section_large(
        "Le cas",
        cartes([carte_cas("siege", "Niveau 1 · Une tête de réseau de services", statut_neutre("Constat mesuré, gains constatés"))]),
        fond="on-craie",
    )
    corps += section("Vos questions sur ce niveau", faq(qs))
    corps += section(
        "Pour aller plus loin",
        liens_questions(["risques", "obligations", "charte", "confier", "outil", "former"]),
        fond="on-craie",
    )
    corps += appel_final(position="niveau1")
    page("offres/se-familiariser/", "Cadrer l'usage de l'IA en entreprise : état des lieux, charte, formation",
         "Niveau 1 : un kit clé en main pour faire le point sur les usages de l'IA, identifier vos données sensibles, poser une charte et former vos équipes. À partir de 2 800 € HT.",
         corps, jsonld=faq_jsonld(qs))


# ------------------------------------------------------------------ niveau 2
def niveau2():
    qs = [
        ("Faut-il des compétences techniques en interne ?", "Non. Si vous voulez que vos équipes deviennent autonomes, nous les formons. Sinon, nous construisons à leur place."),
        ("Que comprend le prix de 95 € par mois ?", "L'hébergement de vos outils et l'accès à distance. La consommation des moteurs d'IA et la maintenance s'ajoutent en option."),
        ("Mes données partent-elles chez un éditeur américain ?", "Cela dépend du moteur choisi. Pour les données sensibles, nous privilégions des solutions où rien ne quitte l'Europe. Nous vous disons lequel est utilisé, et pourquoi."),
        ("Que se passe-t-il si nous arrêtons ?", "Vous récupérez vos données, ainsi que le code et les outils que vous avez développés vous-mêmes."),
        ("En combien de temps un premier outil est-il en service ?", "Trois à quatre semaines pour mettre en service un premier outil."),
        ("Quel moteur d'IA utilisez-vous ?", "Tous les moteurs professionnels du marché : OpenAI, Anthropic, Google Gemini, Mistral, entre autres. Nous choisissons selon l'usage et la sensibilité des données. Nous écartons les modèles d'origine chinoise."),
    ]
    corps = hero(
        "Des outils qui font gagner du temps, pas qui en consomment.",
        "Service par service, nous repérons ce qui vous ferait vraiment gagner du temps, puis nous le construisons avec vous ou pour vous. Vos outils tournent sur des serveurs sécurisés en Europe.",
        fil=[("offres/", "Nos offres"), ("offres/construire-et-deployer/", "Construire et déployer")],
        baseline="Niveau 2 · Construire et déployer",
        extra='  <p class="hero-prix"><b>Hébergement à partir de 95 € HT par mois*</b></p>\n',
        cta=[bouton_rdv("niveau2-hero"), bouton("tarifs/", "Voir les tarifs", "niveau2-tarifs")],
        photo="p03",
    )
    corps += section(
        "Le caillou",
        paras("Vos équipes savent rédiger avec l'IA. Elles aimeraient lui confier des tâches entières : le reporting du mois, l'import de la paie, le tri des demandes. C'est là que se trouve le temps gagné. Mais entre l'envie et un outil fiable, il y a un pas que peu d'équipes franchissent seules.")
        + schema("s5"),
    )
    corps += section(
        "Ce que nous faisons",
        engage([
            ("L'analyse de la valeur, métier par métier", "Avec les équipes, nous repérons les tâches où l'outil fera gagner du temps plutôt que d'en consommer."),
            ("Faire avec vous, ou faire pour vous", "Nous formons vos équipes à devenir autonomes et à créer elles-mêmes leurs outils, ou nous les construisons à leur place, ou les deux. Vous choisissez."),
            ("Des solutions agiles et légères", "Des outils simples, branchés sur des moteurs d'IA professionnels, utilisables tout de suite."),
            ("Un hébergement sécurisé en Europe", "Une fois vos usages créés, nous les installons sur des serveurs à distance. La donnée ne sort pas, elle reste en Europe, isolée de celle des autres clients."),
            ("Sans investissement lourd", "Pas de serveur à acheter. Seul l'accompagnement initial est à prévoir, dimensionné selon vos besoins."),
        ]),
        fond="on-craie",
    )
    corps += section(
        "Ce que nous mesurons",
        paras("L'indicateur est fixé avant de construire : temps passé, délai, erreurs, taux de conversion. Il est mesuré avant et après, sur un périmètre réduit. Si le gain n'est pas là, nous nous arrêtons.")
        + schema("s8"),
    )
    prix = (
        '<dl class="data" style="grid-template-columns:1fr">'
        "<div><dt>Hébergement et accès à distance</dt><dd>À partir de 95 € HT par mois*</dd></div>"
        "<div><dt>En option</dt><dd>La consommation des moteurs d'IA, la maintenance.</dd></div>"
        "<div><dt>Mise en service</dt><dd>Sur devis, selon les outils à développer, mettre au point, installer et tester.</dd></div>"
        "<div><dt>Délai</dt><dd>Trois à quatre semaines pour mettre en service un premier outil.</dd></div>"
        "</dl>" + mention_prix()
    )
    corps += section("Prix", prix, fond="on-craie")
    corps += section_large(
        "Les cas",
        cartes([
            carte_cas("animateurs", "Niveau 2 · Direction des opérations", statut_mesure("Mesuré : 20 à 30 % de temps rendu")),
            carte_cas("prospects", "Niveau 2 · Commercial", statut_mesure("Mesuré : conversion doublée")),
            carte_cas("reseaux", "Niveau 2 · Deux réseaux en franchise", statut_neutre("Preuve de concept, gain à mesurer")),
        ]),
    )
    corps += section("Vos questions sur ce niveau", faq(qs), fond="on-craie")
    corps += section("Pour aller plus loin", liens_questions(["modeste", "temps", "soi-meme", "europe"]))
    corps += appel_final(position="niveau2")
    page("offres/construire-et-deployer/", "Outils d'IA sur mesure, hébergés en Europe, dès 95 € HT par mois",
         "Niveau 2 : service par service, des outils simples qui font gagner du temps, construits avec vous ou pour vous, hébergés en Europe. Hébergement à partir de 95 € HT par mois.",
         corps, jsonld=faq_jsonld(qs))


# ------------------------------------------------------------------ niveau 3
def niveau3():
    qs = [
        ("De quoi dépend le prix ?", "Du nombre de sources de données à connecter, des volumes, du nombre d'utilisateurs et du niveau de maintenance attendu."),
        ("Peut-on héberger la solution chez nous ?", "Oui. C'est plus coûteux qu'un hébergement sur nos serveurs, et nous vous dirons si c'est justifié."),
    ]
    corps = hero(
        "Une solution pensée pour votre entreprise, de A à Z.",
        "Un cahier des charges complet, une équipe projet, une solution intégrée à vos systèmes et maintenue dans la durée, sur nos serveurs ou les vôtres.",
        fil=[("offres/", "Nos offres"), ("offres/integrer-et-internaliser/", "Intégrer et internaliser")],
        baseline="Niveau 3 · Intégrer et internaliser",
        extra='  <p class="hero-prix"><b>Sur devis*</b>, selon les besoins et les volumes de données.</p>\n',
        cta=[bouton_rdv("niveau3-hero")],
        photo="p15",
    )
    corps += section(
        "Pour qui",
        paras("Les entreprises qui ont un besoin spécifique, un volume de données important ou une exigence de maîtrise complète. Ce niveau ne correspond qu'à certains besoins, et nous vous le dirons si ce n'est pas le vôtre."),
    )
    corps += section(
        "Ce que nous faisons",
        engage([
            ("Un cahier des charges complet", "Élaboré avec vos métiers et votre responsable informatique."),
            ("Des outils développés pour votre entreprise", "Intégrés à vos logiciels existants."),
            ("Un hébergement à votre choix", "Sur nos serveurs sécurisés en Europe, ou sur des serveurs en propre si vous le souhaitez."),
            ("Une gestion de projet de bout en bout", "Une équipe qui pilote la réalisation, la livraison et la mise en production."),
            ("La maintenance", "Prévue dès le départ : mises à jour, sécurité, évolutions."),
            ("L'internalisation", "Nous rendons vos équipes autonomes pour faire vivre la solution, ou nous en assurons le maintien."),
        ]),
        fond="on-craie",
    )
    corps += section(
        "Notre règle de fiabilité",
        '<p class="lead-encre">Dans nos solutions, les chiffres sont calculés par du code, contrôlable. L\'IA rédige et analyse à partir de ces chiffres : elle ne les produit pas.</p>'
        + mention_prix(),
    )
    corps += section_large(
        "Le cas",
        cartes([carte_cas("reseaux", "Deux réseaux en franchise", statut_neutre("Preuve de concept, gain à mesurer"))]),
        fond="on-craie",
    )
    corps += section("Vos questions sur ce niveau", faq(qs))
    corps += appel_final(position="niveau3")
    page("offres/integrer-et-internaliser/", "Solutions d'IA intégrées à votre système d'information, sur mesure",
         "Niveau 3 : un cahier des charges complet, une équipe projet, une solution intégrée à vos systèmes et maintenue dans la durée, sur nos serveurs en Europe ou les vôtres. Sur devis.",
         corps, jsonld=faq_jsonld(qs))


# ------------------------------------------------------------------ tarifs
def tarifs():
    lignes = [
        ('<a href="@/offres/se-familiariser/">Se familiariser avec les outils et les données</a>',
         "Questionnaires et analyse, état des lieux, données sensibles identifiées, charte en dix rubriques, une séance de formation par groupe avec supports",
         "À partir de 2 800 € HT*"),
        ('<a href="@/offres/construire-et-deployer/">Construire et déployer</a>', "Hébergement de vos outils et accès à distance, en Europe", "À partir de 95 € HT par mois*"),
        ("", "Consommation des moteurs d'IA, maintenance", "En option*"),
        ("", "Mise en service (développement, mise au point, installation, tests)", "Sur devis*"),
        ('<a href="@/offres/integrer-et-internaliser/">Intégrer et internaliser</a>',
         "Cahier des charges, développement, intégration, maintenance, serveur en propre si souhaité", "Sur devis*"),
    ]
    tbody = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="prix-cell">{c}</td></tr>' for a, b, c in lignes)
    tableau = ('<div class="table-wrap"><table class="sous-traitants tarifs"><thead><tr><th scope="col">Offre</th>'
               '<th scope="col">Ce qu\'elle comprend</th><th scope="col">Prix</th></tr></thead>'
               f"<tbody>{tbody}</tbody></table></div>")
    corps = hero("Nos prix, affichés.", "Nous préférons que vous sachiez à quoi vous attendre avant de nous appeler.",
                 fil=[("offres/", "Nos offres"), ("tarifs/", "Tarifs")], baseline="Tarifs")
    corps += section_large("Ce que coûte chaque offre", tableau + mention_prix()
                           + f'<p style="margin-top:32px">{bouton_rdv("tarifs", ghost=False)}</p>')
    page("tarifs/", "Tarifs : nos prix, affichés",
         "Se familiariser : à partir de 2 800 € HT. Construire et déployer : hébergement à partir de 95 € HT par mois. Intégrer et internaliser : sur devis. Tous les prix sont hors taxes.",
         corps)


# ------------------------------------------------------------------ moteurs et partenaires
def partenaires():
    corps = hero(
        "Agnostiques, par principe.",
        "Nous ne sommes liés à aucun éditeur d'IA. Le moteur n'est pas ce qui compte le plus : ce qui compte, c'est l'usage qu'on en fait.",
        fil=[("offres/", "Nos offres"), ("partenaires/", "Moteurs et partenaires")], baseline="Moteurs et partenaires",
    )
    corps += section(
        "Les moteurs avec lesquels nous travaillons",
        paras(
            "OpenAI, Anthropic, Google Gemini, Mistral, et d'autres selon les besoins. Nous écartons les modèles d'origine chinoise.",
            "Pour chaque usage, nous choisissons le moteur au regard de trois critères :",
        )
        + liste(["la qualité du résultat sur votre cas ;", "la sensibilité des données ;", "le coût."])
        + paras("Nous vous disons lequel est utilisé, par quelle voie, et dans quelle région.")
        + '<p style="margin-top:20px"><a class="link-quiet" href="@/securite/">Sécurité et données</a> &nbsp;·&nbsp; <a class="link-quiet" href="@/questions/choisir-un-outil-ia/">Quel outil d\'IA choisir ?</a></p>',
    )
    corps += appel_final(position="partenaires")
    page("partenaires/", "Moteurs d'IA et partenaires : agnostiques, par principe",
         "Metivance n'est liée à aucun éditeur d'IA. Nous choisissons le moteur selon la qualité du résultat, la sensibilité des données et le coût, et nous vous disons lequel est utilisé.",
         corps)


# ------------------------------------------------------------------ direction de la performance externalisée
def performance():
    qs = [
        ("En quoi est-ce différent du niveau 2 ?", "Le niveau 2 construit des outils. Ici, nous pilotons la performance qu'ils produisent, dans la durée."),
        ("Faut-il avoir suivi les niveaux 1 et 2 ?", "Non, mais c'est le cas le plus fréquent."),
    ]
    corps = hero(
        "Nous ne créons pas des outils pour disparaître ensuite.",
        "Pour les entreprises qui n'ont pas, ou pas encore, de direction de la performance en interne : nous restons dans la durée, pour que les outils déployés livrent bien ce qu'on attend d'eux.",
        fil=[("direction-performance-externalisee/", "Direction de la performance externalisée")],
        baseline="Verticale · Direction de la performance externalisée",
        cta=[bouton_rdv("perf-hero")],
        photo="p14",
    )
    corps += section(
        "Ce que nous faisons",
        engage([
            ("Analyser la valeur produite par vos équipes", "Et leurs façons de travailler, service par service."),
            ("Les aider à s'outiller", "Avec les outils qui existent aujourd'hui, pour gagner à la fois en autonomie et en productivité."),
            ("Vérifier que les performances attendues sont au rendez-vous", "Avec des indicateurs suivis dans le temps."),
            ("Faire évoluer et adapter les outils", "Quand le besoin change ou que le gain n'est pas là."),
            ("Former vos équipes et les faire grandir", "Au fil des usages."),
        ]),
        fond="on-craie",
    )
    corps += section(
        "Pourquoi dans la durée",
        paras("Un outil déployé puis laissé à lui-même s'use : les équipes changent, les besoins évoluent, les outils aussi. Une heure gagnée ne vaut que si elle est réinvestie. Nous suivons le temps gagné, et ce qu'il devient."),
    )
    corps += section(
        "Engagement",
        '<p class="lead-encre">Un accompagnement suivi, avec un engagement annuel. Sur devis*, selon vos attentes.</p>' + mention_prix(),
        fond="on-craie",
    )
    corps += section("Vos questions", faq(qs))
    corps += appel_final(position="perf")
    page("direction-performance-externalisee/", "Direction de la performance externalisée : rester dans la durée",
         "Pour les entreprises sans direction de la performance en interne : Metivance analyse la valeur produite, outille les équipes, suit les indicateurs et fait évoluer les outils, dans la durée.",
         corps, jsonld=faq_jsonld(qs))


def tout():
    accueil()
    offres()
    niveau1()
    niveau2()
    niveau3()
    tarifs()
    partenaires()
    performance()
