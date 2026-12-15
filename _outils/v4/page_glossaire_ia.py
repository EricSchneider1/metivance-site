"""Page /glossaire-ia/ : glossaire IA en neuf rubriques, en accès libre.

Source : _outils/v4/sources/glossaire-ia.md (copie publiable du document de travail,
sans la section interne « Avant la mise en ligne »). Pour mettre la page à jour :
corriger le fichier .md, changer la date « Mise à jour : AAAA-MM-JJ » en tête,
puis relancer python3 _outils/v4/build.py.
"""
import html
import os
import re
import unicodedata

from gabarit import SITE, bouton, esc, hero, page

SOURCE = os.path.join(os.path.dirname(__file__), "sources", "glossaire-ia.md")
CHEMIN = "glossaire-ia/"
EMAIL = "contact@metivance.com"
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
# Rubrique après laquelle s'insère l'appel à l'action du milieu de page.
CTA_APRES = 5


# ------------------------------------------------------------------ lecture du Markdown
def inline(t):
    """Markdown en ligne utilisé par la source : gras et liens."""
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" rel="noopener">\1</a>', t)
    return t


def brut(t):
    return re.sub(r"\*\*(.+?)\*\*", r"\1", t)


def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def lire():
    src = open(SOURCE, encoding="utf-8").read()
    # Garde-fou : rien de ce qui suit « Avant la mise en ligne » n'est publié.
    src = src.split("## Avant la mise en ligne")[0]
    date = re.search(r"Mise à jour : (\d{4})-(\d{2})-(\d{2})", src)
    blocs = re.split(r"^## ", src, flags=re.M)
    lecture, rubriques, sources = None, [], ""
    for b in blocs[1:]:
        titre, _, corps = b.partition("\n")
        lignes = corps.strip().splitlines()
        if titre.startswith("Comment lire"):
            lecture = corps.strip()
            continue
        m = re.match(r"(\d+)\. (.+)", titre.strip())
        if not m:
            continue
        intro, termes = [], []
        for l in lignes:
            if l.startswith("|"):
                cel = [c.strip() for c in l.strip().strip("|").split("|")]
                if cel[0] in ("Terme", "---") or set(cel[0]) <= {"-"}:
                    continue
                termes.append(cel)
            elif l.startswith("Sources :"):
                sources = l
            elif l.strip():
                intro.append(l.strip())
        rubriques.append({"num": int(m.group(1)), "titre": m.group(2).strip(),
                          "intro": " ".join(intro), "termes": termes})
    return date, lecture, rubriques, sources


def ancres(rubriques):
    """Une ancre stable par terme : le terme sans sa parenthèse, sans accents."""
    vus = set()
    for r in rubriques:
        r["id"] = "rubrique-" + slug(r["titre"])
        for t in r["termes"]:
            base = re.sub(r"\s*\(.*?\)", "", t[0]).strip()
            a = slug(base) or slug(t[0])
            if a in vus:
                a = slug(t[0])
            assert a not in vus, f"ancre en double : {a}"
            vus.add(a)
            t.append(a)


# ------------------------------------------------------------------ composants
def date_fr(m):
    a, mo, j = int(m.group(1)), int(m.group(2)), int(m.group(3))
    return f"{j}{'er' if j == 1 else ''} {MOIS[mo - 1]} {a}", f"{a:04d}-{mo:02d}-{j:02d}"


def bloc_lecture(lecture, rubriques):
    paras_ = [p.strip() for p in lecture.split("\n\n") if p.strip()]
    out = []
    for p in paras_:
        if re.match(r"\d+\. ", p):
            continue  # la liste des rubriques est rendue en sommaire cliquable
        out.append(f"<p>{inline(p.replace(chr(10), ' '))}</p>")
    sommaire = "".join(
        f'<li><a href="#{r["id"]}"><span class="gl-num">{r["num"]}</span>'
        f'<b>{esc(r["titre"])}</b><span class="gl-nb">{len(r["termes"])} termes</span></a></li>'
        for r in rubriques
    )
    # Le paragraphe « fil rouge » se termine par « Les neuf rubriques suivent ce parcours : »,
    # le sommaire suit immédiatement.
    return out[0] + out[1] + f'<ol class="gl-sommaire">{sommaire}</ol>' + "".join(out[2:])


