# Passer le site sur metivance.fr

Le site est publié par GitHub Pages (dépôt `EricSchneider1/metivance-site`), comme resoia.com.
Le domaine metivance.fr est chez OVH. Aujourd'hui il affiche la page par défaut d'OVH : il n'y a rien à perdre en le basculant.

L'ordre compte : d'abord le DNS chez OVH, ensuite le domaine dans GitHub. Dans l'autre sens, l'adresse github.io redirigerait vers un domaine qui ne répond pas encore.

## 1. Chez OVH : la zone DNS de metivance.fr

Espace client OVH > Noms de domaine > metivance.fr.

**Onglet « Redirection »** : supprimer la redirection de metivance.fr vers www.metivance.fr si elle existe (aujourd'hui, metivance.fr renvoie vers www). Elle entrerait en conflit avec GitHub.

**Onglet « Zone DNS »** :

1. Supprimer les entrées `A` existantes pour `metivance.fr` et `www.metivance.fr` (elles pointent vers 213.186.33.5), ainsi que les éventuelles `AAAA` et `CNAME` sur `www`.
2. Ajouter quatre entrées `A`, sous-domaine vide (le domaine lui-même) :

   | Type | Sous-domaine | Cible |
   |---|---|---|
   | A | (vide) | 185.199.108.153 |
   | A | (vide) | 185.199.109.153 |
   | A | (vide) | 185.199.110.153 |
   | A | (vide) | 185.199.111.153 |

3. Ajouter une entrée `CNAME` :

   | Type | Sous-domaine | Cible |
   |---|---|---|
   | CNAME | www | ericschneider1.github.io. |

Ne pas toucher aux entrées `MX`, `SPF` ni `TXT` liées à la messagerie.

La propagation prend de quelques minutes à quelques heures.

## 2. Chez GitHub : déclarer le domaine

Une fois le DNS propagé (`nslookup metivance.fr` renvoie les adresses 185.199.x.153) :

1. Ajouter à la racine du dépôt un fichier `CNAME` qui contient la seule ligne `metivance.fr`, puis commit et push. Claude peut s'en charger.
2. Dépôt > Settings > Pages : vérifier que « Custom domain » affiche metivance.fr et que le contrôle DNS est vert.
3. Cocher « Enforce HTTPS » dès que la case est disponible (le certificat arrive en général en moins d'une heure).

Conseillé : vérifier le domaine dans les réglages du compte GitHub (Settings > Pages > Add a domain). GitHub fournit une entrée `TXT` à ajouter dans la zone OVH. Cela empêche un autre compte de s'approprier metivance.fr sur GitHub Pages.

## 3. Après la bascule

- https://metivance.fr/ et https://www.metivance.fr/ affichent le site, en HTTPS.
- La landing est à https://metivance.fr/demi-journee-codir/
- L'ancienne adresse https://ericschneider1.github.io/metivance-site/ redirige d'elle-même vers metivance.fr.
- Le plan du site (`sitemap.xml`) et `robots.txt` pointent déjà vers https://metivance.fr.

## Publier une mise à jour

```bash
python "Site web Claude/site-v3/outils/build.py"
bash metivance-site/publier.sh "Message de commit"
```

Le script recopie `site-v3/public` dans ce dépôt (sans toucher à `.git`, `CNAME`, `README.md`, ni à ce fichier), puis fait le commit et le push.

## À savoir

- Le fichier `.htaccess` et les redirections 301 de l'ancien site ne sont pas appliqués par GitHub Pages. Si d'anciennes adresses de metivance.fr circulent encore, elles tomberont sur la page 404, qui renvoie vers l'essentiel.
- metivance.com sert aujourd'hui un WordPress (une page « Blog »). Il n'est pas concerné par cette bascule. La messagerie contact@metivance.com non plus.
