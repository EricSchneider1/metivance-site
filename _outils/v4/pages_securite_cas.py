"""Sécurité (page dirigeant et page technique en attente), cas clients."""
from gabarit import (PUBLIER_TECHNIQUE, appel_final, bouton_rdv, engage, faq, hero, liste,
                     mention_prix, page, paras, section, section_large, statut_mesure, statut_neutre,
                     statut_a_mesurer)
from pages_offres import CAS, liens_questions
from visuels import photo as _photo, schema as _schema

# Tableau des sous-traitants : repris tel quel de la page V3 (mise à jour du 21 octobre 2026).
# À élargir et revérifier quand les réponses techniques seront arrivées.
SOUS_TRAITANTS = """
  <div class="table-wrap">
    <table class="sous-traitants">
      <thead><tr><th scope="col">Fournisseur</th><th scope="col">Siège</th><th scope="col">Hébergement</th><th scope="col">Entraînement sur vos données</th><th scope="col">Classement</th></tr></thead>
      <tbody><tr class="niv-ok"><th scope="row">Scaleway</th><td>France</td><td>Paris</td><td>Non ; aucune conservation par défaut</td><td><span class="niv-tag niv-ok">Premier choix</span></td></tr><tr class="niv-ok"><th scope="row">OVHcloud</th><td>France</td><td>Gravelines (FR)</td><td>Non ; données non stockées</td><td><span class="niv-tag niv-ok">Premier choix</span></td></tr><tr class="niv-ok"><th scope="row">Mistral AI</th><td>France</td><td>Suède (UE)</td><td>Possible si opt-out non activé</td><td><span class="niv-tag niv-ok">Premier choix *</span></td></tr><tr class="niv-warn"><th scope="row">OpenAI</th><td>États-Unis</td><td>Europe si projet créé en région UE</td><td>Non par défaut sur API</td><td><span class="niv-tag niv-warn">Sous conditions **</span></td></tr><tr class="niv-warn"><th scope="row">Google Vertex AI</th><td>États-Unis</td><td>UE si région UE choisie</td><td>Non sans permission</td><td><span class="niv-tag niv-warn">Sous conditions **</span></td></tr><tr class="niv-warn"><th scope="row">Anthropic</th><td>États-Unis</td><td>États-Unis direct ; UE via Bedrock</td><td>Non par défaut sur offres pro</td><td><span class="niv-tag niv-warn">Sous conditions **</span></td></tr><tr class="niv-warn"><th scope="row">Perplexity</th><td>États-Unis</td><td>Non confirmé</td><td>Non (contrat Enterprise)</td><td><span class="niv-tag niv-warn">À vérifier ***</span></td></tr><tr class="niv-ko"><th scope="row">DeepSeek (service officiel)</th><td>Chine</td><td>Chine</td><td>Oui, avec opt-out</td><td><span class="niv-tag niv-ko">Exclu</span></td></tr></tbody>
    </table>
  </div>
  <dl class="niv-notes">
    <div><dt>*</dt><dd>Premier choix sous réserve d'activer l'opt-out contre l'entraînement et de signer un contrat de sous-traitance.</dd></div><div><dt>**</dt><dd>Sous conditions : contrat de sous-traitance signé, région européenne quand elle existe, mention écrite que la société reste soumise au droit américain (CLOUD Act).</dd></div><div><dt>***</dt><dd>À vérifier au cas par cas avant chaque usage : documentation du fournisseur et périmètre réellement couvert par ses certifications.</dd></div>
  </dl>
  <p class="src" style="margin-top:16px">Sources : documentation officielle de chaque fournisseur, vérifiée au 20 oct. 2026. Les certifications affichées par chaque fournisseur (ISO 27001, SOC 2, SecNumCloud…) ne sont retenues que lorsqu'elles couvrent le service effectivement utilisé.</p>
"""