def outils(rubriques, total):
    boutons = '<button type="button" data-rubrique="" aria-pressed="true">Toutes</button>' + "".join(
        f'<button type="button" data-rubrique="{r["id"]}" aria-pressed="false">{r["num"]}. {esc(r["titre"])}</button>'
        for r in rubriques
    )
    return (
        '<div class="gl-outils" role="search">\n<div class="wrap">\n'
        '  <label class="gl-champ"><span class="sr-only">Rechercher un terme</span>'
        '<input type="search" id="gl-q" placeholder="Rechercher un terme (ex. : token, RGPD)" '
        'autocomplete="off" spellcheck="false"></label>\n'
        f'  <div class="filtres gl-filtres" role="group" aria-label="Filtrer par rubrique">{boutons}</div>\n'
        f'  <p class="gl-compte" id="gl-compte" aria-live="polite">{total} termes</p>\n'
        '</div>\n</div>\n'
    )


def entree(t):
    terme, definition, pratique, a = t
    return (
        f'<div class="gl-terme" id="{a}" data-texte="{esc(brut(terme + " " + definition + " " + pratique))}">\n'
        f'  <dt><a class="gl-lien" href="#{a}" title="Lien vers cette définition">{inline(terme)}</a>'
        f'<button type="button" class="gl-copier" data-ancre="{a}" aria-label="Copier le lien vers « {esc(brut(terme))} »">Copier le lien</button></dt>\n'
        f'  <dd><p>{inline(definition)}</p><p class="gl-pratique"><span>En pratique</span>{inline(pratique)}</p></dd>\n'
        "</div>"
    )


def rubrique(r, sources=""):
    termes = "\n".join(entree(t) for t in r["termes"])
    src = f'<p class="gl-sources">{inline(sources)}</p>' if sources else ""
    return (
        f'<section class="section gl-rubrique" id="{r["id"]}" data-rubrique="{r["id"]}"><div class="wrap rail">\n'
        f'  <div class="head"><p class="gl-num-grand">Rubrique {r["num"]}</p><h2>{esc(r["titre"])}</h2>'
        f'<p>{inline(r["intro"])}</p></div>\n'
        f'  <div><dl class="gl-liste">\n{termes}\n</dl>{src}</div>\n'
        "</div></section>\n"
    )


def cta_milieu():
    return (
        '<section class="section on-craie gl-cta-milieu"><div class="wrap">\n'
        '  <div class="gl-cta">\n'
        '    <div>\n'
        '      <p class="baseline">Formation Metivance</p>\n'
        '      <h2>Ces mots, vos équipes les pratiquent sur leurs propres cas.</h2>\n'
        '      <p>Une séance par groupe de niveau, sur les fondamentaux et les risques liés aux données, '
        "avec des cas réels de leur poste. Elle s'inscrit dans un cadre : état des lieux, charte, classement des données.</p>\n"
        '    </div>\n'
        '    <div class="hero-cta">\n'
        f'      {bouton("offres/se-familiariser/", "Découvrir la formation", "glossaire-milieu-formation", ghost=False)}\n'
        f'      {bouton("questions/former-ses-equipes-a-l-ia/", "Former selon le niveau de chacun", "glossaire-milieu-question")}\n'
        '    </div>\n'
        '  </div>\n'
        "</div></section>\n"
    )


