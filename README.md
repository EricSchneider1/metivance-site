# Metivance : site

Site Metivance (solutions IA sécurisées pour têtes de réseau). Publié par GitHub Pages depuis la branche `main`.

Ce dossier est une copie de `Site web Claude/site-v3/public`, généré par `python site-v3/outils/build.py`.
Pour publier une mise à jour : régénérer le site, puis `bash metivance-site/publier.sh "message"`. Bascule vers metivance.fr : voir `MISE-EN-LIGNE-metivance.fr.md`.

La landing de la demi-journée CODIR est dans `demi-journee-codir/` (source : `Site web Claude/landing-demi-journee-codir`).

## Version 4 (5 décembre 2026)

La V4 est générée directement dans ce dépôt par `python3 _outils/v4/build.py` (sans dépendance). Les textes des pages nouvelles sont dans `_outils/v4/pages_*.py`, la navigation et les composants dans `_outils/v4/gabarit.py`. Le script est relançable : il régénère les pages V4 et remet à jour la navigation des pages conservées (fonctions, phares, glossaire, pages légales, autodiagnostic).

Attention : `publier.sh` recopie l'ancien générateur `site-v3` et effacerait la V4. Ne pas l'utiliser tant que les deux n'ont pas été réconciliés.

Deux pages sont préparées mais non publiées (noindex, aucun lien) : `/securite/technique/` et `/questions/questions-a-poser-prestataire-ia/`. Passer `PUBLIER_TECHNIQUE = True` dans `gabarit.py` une fois les réponses techniques intégrées.