def trois_chemins():
    return (
        '<ol class="chemins">'
        '<li><span class="niv-tag niv-ko">Le moins protégé</span><h3>Compte gratuit ou personnel</h3>'
        "<p>Aucun contrat avec votre entreprise. Les conversations peuvent servir à entraîner les modèles. Vous ne voyez rien et ne récupérez rien. Le compte part avec le salarié.</p></li>"
        '<li><span class="niv-tag niv-warn">Mieux protégé</span><h3>Compte entreprise</h3>'
        "<p>Pas d'entraînement sur vos données. Les comptes sont attribués et retirés par vous. Les données sont traitées par l'éditeur, parfois hors d'Europe.</p></li>"
        '<li><span class="niv-tag niv-ok">Le plus protégé</span><h3>IA hébergée pour vous, en Europe</h3>'
        "<p>Un espace fermé, dédié à votre entreprise. Rien n'en sort. C'est la seule voie envisageable pour vos données les plus sensibles.</p></li>"
        "</ol>"
    )


def classement():
    return (
        '<ul class="classement">'
        '<li><span class="niv-tag niv-ok"><span aria-hidden="true">✓ </span>Autorisé</span>'
        "<p><b>Dans les outils validés :</b> contenus publics, rédaction sans nom ni chiffre sensible, idées, formules sur des données fictives.</p></li>"
        '<li><span class="niv-tag niv-warn"><span aria-hidden="true">~ </span>Après anonymisation</span>'
        "<p><b>Sur un compte de l'entreprise :</b> procédures internes, chiffres agrégés, comptes rendus sans noms.</p></li>"
        '<li><span class="niv-tag niv-ko"><span aria-hidden="true">✕ </span>Interdit</span>'
        "<p><b>Dans tout outil non validé :</b> données de santé, paie, évaluations, CV, contrats nominatifs, mots de passe.</p></li>"
        "</ul>"
        '<p class="rule"><b>Règle du doute :</b> dans le doute, la donnée est classée dans la catégorie la plus protégée.</p>'
    )