def cta_final():
    return (
        '<section class="section on-encre"><div class="wrap" style="text-align:center">\n'
        '  <h2 style="max-width:28ch;margin:0 auto;font-size:clamp(32px,4vw,52px)">'
        "Passer du vocabulaire à la pratique.</h2>\n"
        '  <p class="lead" style="max-width:56ch;margin:24px auto 36px">Metivance forme vos équipes à ces notions, '
        "sur les cas réels de leur poste, et pose avec vous le cadre qui va avec : outils autorisés, charte, données à protéger.</p>\n"
        '  <div class="hero-cta" style="justify-content:center">\n'
        f'    {bouton("offres/se-familiariser/", "Découvrir la formation", "glossaire-final-formation", ghost=False)}\n'
        '    <a class="btn btn-ghost" href="@/entretien/" data-cta="glossaire-final-rdv" data-calendly>Prenons 30 minutes</a>\n'
        "  </div>\n"
        f'  <p style="margin:28px auto 0">Une question sur un terme, une définition à compléter ? '
        f'Écrivez-nous&nbsp;: <a href="mailto:{EMAIL}" data-cta="glossaire-final-email">{EMAIL}</a></p>\n'
        "</div></section>\n"
    )


# ------------------------------------------------------------------ données structurées
def jsonld(rubriques, iso, titre, description):
    url = f"{SITE}/{CHEMIN}"
    ensemble = f"{url}#glossaire"
    termes = []
    for r in rubriques:
        for terme, definition, pratique, a in r["termes"]:
            nom = brut(terme)
            d = {
                "@type": "DefinedTerm",
                "@id": f"{url}#{a}",
                "name": nom,
                "description": brut(definition),
                "url": f"{url}#{a}",
                "inDefinedTermSet": ensemble,
                "termCode": a,
            }
            m = re.match(r"(.+?)\s*\((.+)\)$", nom)
            if m:
                d["alternateName"] = [m.group(1).strip(), m.group(2).strip()]
            termes.append(d)
    org = {"@type": "Organization", "@id": f"{SITE}/#organisation", "name": "Metivance",
           "url": f"{SITE}/", "email": EMAIL}
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": url,
                "url": url,
                "name": titre,
                "description": description,
                "inLanguage": "fr-FR",
                "dateModified": iso,
                "isAccessibleForFree": True,
                "publisher": org,
                "mainEntity": {"@id": ensemble},
                "breadcrumb": {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Accueil", "item": f"{SITE}/"},
                        {"@type": "ListItem", "position": 2, "name": "Glossaire IA", "item": url},
                    ],
                },
            },
            {
                "@type": "DefinedTermSet",
                "@id": ensemble,
                "name": "Glossaire IA Metivance",
                "description": description,
                "url": url,
                "inLanguage": "fr-FR",
                "dateModified": iso,
                "isAccessibleForFree": True,
                "publisher": org,
                "hasDefinedTerm": termes,
            },
        ],
    }


