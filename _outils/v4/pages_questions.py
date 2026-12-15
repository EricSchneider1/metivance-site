"""Rubrique « Vos questions » : hub et 14 pages (gabarit : réponse courte en tête, puis le détail)."""
from gabarit import (PUBLIER_TECHNIQUE, appel_final, engage, faq_jsonld, hero, liste, mention_prix, page,
                     paras, section, section_large, statut_mesure)
from pages_offres import Q, liens_questions
from visuels import schema
from pages_securite_cas import classement, trois_chemins

THEMES = [
    ("Risques et obligations", ["risques", "obligations", "charte"]),
    ("Données et sécurité", ["donnees", "confier", "europe", "securiser", "prestataire"]),
    ("Outils et coûts", ["outil", "couts", "modeste"]),
    ("Équipes et gains", ["former", "temps", "soi-meme"]),
]

OFFRES_LIEES = {
    "n1": ("offres/se-familiariser/", "Niveau 1 : se familiariser avec les outils et les données", "À partir de 2 800 € HT*"),
    "n2": ("offres/construire-et-deployer/", "Niveau 2 : construire et déployer", "Hébergement à partir de 95 € HT par mois*"),
    "n3": ("offres/integrer-et-internaliser/", "Niveau 3 : intégrer et internaliser", "Sur devis*"),
    "sec": ("securite/", "Sécurité et données", "Où vont vos données, et ce que nous refusons de faire"),
}


def visibles(cles):
    return [c for c in cles if c != "prestataire" or PUBLIER_TECHNIQUE]


def theme_de(cle):
    for nom, cles in THEMES:
        if cle in cles:
            return nom, cles
    return None, []


SOURCE_QUESTIONNAIRE = "Questionnaire mené chez un client, septembre 2026, 20 répondants. Chiffres mesurés."
SCHEMAS_Q = {
    "risques": ("s4", SOURCE_QUESTIONNAIRE),
    "donnees": ("s2", ""),
    "outil": ("s2", ""),
    "europe": ("s2", ""),
    "modeste": ("s2", ""),
    "confier": ("s3", ""),
    "charte": ("s3", "Le classement des données, socle de toute charte."),
    "securiser": ("s3", ""),
    "temps": ("s5", ""),
    "soi-meme": ("s1", ""),
}


def _question(cle, reponse, sections, offres, description, avertissement="", sources="", indexable=True):
    lien, titre = Q[cle]
    corps = hero(titre, fil=[("questions/", "Vos questions"), (lien, titre)], baseline="Vos questions",
                 extra=(f'  <p class="avertissement">{avertissement}</p>\n' if avertissement else "")
                 + (('  <p class="en-attente">Page en préparation, non publiée : contenu à fournir.</p>\n') if not indexable else ""))
    corps += ('<section class="section tight"><div class="wrap"><div class="reponse-courte">'
              f'<p class="rc-titre">La réponse courte</p><p>{reponse}</p></div></div></section>\n')
    if cle in SCHEMAS_Q:
        code, leg = SCHEMAS_Q[cle]
        corps += f'<section class="section tight"><div class="wrap">{schema(code, leg)}</div></section>\n'
    fonds = ["on-craie", ""]
    for i, (t, contenu) in enumerate(sections):
        corps += section(t, contenu, fond=fonds[i % 2])
    if sources:
        corps += section("Sources", sources, fond="on-craie" if len(sections) % 2 == 0 else "")
    blocs = "".join(
        f'<li><a href="@/{OFFRES_LIEES[o][0]}"><b>{OFFRES_LIEES[o][1]}</b><span>{OFFRES_LIEES[o][2]}</span></a></li>'
        for o in offres)
    prix = any(o in ("n1", "n2", "n3") for o in offres)
    corps += section("Ce que nous proposons", f'<ul class="cailloux">{blocs}</ul>' + (mention_prix() if prix else ""), fond="on-encre")
    nom, cles = theme_de(cle)
    autres = [c for c in visibles(cles) if c != cle]
    if autres:
        corps += section(f"Dans le même thème : {nom.lower()}", liens_questions(autres)
                         + '<p style="margin-top:20px"><a class="link-quiet" href="@/questions/">Toutes les questions</a></p>')
    corps += appel_final(position="question")
    page(lien, titre, description, corps, jsonld=faq_jsonld([(titre, reponse)]) if indexable else None, indexable=indexable)