def securite():
    corps = hero(
        "Vos données, écrites noir sur blanc.",
        "Tout le monde écrit « sécurisé ». Nous préférons vous dire où vont vos données, qui y accède, et ce que nous refusons de faire.",
        fil=[("securite/", "Sécurité et données")], baseline="Sécurité et données",
        photo="p05",
    )
    corps += section_large(
        "Où vont vos données quand vos équipes utilisent une IA",
        _schema("s2") + trois_chemins() + '<p style="margin-top:20px"><a class="link-quiet" href="@/questions/ou-vont-mes-donnees/">Lire la réponse détaillée</a></p>',
        intro="Trois chemins, trois niveaux de protection.",
    )
    corps += section(
        "Classez la donnée avant de la saisir",
        _schema("s3") + '<div class="sr-only">' + classement() + '</div>' + '<p style="margin-top:20px"><a class="link-quiet" href="@/questions/quelles-donnees-confier-a-une-ia/">Quelles données peut-on confier à une IA ?</a></p>',
        intro="Trois niveaux, de l'autorisé à l'interdit.",
        fond="on-craie",
    )
    corps += section(
        "Nos engagements",
        engage([
            ("Des outils professionnels", "Jamais d'outil gratuit grand public sur les données de votre entreprise. Les versions professionnelles garantissent par contrat que vos données ne servent pas à entraîner les modèles et restent sous votre contrôle."),
            ("Vos données en France ou en Europe", "Le lieu de traitement et d'hébergement est écrit dans la proposition."),
            ("Des sous-traitants nommés", "La liste des outils et des sous-traitants utilisés vous est remise par écrit, avant de signer. La liste ci-dessous est tenue à jour."),
            ("Une validation humaine", "Aucun message, aucune décision sur une personne ne part sans une personne qui l'a relu."),
        ]),
        intro="Repris dans chaque proposition, usage par usage.",
        fond="on-encre",
    )
    corps += section(
        "Tous les moteurs, sans parti pris",
        paras("Nous travaillons avec tous les moteurs d'IA professionnels : OpenAI, Anthropic, Google Gemini, Mistral et d'autres. Nous choisissons celui qui convient à l'usage et à la sensibilité de vos données, et nous vous disons pourquoi. Nous écartons les modèles d'origine chinoise.")
        + '<p style="margin-top:16px"><a class="link-quiet" href="@/partenaires/">Moteurs et partenaires</a></p>',
    )
    corps += section(
        "Le coût",
        paras("Une IA hébergée et isolée n'est pas réservée aux grands groupes. Elle démarre à <strong>95 € HT par mois*</strong>, sans serveur à acheter. Un serveur installé dans vos locaux se chiffre, lui, en dizaines de milliers d'euros.")
        + mention_prix(),
        fond="on-craie",
    )
    corps += section(
        "Ce qui est écrit d'avance",
        engage([
            ("Notre règle de fiabilité", "Les chiffres sont calculés par du code, contrôlable. L'IA rédige et analyse à partir de ces chiffres : elle ne les invente pas."),
            ("Si vous arrêtez", "Vous récupérez vos données, ainsi que le code et les outils que vous avez développés vous-mêmes."),
            ("Ce que nous ne promettons pas", "La conformité réglementaire. Nous vous aidons à l'atteindre ; la responsabilité reste la vôtre."),
        ], colonnes=1),
    )
    corps += (
        '<section class="section on-craie"><div class="wrap">\n'
        '  <div class="rail" style="margin-bottom:28px"><div class="head"><h2>Les sous-traitants, nommés</h2>\n'
        "    <p>Classement par niveau de garantie. Mise à jour&nbsp;: 21 octobre 2026.</p></div>\n"
        '  <p style="font-size:17px">Nous privilégions les fournisseurs européens. Un fournisseur américain n\'est utilisé qu\'avec un contrat de sous-traitance signé et une région européenne, et nous mentionnons qu\'il reste soumis au droit américain. Les modèles d\'origine chinoise sont écartés. DeepSeek, en particulier, traite les données en Chine sur son service officiel, avec entraînement par défaut.</p></div>\n'
        + SOUS_TRAITANTS + "</div></section>\n"
    )
    it_lien = '<a class="link-quiet" href="@/securite/technique/">La page technique</a> &nbsp;·&nbsp; ' if PUBLIER_TECHNIQUE else ""
    corps += section(
        "Pour votre responsable informatique",
        paras("Vous n'avez pas à nous croire sur parole. Nous parlons à votre direction avec des mots simples, et à votre responsable informatique avec des mots techniques. Nous lui donnons accès à l'architecture et aux informations dont il a besoin pour juger par lui-même :")
        + liste([
            "où sont hébergées vos données, chez quel fournisseur, dans quel pays ;",
            "quels moteurs d'IA sont utilisés, dans quelles conditions, et pourquoi des versions professionnelles plutôt que grand public ;",
            "comment vos données sont séparées de celles des autres clients, sauvegardées, et qui peut y accéder ;",
            "ce qui se passe si vous arrêtez : récupération des données, réversibilité.",
        ])
        + paras("Notre objectif : qu'il puisse dire en connaissance de cause que la solution est sûre et adaptée à votre structure.")
        + f'<p style="margin-top:24px">{it_lien}<a class="btn" href="#" data-mailto data-cta="securite-echange-technique">Demander un échange technique</a></p>',
        intro="Hébergeur, isolation, accès, sauvegardes, réversibilité : il pose les questions, nous répondons par écrit.",
        ident="responsable-informatique",
    )
    corps += appel_final(position="securite")
    page("securite/", "Sécurité et données : où vont vos données, et ce que nous refusons de faire",
         "Compte gratuit, compte entreprise ou IA hébergée en Europe : où vont vos données. Classement des données, engagements écrits, sous-traitants nommés, hébergement isolé dès 95 € HT par mois.",
         corps)