# ------------------------------------------------------------------ page
SCRIPT = r"""<script>
(function(){
  var q=document.getElementById("gl-q"), compte=document.getElementById("gl-compte");
  if(!q) return;
  var termes=[].slice.call(document.querySelectorAll(".gl-terme"));
  var rubriques=[].slice.call(document.querySelectorAll(".gl-rubrique"));
  var boutons=[].slice.call(document.querySelectorAll(".gl-filtres button"));
  var cta=document.querySelector(".gl-cta-milieu"), vide=document.getElementById("gl-vide");
  var norm=function(s){return s.normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase();};
  termes.forEach(function(t){t._txt=norm(t.getAttribute("data-texte"));});
  var filtre="";
  function appliquer(){
    var mots=norm(q.value.trim()).split(/\s+/).filter(Boolean), n=0;
    rubriques.forEach(function(r){
      var dansFiltre=!filtre||r.getAttribute("data-rubrique")===filtre, visibles=0;
      r.querySelectorAll(".gl-terme").forEach(function(t){
        var ok=dansFiltre&&mots.every(function(m){return t._txt.indexOf(m)>-1;});
        t.hidden=!ok; if(ok) visibles++;
      });
      r.hidden=visibles===0; n+=visibles;
    });
    var actif=mots.length>0||filtre!=="";
    if(cta) cta.hidden=actif;
    if(vide) vide.hidden=n>0;
    compte.textContent=n+(n>1?" termes":" terme")+(actif?" sur "+termes.length:"");
  }
  q.addEventListener("input",appliquer);
  boutons.forEach(function(b){
    b.addEventListener("click",function(){
      filtre=b.getAttribute("data-rubrique");
      boutons.forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});
      appliquer();
    });
  });
  /* Arrivée sur une ancre (#terme) : tout réafficher, puis signaler le terme. */
  function cibler(){
    var id=decodeURIComponent(location.hash.slice(1)), el=id&&document.getElementById(id);
    if(!el) return;
    if(el.hidden||(el.closest(".gl-rubrique")||{}).hidden){
      q.value=""; filtre=""; boutons.forEach(function(x,i){x.setAttribute("aria-pressed",i===0?"true":"false");});
      appliquer(); el.scrollIntoView();
    }
    if(el.classList.contains("gl-terme")){
      document.querySelectorAll(".gl-cible").forEach(function(x){x.classList.remove("gl-cible");});
      el.classList.add("gl-cible");
    }
  }
  window.addEventListener("hashchange",cibler); cibler();
  /* Copier le lien d'une définition (pour le partager pendant une formation). */
  document.addEventListener("click",function(e){
    var b=e.target.closest(".gl-copier"); if(!b) return;
    var url=location.href.split("#")[0]+"#"+b.getAttribute("data-ancre");
    var fini=function(){var t=b.textContent;b.textContent="Lien copié";setTimeout(function(){b.textContent=t;},1800);};
    if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(url).then(fini,function(){location.hash=b.getAttribute("data-ancre");});}
    else{history.replaceState(null,"",url);cibler();fini();}
  });
  appliquer();
})();
</script>"""


def tout():
    date, lecture, rubriques, sources = lire()
    ancres(rubriques)
    total = sum(len(r["termes"]) for r in rubriques)
    jour, iso = date_fr(date)
    titre = "Glossaire de l'IA en entreprise : les mots expliqués simplement"
    description = (f"{total} termes de l'IA expliqués en français simple, en neuf rubriques, avec un exemple concret pour chacun : "
                   "modèle, prompt, token, agent, connecteur, RGPD, AI Act. Accès libre, sans inscription.")

    extra = (
        f'  <p class="gl-maj">Mis à jour le <time datetime="{iso}">{jour}</time>'
        f" · {total} termes · Accès libre, sans inscription</p>\n"
    )
    corps = hero(
        "Les mots de l'IA, expliqués simplement.",
        "Le vocabulaire que vous croiserez en formation, en réunion ou dans les outils, quel que soit le fournisseur. "
        "Une définition courte, puis un usage concret.",
        fil=[(CHEMIN, "Glossaire IA")], baseline="Glossaire IA", extra=extra,
    )
    corps += (
        '<section class="section gl-lecture"><div class="wrap rail">\n'
        '  <div class="head"><h2>Comment lire ce glossaire</h2></div>\n'
        f"  <div>{bloc_lecture(lecture, rubriques)}</div>\n"
        "</div></section>\n"
    )
    # La barre de recherche reste collée en haut tant qu'on lit le glossaire, pas au-delà.
    corps += '<div class="gl-corps">\n' + outils(rubriques, total)
    for r in rubriques:
        corps += rubrique(r, sources if r["num"] == rubriques[-1]["num"] else "")
        if r["num"] == CTA_APRES:
            corps += cta_milieu()
    corps += (
        '<section class="section" id="gl-vide" hidden><div class="wrap">'
        "<p class=\"lead\">Aucun terme ne correspond à cette recherche. Essayez un autre mot, "
        f'ou écrivez-nous à <a href="mailto:{EMAIL}">{EMAIL}</a> pour proposer un terme.</p>'
        "</div></section>\n</div>\n"
    )
    corps += cta_final() + SCRIPT

    page(CHEMIN, titre, description, corps, sujet="Glossaire IA",
         jsonld=jsonld(rubriques, iso, titre, description))