def q_risques():
    _question(
        "risques",
        "Le risque principal n'est pas l'outil, c'est l'usage sans cadre : des données confidentielles saisies dans des comptes gratuits, des réponses fausses mais convaincantes reprises sans vérification, et des coûts invisibles. La plupart de ces risques se traitent avec des outils communs, une charte et une formation.",
        [
            ("Les six risques à connaître", engage([
                ("Les données personnelles", "Y compris les données de santé. Saisies dans un compte gratuit, elles sortent du cadre que l'entreprise maîtrise."),
                ("La confidentialité et le secret des affaires", "Un document interne, un chiffre, une stratégie collés dans un outil qui n'a aucun contrat avec votre entreprise."),
                ("Les erreurs crédibles", "L'outil peut se tromper avec aplomb, s'appuyer sur des sources obsolètes, reproduire des biais. Une réponse reprise sans vérification engage celui qui la diffuse."),
                ("Les droits et l'image", "Ce que l'outil produit est publié au nom de l'entreprise : il engage son image et soulève des questions de droits."),
                ("Le risque social", "L'introduction d'un outil d'IA peut imposer de consulter le CSE. Voir <a href=\"@/questions/obligations-ia-employeur/\">« Quelles sont mes obligations ? »</a>."),
                ("La dispersion des outils et des coûts", "Des abonnements personnels, des outils en double, des dépenses que personne ne voit."),
            ])),
            ("Un exemple réel", paras(
                "Dans un siège d'une vingtaine de personnes, le questionnaire a montré que 18 personnes sur 20 utilisaient déjà l'IA, la moitié des utilisateurs sur des comptes gratuits ou personnels, avec quatre outils différents. 19 personnes sur 20 ne connaissaient aucune règle. Les données manipulées comprenaient des informations de santé et de paie.")
                + f'<p class="src">{statut_mesure()} &nbsp;Questionnaire de septembre 2026, 20 répondants.</p>'
                + '<p><a class="link-quiet" href="@/cas/reprendre-la-main-sur-l-ia/">Lire le cas</a></p>'),
            ("Comment les traiter", paras("Dans le bon ordre : savoir qui utilise quoi, choisir des outils communs sur des comptes de l'entreprise, poser une charte qui dit ce qui est permis, puis former les équipes sur des cas réels de leur poste.")),
        ],
        ["n1"],
        "Données confidentielles dans des comptes gratuits, erreurs reprises sans vérification, coûts invisibles : les risques de l'IA en entreprise, et comment les traiter.",
    )


def q_donnees():
    _question(
        "donnees",
        "Cela dépend du compte utilisé. Sur un compte gratuit, vos conversations peuvent servir à entraîner les modèles. Sur un compte d'entreprise, elles ne servent pas à l'entraînement mais sont traitées chez l'éditeur, parfois hors d'Europe. Sur une IA hébergée pour vous en Europe, elles restent dans un espace fermé.",
        [
            ("Les trois chemins", trois_chemins()),
            ("À vérifier pour chaque éditeur", paras("Les paramètres d'entraînement varient selon l'éditeur et selon l'offre souscrite. Chaque affirmation sur un éditeur se vérifie sur sa documentation officielle, à la date où vous choisissez votre outil.")
             + '<p><a class="link-quiet" href="@/securite/">Notre tableau des sous-traitants, daté</a></p>'),
        ],
        ["n1", "sec"],
        "Compte gratuit, compte d'entreprise ou IA hébergée en Europe : où vont vos données quand vos équipes utilisent une IA, et qui peut y accéder.",
    )