def securite_technique():
    """[EN ATTENTE] Structure seulement, contenu dépendant des réponses techniques."""
    rubriques = [
        "Architecture et hébergement", "Isolation et chiffrement", "Accès des utilisateurs",
        "Moteurs d'IA et conditions", "Sauvegardes, continuité, mises à jour",
        "Propriété et réversibilité", "Conformité (sous-traitance, analyse d'impact)",
    ]
    corps = hero(
        "Pour votre responsable informatique",
        "Hébergeur, isolation, accès, moteurs, sauvegardes, réversibilité : les réponses techniques, par écrit.",
        fil=[("securite/", "Sécurité et données"), ("securite/technique/", "Page technique")],
        baseline="Sécurité · page technique",
        extra='  <p class="en-attente">Page en préparation, non publiée : contenu à fournir.</p>\n',
    )
    for i, r in enumerate(rubriques):
        corps += section(r, '<p class="a-fournir">[À FOURNIR]</p>', fond="on-craie" if i % 2 else "")
    corps += section(
        "Notre règle de fiabilité",
        '<p class="lead-encre">Les chiffres sont calculés par du code selon un référentiel validé ; l\'IA reçoit ces chiffres et rédige ; un contrôle rejette tout chiffre qui ne provient pas des données.</p>'
        '<p class="a-fournir">[À CONFIRMER avant publication]</p>',
    )
    corps += section(
        "Échange technique",
        '<p><a class="btn" href="#" data-mailto data-cta="technique-echange">Demander un échange technique</a></p>',
        fond="on-craie",
    )
    page("securite/technique/", "Sécurité : page technique pour votre responsable informatique",
         "Page en préparation.", corps, indexable=False)


# ------------------------------------------------------------------ cas clients
def _cas(chemin, titre, sous_titre, statut, contexte, intervention, resultats, humain, liens, src="", schema=""):
    corps = hero(titre, sous_titre, fil=[("cas/", "Cas clients"), (chemin, titre)], baseline="Cas client anonymisé",
                 extra=f"  <p>{statut}</p>\n")
    corps += section("Contexte", contexte)
    corps += section("Intervention", intervention, fond="on-craie")
    corps += section("Résultats", resultats + schema + (f'<p class="src" style="margin-top:16px">{src}</p>' if src else ""))
    if humain:
        corps += section("Ce que l'humain garde", humain, fond="on-craie")
    corps += section("Pour aller plus loin", liens)
    corps += appel_final(position="cas")
    page(chemin, f"Cas client : {titre}", sous_titre, corps)


def cas_animateurs():
    _cas(
        CAS["animateurs"][0], CAS["animateurs"][1],
        "Niveau 2 · Une tête de réseau en franchise. Les animateurs ont récupéré 20 à 30 % de leur temps, réinvesti sur le terrain.",
        statut_mesure("Mesuré : 20 à 30 % de temps rendu"),
        paras(
            "Les animateurs préparaient leurs visites la veille au soir, en allant chercher les chiffres du point de vente dans plusieurs systèmes. Ils tapaient leurs comptes rendus après coup, souvent de mémoire, et consolidaient leur plan d'action à la main.",
            "Ces tâches sont indispensables à l'animation du réseau. Elles n'ont pas besoin de l'animateur, recruté pour l'écoute, le conseil et la relation.",
        ),
        engage([
            ("Une trame de visite commune", "Chaque visite se prépare, se conclut et se suit de la même façon. Des plans d'action datés et attribués remplacent la liste d'intentions."),
            ("La fiche de visite préparée", "Avant chaque rendez-vous, les chiffres du point de vente, l'historique des visites et les actions ouvertes sont réunis sur une seule fiche."),
            ("Le compte rendu dicté", "L'animateur dicte en sortant du point de vente. Le compte rendu est structuré selon la trame, et il le relit avant de le partager."),
            ("Le suivi des actions", "À l'échéance de chaque action, une relance est préparée. L'animateur décide de l'envoyer."),
            ("La synthèse pour la direction", "Chaque mois, une synthèse du réseau tirée des comptes rendus, sans consolidation à la main."),
        ]) + paras("Prototype testé sur un périmètre réduit avant déploiement."),
        _schema("s7")
        + f"<p>{statut_mesure()}</p>",
        liste([
            "La visite, le diagnostic, le conseil et la relation avec le franchisé.",
            "La relecture et la correction de chaque compte rendu avant son partage.",
            "La décision d'envoyer chaque relance : aucun message ne part au franchisé sans l'animateur.",
        ]),
        '<p><a class="link-quiet" href="@/phares/preparer-les-visites/">Lire la fiche détaillée « Préparer les visites »</a> &nbsp;·&nbsp; '
        '<a class="link-quiet" href="@/offres/construire-et-deployer/">Le niveau 2 : construire et déployer</a> &nbsp;·&nbsp; '
        '<a class="link-quiet" href="@/services/direction-des-operations/">Direction des opérations</a></p>',
        src="Source : cas client Metivance, tête de réseau en franchise, présenté anonymisé. Temps d'un animateur mesuré avant et après sur un périmètre réduit, avant tout déploiement.",
    )


