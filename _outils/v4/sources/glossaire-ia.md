# Glossaire IA Metivance

Mise à jour : 2026-12-15

## Comment lire ce glossaire

Ce glossaire explique en français simple les mots de l'IA que vous croiserez en formation, en réunion ou dans les outils, quel que soit le fournisseur utilisé.

**Le fil rouge.** Faire travailler une IA ressemble à l'arrivée d'une nouvelle équipe, d'un nouveau site ou d'une nouvelle unité de réseau : le savoir-faire de l'entreprise ne produit de résultat que s'il est formalisé, transmis, outillé et contrôlé. Les neuf rubriques suivent ce parcours :

1. Le moteur : ce que vous avez réellement en face de vous.
2. Le cahier des charges : comment formuler la demande.
3. La capacité de travail : ce que l'IA peut garder en tête.
4. Le poste de travail : où ranger ce dont elle a besoin.
5. Le manuel opératoire : comment lui transmettre une méthode une fois pour toutes.
6. Les accès : comment la relier à vos outils et à vos données.
7. Délégation et contrôle : jusqu'où la laisser agir seule.
8. Construire et livrer : quand l'IA fabrique un outil ou un site.
9. Le cadre : données, sécurité et réglementation.

**Format d'une entrée.** Le terme (avec l'anglais entre parenthèses quand c'est le mot d'usage), une définition en une ou deux phrases, puis « En pratique » : un usage concret. Les noms de fonctions varient d'un outil à l'autre et changent souvent ; ils sont donnés à titre d'exemple, à la date indiquée en tête.

## 1. Le moteur

Une IA générative ne « sait » pas : elle produit le texte le plus probable à partir de ce qu'elle a appris et de ce que vous lui donnez.

| Terme | Définition | En pratique |
| --- | --- | --- |
| IA générative | IA qui produit un contenu nouveau (texte, image, son, code) à partir d'une demande. | Rédiger un courrier client, résumer un compte rendu, produire un visuel. |
| LLM (grand modèle de langage) | Programme entraîné sur d'énormes volumes de textes pour comprendre et rédiger comme un humain. C'est le moteur des assistants conversationnels. | Claude, ChatGPT, Le Chat de Mistral ou Gemini reposent chacun sur un LLM. |
| Prédiction du mot suivant | Principe de fonctionnement d'un LLM : il calcule, mot après mot, la suite la plus probable. Il ne consulte pas une base de faits, il produit ce qui ressemble à une bonne réponse. | D'où sa force pour rédiger et reformuler, et sa faiblesse : affirmer avec aplomb une chose fausse. |
| Entraînement | Phase pendant laquelle le modèle apprend à partir de ses données. Vos conversations s'ajoutent au contexte mais ne modifient pas le modèle. | L'IA ne connaît pas vos procédures internes tant que vous ne les lui fournissez pas. |
| Modèle | La version précise du moteur utilisée. Un même fournisseur propose plusieurs modèles, plus rapides ou plus puissants. | Un modèle léger pour trier des e-mails, un modèle avancé pour analyser un contrat. |
| Fournisseur (éditeur) | L'entreprise qui conçoit le modèle et le met à disposition. | Anthropic, OpenAI, Mistral AI, Google, Microsoft. Le choix du fournisseur engage aussi où vont vos données (rubrique 9). |
| Assistant conversationnel (chatbot) | L'application dans laquelle on dialogue avec le modèle. | L'interface web ou mobile où l'on tape sa demande. |
| Effort de raisonnement | Réglage qui détermine combien l'IA « réfléchit » avant de répondre. Plus d'effort : meilleure qualité sur les tâches complexes, mais plus de temps et de consommation. | Effort faible pour reformuler un message, élevé pour bâtir un plan d'action commercial. |
| Hallucination | Réponse fausse donnée avec assurance : chiffre, source, article de loi ou nom inventé. Elle comble les trous plutôt que de dire qu'elle ne sait pas. | Une réponse longue et bien rédigée n'est pas forcément juste : vérifier chiffres et références. |
| Complaisance | Tendance de l'IA à aller dans votre sens : si vous insistez, elle peut changer d'avis ou confirmer une erreur. | Poser une question neutre (« Ce calcul est-il juste ? ») plutôt qu'orientée (« Confirme-moi que… »). |
| Outil d'analyse (exécution de code) | Fonction qui permet à l'IA de réellement calculer, au lieu « d'écrire » un résultat qui a l'air juste. | Pour un tableau de chiffres, vérifier que l'outil est actif et contrôler quelques lignes à la main. |
| Multimodal | Capacité à traiter plusieurs types de contenus : texte, image, PDF, son. | Envoyer la photo d'un chantier ou d'un point de vente et demander un relevé des écarts. |
| Date de coupure des connaissances | Date après laquelle le modèle n'a rien appris. Au-delà, il doit chercher sur le web ou dans vos documents. | Une IA sans recherche web ignore une loi votée ou un tarif modifié le mois dernier. |
| Biais | Tendance du modèle à reproduire les déséquilibres présents dans ses données d'apprentissage. | Relire avec vigilance un tri de candidatures ou une notation de fournisseurs. |