def q_obligations():
    _question(
        "obligations",
        "Trois cadres s'appliquent : le RGPD pour les données personnelles, le règlement européen sur l'IA, qui impose notamment de former les personnes qui utilisent ces outils, et le Code du travail, qui peut imposer de consulter le CSE avant d'introduire un outil d'IA. Les obligations dépendent de votre taille et de vos usages.",
        [
            ("Le RGPD", paras(
                "Le règlement (UE) 2016/679 s'applique dès que des données personnelles sont saisies dans un outil : minimisation des données, information des personnes, registre des traitements.",
                "Les amendes administratives peuvent atteindre 20 millions d'euros ou 4 % du chiffre d'affaires annuel mondial (article 83).")),
            ("Le règlement européen sur l'IA", paras(
                "Le règlement (UE) 2024/1689 contient un article 4, sur la maîtrise de l'IA, qui s'applique depuis le 2 février 2025. Il demande aux fournisseurs et aux déployeurs de prendre des mesures pour assurer un niveau suffisant de maîtrise de l'IA à leur personnel, selon le contexte d'usage.",
                "Le règlement « omnibus numérique sur l'IA », définitivement approuvé par le Conseil le 29 juin 2026, a reporté les obligations des systèmes à haut risque autonomes, dont les usages d'emploi et de recrutement, au 2 décembre 2027, et celles des systèmes intégrés à des produits au 2 août 2028.")),
            ("Le Code du travail et le CSE", paras(
                "Dans les entreprises d'au moins 50 salariés, le CSE est informé et consulté sur l'introduction de nouvelles technologies (article L2312-8, II, 4°).",
                "Plusieurs juges des référés ont suspendu des outils d'IA déployés sans consultation du CSE : tribunal judiciaire de Nanterre le 14 février 2025, tribunal judiciaire de Créteil le 15 juillet 2025, décision confirmée par la cour d'appel de Paris le 21 mai 2026. À l'inverse, le tribunal judiciaire de Paris a jugé le 10 février 2026 que le déploiement de Copilot 365 n'imposait pas la consultation : c'est l'effet sur les conditions de travail qui compte, pas la technologie en soi.",
                "Le délit d'entrave au fonctionnement régulier du CSE est puni de 7 500 € d'amende (article L2317-1).")),
            ("La charte d'utilisation", paras(
                "Pour être opposable comme le règlement intérieur, un document qui comporte des obligations générales et permanentes est traité comme une adjonction au règlement intérieur (article L1321-5). Il est alors soumis à l'avis du CSE et communiqué à l'inspecteur du travail (article L1321-4).")
                + '<p><a class="link-quiet" href="@/questions/charte-ia-entreprise/">Que doit contenir une charte ?</a></p>'),
            ("Ce que nous faisons, et ce que nous ne faisons pas", paras("Le niveau 1 comprend un appui à la mise en conformité : RGPD, règlement européen sur l'IA, consultation des représentants du personnel quand elle s'impose. Nous vous aidons à vous mettre en conformité. Nous ne la promettons pas : la responsabilité reste la vôtre, avec votre conseil juridique et votre délégué à la protection des données.")),
        ],
        ["n1"],
        "RGPD, règlement européen sur l'IA, consultation du CSE, charte d'utilisation : les obligations de l'employeur quand ses salariés utilisent l'IA. Faits vérifiés au 5 décembre 2026.",
        avertissement="Informations générales, pas un avis juridique ; à valider avec votre conseil. Faits vérifiés au 5 décembre 2026.",
        sources=liste([
            "RGPD, règlement (UE) 2016/679, et règlement (UE) 2024/1689 sur l'IA : EUR-Lex.",
            "Règlement « omnibus numérique sur l'IA » : Parlement européen, communiqué du 16 juin 2026 ; EUR-Lex pour le texte publié.",
            '<a href="https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043975196" rel="noopener">Code du travail, article L2312-8 (Légifrance)</a>.',
            '<a href="https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000035634273" rel="noopener">Code du travail, article L2317-1 (Légifrance)</a>.',
            "Code du travail, articles L1321-4 et L1321-5 (Légifrance).",
            "Jurisprudence : commentaires de CMS Francis Lefebvre et des Éditions Tissot.",
        ]),
    )


def q_charte():
    rubriques = [
        "Objet et principes", "Outils autorisés et comptes", "Classement des données", "Données interdites",
        "Vérification et responsabilité humaine", "Transparence sur l'usage de l'IA", "Droits, contenus et image de marque",
        "Usages RH et garde-fous", "Sécurité et accès", "Contrôle, sanctions et mise à jour",
    ]
    _question(
        "charte",
        "Oui, dès que vos équipes utilisent l'IA : c'est le document qui dit ce qui est permis, avec quels outils et quelles données. Elle tient en dix rubriques et doit être relue par votre conseil.",
        [
            ("Les dix rubriques", '<ol class="dix">' + "".join(f"<li>{r}</li>" for r in rubriques) + "</ol>"),
            ("Pour qu'elle s'applique", paras("Une charte qui comporte des obligations générales et permanentes est traitée comme une adjonction au règlement intérieur : avis du CSE, communication à l'inspecteur du travail.")
             + '<p><a class="link-quiet" href="@/questions/obligations-ia-employeur/">Le détail dans « Quelles sont mes obligations ? »</a></p>'),
            ("Ce que nous livrons", paras("Au niveau 1, la charte est livrée complète, en dix rubriques, pour vos salariés et vos prestataires. Vous la personnalisez et la faites relire par votre conseil avant de la diffuser.")),
        ],
        ["n1"],
        "Une charte d'utilisation de l'IA en dix rubriques : outils autorisés, classement des données, données interdites, vérification humaine, usages RH, sécurité, contrôle.",
    )