def cas_prospects():
    _cas(
        CAS["prospects"][0], CAS["prospects"][1],
        "Niveau 2 · Une entreprise B2B, spécialiste de la data et de l'IA. Conversion doublée sur les prospects qualifiés.",
        statut_mesure("Mesuré : conversion doublée"),
        paras(
            "Les commerciaux appelaient leur fichier de prospects dans l'ordre d'arrivée, avec le même discours pour tous. Les bons prospects attendaient leur tour au milieu des autres, et personne ne savait pourquoi une vente se gagnait ou se perdait.",
            "Le problème n'était pas technique. Il était commercial, et c'est par là que nous avons commencé.",
        ),
        engage([
            ("Comprendre pourquoi les ventes se gagnent", "Relecture avec les commerciaux des ventes gagnées et perdues. Les signaux d'intérêt en sortent."),
            ("Surveiller ces signaux chez les prospects", "Une veille automatique sur des informations professionnelles et publiques."),
            ("Classer les prospects", "Ceux qui montrent un signal remontent en tête de liste. Les autres attendent sans être oubliés."),
            ("Préparer l'appel", "Une fiche de contexte : ce qui s'est passé chez le prospect, et pourquoi cela peut le concerner."),
            ("Suivre la conversion", "Prospects qualifiés et non qualifiés, côte à côte, pour vérifier que le classement tient ses promesses."),
        ]) + paras("Les critères ont d'abord été testés à la main. La veille n'a été automatisée qu'ensuite."),
        '<div class="preuve preuve-clair"><b>×2</b><span>de conversion sur les prospects qualifiés, comparés aux prospects non qualifiés.</span></div>'
        + f"<p>{statut_mesure()}</p>",
        liste([
            "Le choix de qui appeler, et ce qui se dit au téléphone.",
            "La relecture de chaque fiche de contexte.",
            "Aucun message n'est envoyé automatiquement : l'outil ne contacte personne.",
        ]),
        '<p><a class="link-quiet" href="@/phares/qualifier-les-prospects/">Lire la fiche détaillée « Qualifier les prospects »</a> &nbsp;·&nbsp; '
        '<a class="link-quiet" href="@/offres/construire-et-deployer/">Le niveau 2 : construire et déployer</a> &nbsp;·&nbsp; '
        '<a class="link-quiet" href="@/services/commercial/">Commercial</a></p>',
        src="Source : cas client Metivance, entreprise B2B spécialiste de la data et de l'IA, présenté anonymisé. Conversion mesurée sur un périmètre réduit.",
    )


def cas_siege():
    _cas(
        CAS["siege"][0], CAS["siege"][1],
        "Niveau 1 · Une tête de réseau de services, siège d'une vingtaine de personnes.",
        statut_mesure("Constat mesuré") + " " + statut_neutre("Résultats constatés par le client, non chiffrés"),
        paras(
            "La direction savait que ses équipes utilisaient l'IA. Elle ne savait ni lesquelles, ni comment, ni avec quelles données.",
            "Le questionnaire a donné la réponse : 18 personnes sur 20 l'utilisaient déjà, la moitié des utilisateurs sur des comptes gratuits ou personnels, quatre outils différents, et 19 personnes sur 20 qui ne connaissaient aucune règle. La moitié pensait que l'outil vérifiait ses réponses sur Internet. Les données manipulées au siège comprenaient des informations de santé et de paie.",
        ) + _schema("s4") + f'<p class="src">{statut_mesure()} &nbsp;Questionnaire de septembre 2026, 20 répondants.</p>',
        liste([
            "Questionnaire nominatif aux équipes, avec l'accord de la direction et des ressources humaines.",
            "Classement des données en trois niveaux, de l'autorisé à l'interdit.",
            "Comparaison de quatre outils du marché et de quatre scénarios de coûts. Recommandation d'un socle commun, autour de 20 € HT par poste et par mois <span class=\"estime-txt\">(estimé, prix publics relevés en novembre 2026)</span>.",
            "Organisation : un pilote IA nommé, des référents par service, un circuit d'ouverture des accès.",
            "Charte d'utilisation en dix rubriques, à faire relire par le conseil de l'entreprise.",
            "Préparation de la consultation des représentants du personnel.",
            "Formation par groupe de niveau, sur des cas réels identifiés par les équipes.",
        ]),
        liste([
            "Des usages uniformisés sur un socle d'outils commun, à la place de quatre outils et de comptes personnels.",
            "Des coûts maîtrisés et connus.",
            "Une productivité nettement améliorée : les équipes utilisaient mal les outils parce qu'elles ne savaient pas comment s'y prendre. La formation a changé la donne.",
        ]) + f"<p>{statut_neutre('Constaté par le client, non chiffré')}</p>",
        liste(["La décision sur les outils.", "La validation de la charte.", "La relecture de chaque production."]),
        '<p><a class="link-quiet" href="@/offres/se-familiariser/">Le niveau 1 : se familiariser avec les outils et les données</a> &nbsp;·&nbsp; '
        '<a class="link-quiet" href="@/questions/risques-ia-entreprise/">Quels risques pour mon entreprise ?</a></p>',
    )