## 2. Le cahier des charges

La qualité du résultat dépend d'abord de la qualité de la demande : contexte, objectif, format attendu, critères de réussite.

| Terme | Définition | En pratique |
| --- | --- | --- |
| Prompt (consigne) | La demande écrite adressée à l'IA. | « Rédige un courriel de 10 lignes à nos clients sur la nouvelle grille tarifaire, ton direct, avec la date d'effet. » |
| Consigne structurée | Méthode pour formuler une demande en cinq temps : la tâche, le contexte, les références jointes, le résultat attendu (longueur, ton, format) et l'invitation à poser des questions. | « Tâche : courriel aux responsables d'équipe. Contexte : nouvelle procédure au 1er février. Référence : procédure jointe. Attendu : 10 lignes, 3 actions. Pose-moi tes questions s'il manque une information. » |
| Prompt système | Consignes de fond, invisibles dans la conversation, qui fixent le rôle et le comportement de l'IA avant toute demande. | Défini par l'éditeur de l'outil, ou par vous dans un assistant sur mesure. |
| Instructions personnalisées (préférences) | Préférences permanentes que l'utilisateur donne à l'outil (son poste, son ton, ses attentes) et qui s'appliquent à toutes ses conversations. | « Réponds toujours en français, sans jargon, et signale ce que tu n'as pas pu vérifier. » |
| Contexte | Toutes les informations fournies pour que l'IA comprenne la situation : documents, chiffres, public visé, contraintes. | Joindre le compte rendu de la dernière réunion d'équipe avant de demander une synthèse. |
| Exemples (few-shot) | Un ou plusieurs modèles du résultat attendu, donnés dans la demande. | Fournir deux fiches produit réussies avant d'en demander dix autres. |
| Questions de clarification | L'IA vous interroge avant de produire, pour lever les ambiguïtés. On peut le lui demander explicitement. | « Avant de rédiger, pose-moi les questions nécessaires. » |
| Mode plan | L'IA propose d'abord un plan de travail que vous validez, puis seulement elle l'exécute. | Valider la structure d'un dossier ou d'un support de formation avant sa rédaction complète. |
| Itération | Améliorer un résultat par allers-retours successifs plutôt qu'en une seule demande. | « Raccourcis la partie 2 et ajoute un exemple chiffré. » |
| Vérification | Contrôle systématique d'une réponse avant de l'utiliser : chiffres, noms, dates, sources. On ne signe que ce que l'on peut assumer devant un client. | « Liste ce que tu as ajouté qui n'est pas dans mes notes », puis ouvrir chaque source citée. |
| Température (part d'aléatoire) | Réglage technique de la variabilité des réponses. C'est pourquoi la même question posée deux fois donne deux réponses différentes. | Rarement réglable dans les assistants grand public ; ne pas s'attendre à un résultat identique d'une fois sur l'autre. |

## 3. La capacité de travail

Par défaut, une IA repart de zéro à chaque nouvelle conversation et ne peut garder qu'une quantité limitée d'informations en tête.

| Terme | Définition | En pratique |
| --- | --- | --- |
| Token (jeton) | Unité de découpage du texte que le modèle lit et produit : un mot courant, un morceau de mot ou un signe. C'est aussi l'unité de facturation des usages payants. | Un long rapport annexé consomme beaucoup de tokens. |
| Fenêtre de contexte | Quantité maximale de tokens que le modèle peut prendre en compte en même temps : la conversation, les documents joints et sa réponse. | Au-delà, les éléments les plus anciens sont résumés ou perdus. |
| Session (conversation) | Un échange suivi avec l'IA. Une nouvelle session ne connaît pas les précédentes, sauf fonction de mémoire. | Ouvrir une nouvelle conversation pour chaque sujet distinct. |
| Mémoire | Fonction qui conserve certaines informations d'une conversation à l'autre (préférences, contexte professionnel). Elle se pilote dans les réglages de l'outil. | Vérifier ce que l'outil a retenu et le corriger ou l'effacer si besoin. |
| Compactage | Résumé automatique ou demandé d'une longue conversation pour libérer de la place tout en gardant l'essentiel. Certains outils le proposent par une commande (par exemple /compact dans Claude Code). | Utile lors d'un long travail de rédaction en plusieurs étapes. |
| Nouvelle conversation (remise à zéro) | Repartir d'un contexte vide pour une nouvelle tâche, afin d'éviter que l'IA mélange les sujets (par exemple /clear dans Claude Code). | Après l'analyse d'un dossier client, repartir à zéro avant d'en traiter un autre. |
| Passation (handoff) | Note de synthèse qui permet de reprendre un travail dans une nouvelle session : où en est-on, ce qui est décidé, ce qui reste à faire. | Demander à l'IA de rédiger cette note en fin de session et la coller au début de la suivante. |
| Quota d'usage | Volume d'utilisation inclus dans votre abonnement sur une période. Les tâches longues et les modèles puissants le consomment plus vite. | Consulter sa consommation dans les réglages (ou par une commande comme /usage dans Claude Code). |

## 4. Le poste de travail

Pour éviter de tout réexpliquer à chaque fois, on installe l'IA dans un espace qui contient les documents et les consignes du sujet.

| Terme | Définition | En pratique |
| --- | --- | --- |
| Projet | Espace qui regroupe des conversations, des documents de référence et des consignes communes sur un même sujet. La fonction existe sous ce nom ou un nom proche chez plusieurs fournisseurs. | Un projet « Relation clients » ou « Animation réseau » avec la charte, le calendrier et les comptes rendus. |
| Espace de travail partagé | Projet ou dossier commun à une équipe, où chacun retrouve les mêmes consignes et documents de référence. | Un espace par service : commercial, comptabilité, ressources humaines. |
| Dossier de travail | Répertoire de fichiers auquel l'IA a accès pour lire et produire des documents, dans les outils qui travaillent sur votre ordinateur. | Donner accès au seul dossier de la mission, pas à tout le disque. |
| Fichier d'instructions | Fichier texte placé dans le dossier de travail, que l'outil lit en premier : règles, contexte, conventions. Son nom dépend de l'outil (CLAUDE.md pour Claude Code, AGENTS.md pour plusieurs autres). | « Ce dossier concerne le client X. Toujours utiliser la charte jointe. Ne jamais citer de noms de personnes. » |
| Markdown (.md) | Format de texte très simple, avec quelques signes pour les titres (#) et les listes (-). Les IA le lisent et l'écrivent facilement. | Préférer un fichier .md à un document mis en page pour les consignes destinées à l'IA. |
| Base de connaissances | Ensemble de documents de référence mis à disposition de l'IA pour qu'elle s'y appuie. | Procédures internes, conditions générales, fiches produits, FAQ clients ou manuel opératoire d'un réseau. |
| Artefact | Livrable produit par l'IA et affiché à côté de la conversation : document, page, tableau, petit outil, que l'on peut modifier et partager. | Une fiche de synthèse ou un calculateur généré pendant l'échange. |

## 5. Le manuel opératoire

Une méthode qui marche se formalise une fois pour être reproduite à l'identique par chacun, comme une procédure d'entreprise ou le manuel opératoire d'un réseau.

| Terme | Définition | En pratique |
| --- | --- | --- |
| Skill (compétence) | Fiche de méthode réutilisable : instructions, modèles et parfois scripts qui apprennent à l'IA à réaliser une tâche précise toujours de la même façon. Terme propre à Claude ; d'autres outils ont des fonctions voisines. | Une skill « compte rendu de visite client » qui applique votre grille et votre mise en forme. |
| Commande slash | Raccourci tapé après le signe / pour déclencher une fonction ou une skill. | /compte-rendu pour lancer directement la bonne méthode. |
| Assistant personnalisé | Version de l'IA paramétrée pour un usage précis, avec ses consignes et ses documents, partageable avec d'autres utilisateurs. Selon l'outil : GPT personnalisé (ChatGPT), Gem (Gemini), agent (Le Chat, Copilot). | Un assistant « questions fréquentes des clients » alimenté par vos conditions générales et vos fiches produits. |
| Plugin | Ensemble prêt à installer qui regroupe plusieurs skills, commandes et connecteurs autour d'un métier. | Un plugin « marketing » qui apporte d'un coup méthodes et accès aux outils concernés. |
| Bibliothèque de consignes | Ensemble de consignes types, rédigées et testées, rangées dans un espace partagé et complétées avec les données du moment. | Trois consignes réutilisables par poste, déposées dans l'espace du service. |

## 6. Les accès

Une IA isolée ne voit que ce que vous lui collez ; reliée à vos outils, elle peut lire et agir directement dans vos applications.

| Terme | Définition | En pratique |
| --- | --- | --- |
| Connecteur | Liaison qui donne à l'IA un accès, en lecture ou en écriture, à une application : messagerie, agenda, stockage de fichiers, CRM. Elle agit avec vos droits d'accès, ni plus ni moins. | Retrouver dans la messagerie les échanges avec un client avant un rendez-vous. |
| MCP (Model Context Protocol) | Norme technique ouverte qui standardise la manière dont une IA se branche à un outil. C'est la tuyauterie qui fait fonctionner la plupart des connecteurs. | Un éditeur de logiciel qui publie un serveur MCP rend son outil utilisable par plusieurs IA. |
| API | Porte d'entrée technique d'un logiciel, qui permet à un autre programme de lui envoyer des demandes et de recevoir des réponses. | Intégrer un modèle d'IA dans votre intranet ou votre logiciel métier. |
| Extension | Module ajouté au navigateur ou à un logiciel, qui permet à une IA d'accéder aux contenus affichés ou d'y agir. | N'en installer aucune sans validation de la personne responsable des outils. |
| RAG (génération augmentée par recherche) | Méthode où l'IA va d'abord chercher les passages utiles dans vos documents, puis rédige sa réponse en s'appuyant dessus. Elle limite les inventions et permet de citer la source. | Un assistant qui répond aux questions des équipes en citant la page de la procédure concernée. |
| Agent | IA qui enchaîne elle-même plusieurs étapes et choisit ses outils pour atteindre un objectif, au lieu de répondre à une seule question. | « Prépare le rendez-vous client » : elle cherche les chiffres, lit les derniers échanges et rédige la synthèse. |
| Sous-agents | Plusieurs instances de l'IA à qui l'agent principal confie des parties d'une même mission, menées en parallèle. | Une étude de marché où chaque sous-agent analyse un concurrent. |
| Recherche web | Capacité de l'IA à consulter des pages internet pour obtenir des informations récentes et citer ses sources. Elle ne s'active que si l'outil le permet et le juge utile. | Vérifier l'actualité d'un concurrent ou d'une réglementation, puis ouvrir les pages citées. |

## 7. Délégation et contrôle

Plus on laisse l'IA agir seule, plus le cadre de contrôle doit être posé avant : qui valide quoi, et à quel moment.

| Terme | Définition | En pratique |
| --- | --- | --- |
| Assistant, automatisation, agent | Trois niveaux de délégation. L'assistant répond et vous décidez ; l'automatisation exécute une suite d'étapes fixes, déclenchée toute seule ; l'agent choisit lui-même ses étapes. | Choisir le niveau le plus simple qui répond au besoin. |
| Tâche candidate à l'automatisation | Tâche répétitive décrite avant d'être automatisée : déclencheur, données d'entrée, étapes, contrôles et gain attendu. | Le reporting mensuel ou la relance des factures impayées en fin de mois. |
| Permissions | Autorisations que l'IA demande avant une action : modifier un fichier, envoyer un message, lancer une commande. | Accepter au cas par cas tant que l'usage n'est pas rodé. |
| Mode automatique | Réglage où l'IA enchaîne ses actions sans demander d'accord à chaque étape, dans les limites fixées. | À réserver aux tâches réversibles et maîtrisées. |
| Humain dans la boucle | Principe selon lequel une personne vérifie et valide les résultats ou les décisions de l'IA à des étapes clés. L'IA ne décide jamais seule à propos d'une personne. | Aucun courrier à un client ou à un franchisé ne part sans relecture. |
| Objectif (mode objectif) | Consigne qui demande à l'IA de poursuivre son travail jusqu'à ce qu'une condition de fin soit atteinte (par exemple /goal dans Claude Code). | « Continue jusqu'à ce que les 40 fiches soient relues et conformes. » |
| Tâche planifiée | Travail que l'IA exécute automatiquement à une heure ou une fréquence donnée, sans intervention. | Une veille concurrentielle livrée chaque lundi à 8 h. |
| Garde-fous | Règles et limites techniques qui empêchent l'IA de faire certaines actions ou de traiter certaines données. | Interdire l'envoi d'e-mails ; limiter l'accès à un seul dossier. |
| Traçabilité | Capacité à retrouver ce que l'IA a fait, avec quelles données et qui l'a validé. | Conserver les versions et l'historique des échanges pour les livrables importants. |

## 8. Construire et livrer

L'IA ne se limite plus au texte : elle peut fabriquer un outil, une page web ou une automatisation, à condition de savoir où le stocker et comment le mettre en service.

| Terme | Définition | En pratique |
| --- | --- | --- |
| Vibe coding | Faire développer une application en la décrivant en langage courant, l'IA écrivant le code. | Décrire un formulaire de remontée d'incidents (atelier, chantier, magasin) et obtenir une première version utilisable. |
| Assistant de code | Outil d'IA spécialisé dans l'écriture et la modification de code (Claude Code, Codex, GitHub Copilot, par exemple). | Faire évoluer le site de l'entreprise sans développeur à temps plein. |
| Prototype | Première version fonctionnelle, destinée à tester une idée avant d'investir. | Valider un outil auprès de quelques utilisateurs pilotes avant de le déployer à tous. |
| GitHub | Plateforme en ligne qui stocke le code d'un projet, conserve l'historique de chaque modification et permet de travailler à plusieurs. | Revenir à la version de la semaine dernière si une modification pose problème. |
| Déploiement | Mise en ligne d'une application ou d'un site pour qu'il soit accessible à ses utilisateurs. | Publier le nouvel outil sur une adresse réservée aux équipes. |
| Hébergement | Serveur sur lequel tourne l'application ou le modèle. Son lieu et son opérateur déterminent où sont traitées les données. | Choisir un hébergement en Europe pour un outil manipulant des données clients. |
| Automatisation (workflow) | Enchaînement d'étapes exécutées automatiquement entre plusieurs outils, avec ou sans IA. | Chaque nouveau contact du site crée une fiche dans le CRM et une alerte au commercial concerné. |

## 9. Le cadre

Utiliser l'IA en entreprise engage la responsabilité de l'entreprise sur les données traitées et sur l'usage fait des résultats. Ces définitions sont pédagogiques et ne constituent pas un avis juridique.

| Terme | Définition | En pratique |
| --- | --- | --- |
| Compte professionnel / compte personnel | Un compte professionnel est souscrit et administré par l'entreprise, sous contrat avec l'éditeur. Un compte gratuit ou personnel n'engage pas l'entreprise, et les conversations peuvent servir à entraîner les modèles selon les réglages. | Pour le travail, utiliser uniquement le compte de l'entreprise. |
| Charte d'utilisation de l'IA | Document interne qui fixe les outils autorisés, les données admises, les règles de vérification et la conduite en cas d'incident. | La signer et l'avoir sous la main avant d'ouvrir les comptes. |
| Pilote IA (référent IA) | Personne désignée pour tenir la liste des outils autorisés, valider les nouvelles connexions et recevoir les signalements. | « Dans le doute, je demande au pilote IA. » |
| Classement des données | Règle qui classe chaque information avant de la saisir, souvent en trois couleurs : vert (public ou fictif), orange (interne, après anonymisation), rouge (interdit). Dans le doute, c'est rouge. | Une offre d'emploi publiée est verte ; un export de paie est rouge. |
| Anonymisation | Retrait de tout ce qui permet d'identifier une personne avant la saisie : noms, coordonnées, numéros de dossier, propriétés des fichiers joints. | « Le client A » ou « la responsable d'agence » plutôt que le nom réel. |
| Donnée à caractère personnel | Toute information se rapportant à une personne identifiée ou identifiable (RGPD, art. 4, point 1). | Nom d'un client, e-mail d'un salarié, chiffre d'affaires rattaché à un dirigeant nommé. |
| Données sensibles | Catégories particulières protégées par le RGPD (art. 9) : origine raciale ou ethnique, opinions politiques, convictions religieuses ou philosophiques, appartenance syndicale, données génétiques, données biométriques servant à identifier une personne, santé, vie sexuelle ou orientation sexuelle. | À ne jamais saisir dans un outil d'IA généraliste. |
| RGPD | Règlement (UE) 2016/679 sur la protection des données personnelles, complété en France par la loi n° 78-17 du 6 janvier 1978 dite Informatique et Libertés. | Vérifier la base légale et l'information des personnes avant de confier leurs données à un outil d'IA. |
| Sous-traitant | Prestataire qui traite des données personnelles pour le compte de l'entreprise ; un contrat doit encadrer ce traitement (RGPD, art. 28). | Le fournisseur d'un outil d'IA utilisé sur des données clients est en principe sous-traitant. |
| Transfert hors UE | Envoi de données personnelles vers un pays situé hors de l'Union, soumis à des conditions particulières (RGPD, chapitre V, art. 44 et suivants). | Savoir où le fournisseur traite et stocke les données. |
| Violation de données | Destruction, perte, altération, fuite ou accès non autorisé à des données personnelles. Elle doit être notifiée à la CNIL dans les meilleurs délais et, si possible, dans les 72 heures, sauf si elle n'est pas susceptible d'engendrer un risque pour les personnes (RGPD, art. 33). | Une donnée rouge saisie par erreur se signale immédiatement, sans attendre. |
| AI Act (règlement européen sur l'IA) | Règlement (UE) 2024/1689, entré en vigueur le 1er août 2024, qui classe les usages de l'IA selon leur niveau de risque. Il a été modifié par le règlement (UE) 2026/1744 (« omnibus numérique sur l'IA »), entré en vigueur le 27 juillet 2026. | Identifier si un usage relève d'une pratique interdite, d'un haut risque ou d'une simple obligation de transparence. |
| Fournisseur / déployeur | Au sens de l'AI Act (art. 3) : le fournisseur développe le système d'IA et le met sur le marché ; le déployeur l'utilise sous sa propre autorité dans un cadre professionnel. | Une entreprise qui utilise un assistant d'IA pour son activité est déployeur. |
| Maîtrise de l'IA | Obligation pour les fournisseurs et les déployeurs de prendre des mesures pour favoriser la maîtrise de l'IA par leur personnel, en tenant compte de ses connaissances, de son expérience et du contexte d'utilisation (AI Act, art. 4, applicable depuis le 2 février 2025, rédaction modifiée par le règlement (UE) 2026/1744). Le texte n'impose pas de garantir un niveau précis par personne. | Former les équipes selon leur poste et leur niveau est l'une des mesures possibles pour y répondre. |
| Pratiques interdites | Usages de l'IA prohibés par l'AI Act (art. 5), par exemple la notation sociale ou la reconnaissance des émotions sur le lieu de travail, sauf exceptions. | À exclure d'emblée de tout projet. |
| Système à haut risque | Usage soumis à des exigences renforcées (annexe III de l'AI Act), notamment dans l'emploi, comme le tri de candidatures. Pour l'annexe III, ces exigences s'appliquent à partir du 2 décembre 2027, après report par le règlement 2026/1744. | Un outil qui présélectionne des candidats à l'embauche entre dans cette catégorie. |
| Obligation de transparence | Obligation d'informer qu'un contenu a été généré ou qu'une personne dialogue avec une IA (AI Act, art. 50). | Signaler sur le site qu'un assistant conversationnel est une IA. |
| Confidentialité des échanges | Ce que le fournisseur fait de vos conversations : durée de conservation, usage ou non pour entraîner ses modèles. Cela dépend de l'offre souscrite et des réglages. | Vérifier le contrat et le paramètre d'entraînement avant d'y mettre des données internes. |
| Souveraineté | Capacité à garder la maîtrise de ses données et de ses outils, notamment par le choix du fournisseur, du lieu d'hébergement et du droit applicable. | Comparer un modèle hébergé en Europe et un service hébergé hors UE pour un même usage. |

Sources : [Règlement (UE) 2024/1689, version consolidée EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/fra) ; [Commission européenne, entrée en vigueur de l'omnibus IA](https://digital-strategy.ec.europa.eu/fr/news/ai-omnibus-enters-force) ; [AI Act Service Desk, article 4](https://ai-act-service-desk.ec.europa.eu/fr/ai-act/article-4).