def q_confier():
    _question(
        "confier",
        "Classez la donnée avant de la saisir. Les contenus publics peuvent aller dans les outils validés. Les documents internes, seulement anonymisés et sur un compte de l'entreprise. Les données de santé, de paie, les évaluations et les contrats nominatifs, dans aucun outil non validé.",
        [
            ("Le classement en trois niveaux", classement()),
            ("Quelques exemples", engage([
                ("Marketing et communication", "Un contenu déjà public : autorisé dans les outils validés."),
                ("Direction", "Des chiffres agrégés, un compte rendu sans noms : après anonymisation, sur un compte de l'entreprise."),
                ("Ressources humaines et paie", "Paie, évaluations, CV, contrats nominatifs : interdits dans tout outil non validé."),
            ], colonnes=1)),
            ("Pour les données sensibles", paras("Une IA hébergée pour vous, en Europe, dans un espace fermé, est la seule voie envisageable pour vos données les plus sensibles. Elle démarre à 95 € HT par mois*.")),
        ],
        ["n1", "n2"],
        "Autorisé, après anonymisation, interdit : comment classer vos données avant de les confier à une IA, avec des exemples par service.",
    )


def q_outil():
    _question(
        "outil",
        "Celui que vos équipes utiliseront, sur un compte d'entreprise, avec des conditions claires sur vos données. Le bon choix dépend de vos usages, de votre messagerie et de votre suite bureautique, et de la sensibilité de vos données.",
        [
            ("Les critères", engage([
                ("Les usages réels", "Ce que vos équipes font vraiment avec l'outil, pas ce que promet la démonstration."),
                ("L'intégration", "À votre messagerie et à vos documents."),
                ("L'administration centralisée", "Des comptes au nom de l'entreprise, attribués et retirés par vous."),
                ("Les conditions sur vos données", "Non-entraînement sur vos données, localisation du traitement."),
                ("Le prix par poste", "Comparé sur des prix vérifiés à la date de votre choix."),
            ])),
            ("Sans parti pris", paras("Nous ne sommes liés à aucun éditeur. Lors de l'état des lieux du niveau 1, nous comparons les outils au regard de vos usages, de vos données et de votre budget, et nous vous recommandons un socle. Vous décidez.")
             + '<p><a class="link-quiet" href="@/partenaires/">Moteurs et partenaires</a></p>'),
        ],
        ["n1"],
        "Usages, intégration à la messagerie, administration, conditions sur vos données, prix par poste : les critères pour choisir un outil d'IA d'entreprise.",
    )


def q_couts():
    _question(
        "couts",
        "En arrêtant la dispersion : un socle d'outils commun, des comptes au nom de l'entreprise, des licences attribuées et retirées, et des usages avancés réservés à ceux qui en ont besoin. Pour un siège d'une vingtaine de postes, un socle complet revient à environ 20 € HT par poste et par mois.",
        [
            ("Les coûts invisibles", paras("Des abonnements personnels payés par les salariés, des outils en double d'un service à l'autre, des licences qui restent actives après un départ. Tant que personne ne fait l'inventaire, personne ne voit la dépense.")),
            ("Un exemple chiffré", paras("Dans un siège d'une vingtaine de personnes, nous avons comparé quatre outils du marché et quatre scénarios de coûts. Le socle commun recommandé revient autour de 20 € HT par poste et par mois.")
             + '<p class="src"><span class="status estime">Estimé</span> &nbsp;Prix publics relevés en novembre 2026, à revérifier au moment de votre choix.</p>'
             + '<p><a class="link-quiet" href="@/cas/reprendre-la-main-sur-l-ia/">Lire le cas</a></p>'),
            ("Et une IA hébergée ?", paras("Une IA hébergée pour vous, en Europe, démarre à 95 € HT par mois*, sans serveur à acheter.")
             + '<p><a class="link-quiet" href="@/questions/ia-securisee-cout-modeste/">Peut-on avoir une IA sécurisée sans gros investissement ?</a></p>'),
        ],
        ["n1", "n2"],
        "Socle d'outils commun, comptes au nom de l'entreprise, licences suivies : comment maîtriser les coûts de l'IA. Environ 20 € HT par poste et par mois pour un siège de vingt postes.",
    )