def cas_reseaux():
    _cas(
        CAS["reseaux"][0], CAS["reseaux"][1],
        "Niveau 2 · Deux enseignes en franchise, dont l'une compte plus de 200 points de vente.",
        statut_neutre("Preuve de concept en service") + " " + statut_a_mesurer(),
        paras("Les animateurs préparaient leurs visites à la main, en allant chercher les chiffres dans plusieurs outils. La direction ne disposait pas d'une vue d'ensemble du réseau, à jour, comparant les points de vente entre eux."),
        paras("Deux outils conçus à partir du métier de l'animateur et de la direction :")
        + liste([
            "un tableau de bord de pilotage du réseau, qui compare les points de vente et signale les écarts ;",
            "une préparation de visite, qui rassemble pour chaque point de vente les indicateurs, les points forts, les points d'attention, les avis clients récents et les questions à aborder pendant la visite.",
        ])
        + paras("Les chiffres sont calculés par des règles validées ; l'IA rédige les synthèses à partir de ces chiffres."),
        paras("Les outils fonctionnent aujourd'hui en preuve de concept, en situation réelle. Gain : à mesurer."),
        None,
        '<p><a class="link-quiet" href="@/tetes-de-reseau/">Têtes de réseau</a> &nbsp;·&nbsp; '
        '<a class="link-quiet" href="@/phares/tableau-de-bord-reseau/">Usage « Tableau de bord réseau »</a> &nbsp;·&nbsp; '
        '<a class="link-quiet" href="@/offres/integrer-et-internaliser/">Intégrer et internaliser</a></p>',
    )


def cas_index():
    fiches = [
        ("animateurs", "2", "direction-des-operations", "tetes-de-reseau", "Niveau 2 · Direction des opérations · Têtes de réseau",
         statut_mesure("Mesuré : 20 à 30 % de temps rendu"), "Préparation des visites, comptes rendus et plans d'action outillés."),
        ("prospects", "2", "commercial", "", "Niveau 2 · Commercial",
         statut_mesure("Mesuré : conversion doublée"), "Prospects classés selon leurs signaux d'intérêt, appel préparé."),
        ("siege", "1", "direction-generale", "tetes-de-reseau", "Niveau 1 · Direction générale · Têtes de réseau",
         statut_neutre("Constat mesuré, gains constatés"), "État des lieux, classement des données, socle d'outils, charte et formation."),
        ("reseaux", "2", "direction-des-operations direction-generale", "tetes-de-reseau", "Niveau 2 · Direction des opérations · Têtes de réseau",
         statut_neutre("Preuve de concept, gain à mesurer"), "Tableau de bord de pilotage du réseau et préparation des visites."),
    ]
    items = ""
    for cle, niv, serv, vert, tag, st, txt in fiches:
        lien, titre = CAS[cle]
        items += (f'<li data-niveau="{niv}" data-service="{serv}" data-verticale="{vert}">'
                  f'<a href="@/{lien}" class="phare-card"><span class="phare-tag">{tag}</span><h3>{titre}</h3>'
                  f'<p class="carte-texte">{txt}</p>{st}</a></li>')
    filtres = (
        '<div class="filtres" role="group" aria-label="Filtrer les cas">'
        '<button type="button" aria-pressed="true" data-filtre="">Tous</button>'
        '<button type="button" aria-pressed="false" data-filtre="niveau=1">Niveau 1</button>'
        '<button type="button" aria-pressed="false" data-filtre="niveau=2">Niveau 2</button>'
        '<button type="button" aria-pressed="false" data-filtre="service=direction-generale">Direction générale</button>'
        '<button type="button" aria-pressed="false" data-filtre="service=direction-des-operations">Direction des opérations</button>'
        '<button type="button" aria-pressed="false" data-filtre="service=commercial">Commercial</button>'
        '<button type="button" aria-pressed="false" data-filtre="verticale=tetes-de-reseau">Têtes de réseau</button>'
        "</div>"
        '<p class="sr-only" aria-live="polite" id="cas-compte"></p>'
    )
    script = """<script>
(function(){
  var btns=document.querySelectorAll('.filtres button'),items=document.querySelectorAll('.cas-liste li'),out=document.getElementById('cas-compte');
  btns.forEach(function(b){b.addEventListener('click',function(){
    btns.forEach(function(x){x.setAttribute('aria-pressed','false')});b.setAttribute('aria-pressed','true');
    var f=b.dataset.filtre,n=0;
    items.forEach(function(li){var ok=true;if(f){var k=f.split('=');ok=(' '+(li.dataset[k[0]]||'')+' ').indexOf(' '+k[1]+' ')>-1;}li.hidden=!ok;if(ok)n++;});
    if(out)out.textContent=n+' cas affichés';
  });});
})();
</script>"""
    corps = hero(
        "Des cas réels, et seulement des résultats prouvés.",
        "Plutôt qu'un catalogue d'outils, nous présentons des cas réels, anonymisés, dont nous expliquons le fonctionnement : la situation de départ, ce que fait l'outil, ce que l'humain garde, ce qui a été mesuré. Aucun client n'est cité sans son accord écrit.",
        fil=[("cas/", "Cas clients")], baseline="Cas clients",
    )
    corps += section_large(
        "Nos cas",
        filtres + '<ul class="phares-grid cas-liste">' + items + "</ul>" + script,
        intro="Filtrez par niveau, par service ou par verticale. Seuls les chiffres mesurés prennent la couleur ocre.",
    )
    corps += section(
        "Comment nous construisons un cas",
        '<ol class="etapes">'
        '<li><div class="et-head"><b>01</b><h3>Un indicateur fixé avant</h3></div><p>Temps, erreurs, délais, conversion, selon l\'usage. Nous le fixons avec vous avant de construire.</p></li>'
        '<li><div class="et-head"><b>02</b><h3>Un état de référence mesuré</h3></div><p>Sur un périmètre réduit : quelques personnes, un service, une campagne. Le chiffre « avant » est posé.</p></li>'
        '<li><div class="et-head"><b>03</b><h3>Un outil en situation réelle</h3></div><p>Pas de démonstration, un usage sur un cas vrai. Les équipes concernées participent à la construction.</p></li>'
        '<li><div class="et-head"><b>04</b><h3>Le même indicateur après</h3></div><p>Mesuré sur le même périmètre, avec la même méthode. Si le gain n\'est pas là, nous nous arrêtons.</p></li>'
        '<li><div class="et-head"><b>05</b><h3>Un cas publié, s\'il est publiable</h3></div><p>Anonymisé, avec votre accord écrit. L\'ocre n\'apparaît que sur les résultats mesurés.</p></li>'
        "</ol>",
        intro="Même méthode pour chaque usage, même façon de mesurer.",
        fond="on-craie",
    )
    corps += appel_final(position="cas-index")
    page("cas/", "Cas clients : des résultats mesurés, anonymisés",
         "Quatre cas clients anonymisés : temps rendu aux animateurs, conversion doublée, reprise en main de l'IA dans un siège, pilotage de deux réseaux. Seuls les chiffres mesurés sont publiés.",
         corps)


def tout():
    securite()
    securite_technique()
    cas_index()
    cas_animateurs()
    cas_prospects()
    cas_siege()
    cas_reseaux()