def q_modeste():
    _question(
        "modeste",
        "Oui. Une IA hébergée sur des serveurs à distance en Europe, avec des données isolées, démarre à 95 € HT par mois, sans serveur à acheter. Un serveur installé dans vos locaux se chiffre en dizaines de milliers d'euros, et n'est justifié que dans certains cas.",
        [
            ("Trois options, comparées", engage([
                ("Un compte d'entreprise chez un éditeur", "Pas d'entraînement sur vos données, comptes gérés par vous. Les données sont traitées chez l'éditeur, parfois hors d'Europe."),
                ("Une IA hébergée à distance, en Europe", "Un espace fermé, dédié à votre entreprise, isolé des autres clients. À partir de 95 € HT par mois*, sans serveur à acheter."),
                ("Un serveur en propre", "Installé dans vos locaux : des dizaines de milliers d'euros. Justifié dans certains cas seulement, et nous vous dirons si c'est le vôtre."),
            ], colonnes=1)),
            ("Ce que comprend le prix d'entrée", paras("L'hébergement de vos outils et l'accès à distance. La consommation des moteurs d'IA et la maintenance s'ajoutent en option. La mise en service est sur devis, selon les outils à développer, mettre au point, installer et tester.")),
        ],
        ["n2", "sec"],
        "Une IA hébergée en Europe, avec des données isolées, dès 95 € HT par mois, sans serveur à acheter. Comparaison avec un compte d'entreprise et un serveur en propre.",
    )


def q_europe():
    _question(
        "europe",
        "Pour garder la maîtrise de vos données : savoir où elles sont, qui peut y accéder, et quel droit s'applique. Concrètement, cela passe par un hébergeur européen et des moteurs utilisés dans des conditions qui garantissent que rien ne sort.",
        [
            ("La juridiction compte autant que le lieu", paras(
                "La question n'est pas seulement « est-ce conforme au RGPD ? ». Elle est aussi : quelle juridiction protège mes données ?",
                "Un fournisseur américain qui héberge en Europe reste soumis au CLOUD Act, qui autorise l'administration américaine à lui demander ses données, où qu'elles soient. C'est pourquoi nous n'utilisons un fournisseur américain qu'avec un contrat de sous-traitance signé et une région européenne, et nous mentionnons par écrit qu'il reste soumis au droit américain.")),
            ("Les certifications ne couvrent pas toujours ce que l'on croit", paras("ISO 27001, SOC 2, HDS, SecNumCloud : chacune couvre un périmètre précis. Un groupe peut être certifié pour son infrastructure sans que son service d'IA le soit. Nous ne retenons que les certifications qui couvrent le service effectivement utilisé.")),
            ("Comment faire", paras(
                "Au niveau 2, vos outils sont installés sur des serveurs à distance, en Europe, isolés de ceux des autres clients. Au niveau 3, l'hébergement est à votre choix : nos serveurs sécurisés en Europe, ou des serveurs en propre.",
                "Les fournisseurs que nous utilisons, leur siège, leur lieu d'hébergement et leurs conditions sont listés et datés sur notre page sécurité.")
                + '<p><a class="link-quiet" href="@/securite/">Voir le tableau des sous-traitants</a></p>'),
        ],
        ["n2", "n3"],
        "Héberger son IA en Europe : savoir où sont vos données, qui y accède et quel droit s'applique. Juridiction, CLOUD Act, certifications, et comment faire.",
    )


def q_securiser():
    _question(
        "securiser",
        "Avec quatre règles simples : n'accorder à chaque outil que les accès dont il a besoin, tester avant d'ouvrir, garder une trace de ce qui est fait, et faire relire par un humain tout ce qui engage l'entreprise.",
        [
            ("L'erreur la plus courante : donner tous les droits au départ", paras("Un outil d'IA qui agit dans vos logiciels est, par défaut, aussi puissant que les droits qu'on lui donne. S'il peut écrire dans votre fichier clients, il peut tout y écrire. S'il peut envoyer des e-mails en votre nom, il peut en envoyer à tous vos contacts d'un coup.")),
            ("Les quatre règles", engage([
                ("Le moindre privilège", "Chaque outil n'accède qu'aux données et aux logiciels dont il a besoin pour sa tâche. Rien d'autre."),
                ("Le bac à sable", "L'outil est testé sur un périmètre réduit avant d'être ouvert à tous. L'indicateur est fixé avant, le gain mesuré après."),
                ("La traçabilité", "On sait ce que l'outil a fait, sur quelles données, et qui l'a validé. Un journal est tenu, consultable."),
                ("La supervision humaine", "Les actions qui engagent (un envoi, une décision sur une personne, la modification d'un contrat) passent toujours par une relecture humaine."),
            ])),
            ("Et chez vous ?", paras("Ces règles s'appliquent dès le premier outil déployé. Posées après coup, elles coûtent des arbitrages difficiles. Posées avant, elles font partie du cahier des charges.")),
        ],
        ["n1", "sec"],
        "Moindre privilège, bac à sable, traçabilité, supervision humaine : quatre règles pour sécuriser les usages de l'IA de vos équipes.",
    )


def q_prestataire():
    """[EN ATTENTE] Liste à établir à partir des réponses techniques."""
    _question(
        "prestataire",
        "Où sont mes données, qui y accède, avec quel moteur, comment sont-elles sauvegardées, et que récupère-t-on si l'on arrête. Un prestataire sérieux répond à chacune par écrit.",
        [("Les questions, et ce que nous répondons", '<p class="a-fournir">[À FOURNIR : liste des questions, chacune suivie de « ce que nous répondons »]</p>')],
        ["sec"],
        "Page en préparation.",
        indexable=False,
    )


def q_former():
    _question(
        "former",
        "Par petits groupes de niveau, sur des cas réels de leur poste, en commençant par comprendre ce que l'outil fait et ne fait pas. Les formats courts et répétés fonctionnent mieux qu'une journée entière.",
        [
            ("Ce que les équipes nous ont dit", paras("Dans le siège où nous avons mené l'état des lieux, les équipes préféraient des ateliers en présentiel, en petit groupe, et des séances courtes et régulières. Une journée complète ne convainquait presque personne.")
             + '<p><a class="link-quiet" href="@/cas/reprendre-la-main-sur-l-ia/">Lire le cas</a></p>'),
            ("Un parcours par niveau", '<ol class="etapes">'
             '<li><div class="et-head"><b>01</b><h3>Comprendre et sécuriser</h3></div><p>Ce que l\'outil fait et ne fait pas, les données à ne pas saisir, la vérification des réponses.</p></li>'
             '<li><div class="et-head"><b>02</b><h3>Passer de l\'usage ponctuel à l\'outil d\'équipe</h3></div><p>Des usages partagés, construits sur les tâches réelles du service.</p></li>'
             '<li><div class="et-head"><b>03</b><h3>Agents et automatisation</h3></div><p>Confier des tâches entières à l\'outil, avec les règles de sécurité qui vont avec.</p></li>'
             "</ol>"),
            ("Une obligation, aussi", paras("Le règlement européen sur l'IA demande, depuis le 2 février 2025, d'assurer un niveau suffisant de maîtrise de l'IA au personnel qui utilise ces outils (article 4).")
             + '<p><a class="link-quiet" href="@/questions/obligations-ia-employeur/">Quelles sont mes obligations ?</a></p>'),
        ],
        ["n1"],
        "Former ses équipes à l'IA par petits groupes de niveau, sur des cas réels, en formats courts et répétés. Un parcours en trois étapes.",
    )


def q_temps():
    _question(
        "temps",
        "Oui, quand elle retire une tâche entière et non quand elle ajoute une étape de plus. La seule façon de le savoir est de mesurer : un indicateur fixé avant, un état de référence, le même indicateur après.",
        [
            ("Le piège : mesurer après coup ce qui arrange", paras("Un outil qui plaît aux équipes n'est pas forcément un outil qui rapporte. L'indicateur qui compte est le gain métier : temps rendu, erreurs évitées, délais tenus, conversion améliorée.")),
            ("La méthode en quatre étapes", '<ol class="etapes">'
             '<li><div class="et-head"><b>01</b><h3>Fixer l\'indicateur avant</h3></div><p>Un seul indicateur par usage, mesurable. Le temps consacré à une tâche, un délai, un taux d\'erreur, une conversion.</p></li>'
             '<li><div class="et-head"><b>02</b><h3>Mesurer l\'état de référence</h3></div><p>Sur un périmètre réduit, pendant une période assez longue pour éviter l\'anecdote.</p></li>'
             '<li><div class="et-head"><b>03</b><h3>Mettre l\'outil entre les mains des mêmes personnes</h3></div><p>Un usage réel, pas une démonstration. La formation fait partie de la mesure.</p></li>'
             '<li><div class="et-head"><b>04</b><h3>Mesurer après, avec la même méthode</h3></div><p>Même indicateur, même périmètre. Si le gain est là, on déploie. S\'il n\'est pas là, on arrête, et on le dit.</p></li>'
             "</ol>"),
            ("Ce que nous avons mesuré", '<ul class="chiffres chiffres-2">'
             '<li><b>20 à 30 %</b><span>de temps rendu aux animateurs d\'une enseigne en réseau.</span></li>'
             '<li><b>×2</b><span>de conversion sur des prospects qualifiés par leurs signaux d\'intérêt.</span></li></ul>'
             + f'<p class="src">{statut_mesure()} &nbsp;Cas clients anonymisés, mesurés avant et après sur un périmètre réduit.</p>'
             + '<p><a class="link-quiet" href="@/cas/">Voir les cas</a></p>'),
        ],
        ["n2"],
        "L'IA fait gagner du temps quand elle retire une tâche entière. Comment le mesurer : un indicateur fixé avant, un état de référence, le même indicateur après.",
    )


def q_soi_meme():
    _question(
        "soi-meme",
        "Les deux se combinent. Vos équipes peuvent apprendre à créer leurs propres outils : c'est souvent le plus durable. Un accompagnement fait gagner du temps sur le cadrage, la sécurité et la mesure, là où les erreurs coûtent le plus cher.",
        [
            ("Faire avec vous, ou faire pour vous", paras("Au niveau 2, nous formons vos équipes à devenir autonomes et à créer elles-mêmes leurs outils, ou nous les construisons à leur place, ou les deux. Vous choisissez.")),
            ("Ce qui demande un appui", engage([
                ("Le cadrage", "Repérer, métier par métier, les tâches où l'outil fera gagner du temps plutôt que d'en consommer."),
                ("La sécurité", "Choisir où vont les données, quel moteur utiliser, qui accède à quoi."),
                ("La mesure", "Fixer l'indicateur avant de construire, et vérifier le gain après."),
            ], colonnes=1)),
        ],
        ["n2"],
        "Faire soi-même ou se faire accompagner pour ses outils d'IA : les deux se combinent. Ce qu'une équipe peut faire seule, ce qui demande un appui.",
    )


def hub():
    blocs = ""
    for nom, cles in THEMES:
        blocs += f'<div class="theme"><h3>{nom}</h3>{liens_questions(visibles(cles))}</div>'
    corps = hero("Les questions qu'on nous pose.",
                 "Des réponses courtes, puis le détail, sans jargon. Si la vôtre n'y est pas, posez-la-nous.",
                 fil=[("questions/", "Vos questions")], baseline="Vos questions",
                 cta=['<a class="btn" href="#" data-mailto data-cta="questions-poser">Poser votre question</a>'])
    corps += section_large("Par thème", f'<div class="themes">{blocs}</div>')
    corps += section("Besoin d'une définition ?",
                     paras("Modèle, prompt, token, agent, RGPD, AI Act : les mots de l'IA expliqués en français simple, avec un exemple concret pour chacun.")
                     + '<p><a class="link-quiet" href="@/glossaire-ia/">Ouvrir le glossaire IA</a></p>', fond="on-craie")
    corps += appel_final(position="questions")
    page("questions/", "Vos questions sur l'IA en entreprise : risques, données, coûts, équipes",
         "Risques, obligations, données, sécurité, outils, coûts, formation, gains : les questions qu'on nous pose sur l'IA en entreprise, avec une réponse courte puis le détail.",
         corps)


def tout():
    hub()
    q_risques()
    q_donnees()
    q_obligations()
    q_charte()
    q_confier()
    q_outil()
    q_couts()
    q_modeste()
    q_europe()
    q_securiser()
    q_prestataire()
    q_former()
    q_temps()
    q_soi_meme()
