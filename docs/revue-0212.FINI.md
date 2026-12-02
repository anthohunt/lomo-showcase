# Revue du 2 décembre 2026 : lomo-showcase, terminé

- Branche : https://github.com/anthohunt/lomo-showcase/tree/revue-0212
- CI verte (pytest sur les README) : https://github.com/anthohunt/lomo-showcase/actions/runs/46907604261
- Audit : [docs/audit-0212.md](audit-0212.md) (40 critiques : 8 hautes, 20 moyennes, 12 basses). Les identifiants Drive et l'adresse de l'école ont été retirés du rapport avant commit.
- Rien n'a été fusionné dans `main` ; aucun réglage GitHub ni service en ligne n'a été touché.

## Ce qui a été fait sur `revue-0212`

1. `tests/test_readme.py` + `.github/workflows/checks.yml` : liens locaux valides, liens en HTTPS, même structure de titres et mêmes images en EN et FR, liens croisés EN/FR, aucun e-mail, IP, chemin local ni secret dans les fichiers suivis (13 tests).
2. `.claude/settings.json` n'est plus suivi (`bypassPermissions` et identité git imposée) ; `.gitignore` ajouté. Le fichier reste sur ta machine de session ; pour le retrouver : `git show dbd913c:.claude/settings.json`.
3. Vrais visuels dans `docs/` : `demo.webp`, `demo.fr.webp`, `architecture*.svg` repris de `refonte` (fichiers seuls, pas son historique) ; `vr.webp` = https://ingevision.cloud/img/lomo.webp ; `results.webp` = image 82 de `demo.webp` (écran des résultats du scénario de test).
4. README.md et README.fr.md réécrits : titre d'abord, aperçu animé, pourquoi, déroulé, écran des résultats, capture casque, schéma + pile, état daté, limites, pied d'auteur et mention de droits.

## Critiques de l'audit

| # | Gravité | Statut |
|---|---|---|
| C1 téléphone absent du README | Moyenne | fait |
| C2 HITeC non expliqué | Moyenne | fait (« la plateforme pédagogique VR multijoueur de l'école ») ; à valider par Anthony si HITeC peut être nommé (voir C27) |
| C3 topics trop pauvres | Basse | à valider par Anthony (topics proposés plus bas) |
| C4 URL canonique `/en/?p=lomo` | Basse | fait dans README.md (testée 200) ; champ homepage : à valider par Anthony |
| C5 aucune image | Haute | fait |
| C6 pas de démo, vidéo « en tournage » | Haute | en partie : phrase périmée retirée, aperçu animé en tête ; vidéo complète non liée, à valider par Anthony (hébergement, voir gestes) |
| C7 rôle d'Anthony absent | Haute | à valider par Anthony : je ne peux pas l'écrire sans source (proposition plus bas) |
| C8 ordre de lecture | Moyenne | fait (titre en premier, auteur en pied) |
| C9 « What is public » redondant | Moyenne | fait (une seule mention, en encadré) |
| C10 pas d'architecture | Moyenne | fait |
| C11 jargon interne | Moyenne | fait (build campaign, independent judge, fallback page retirés) |
| C12 nom LoMo non expliqué | Moyenne | non fait : la signification du nom n'est écrite nulle part ; sous-titre descriptif en gras ajouté. À compléter par Anthony |
| C13 aucun résultat chiffré | Moyenne | en partie : capture réelle des résultats, signalée comme données de test ; nombre d'étudiants et retours du cours : à fournir par Anthony |
| C14 chiffres invérifiables | Moyenne | fait (84 tests, 15 étapes, 9/10, 149 villes retirés) |
| C15 statut contradictoire | Moyenne | fait (statut daté) |
| C16 pas de limites | Basse | fait |
| C17 bugs exposés sans leçon | Basse | fait (retirés) |
| C18 anglais calqué | Basse | fait (texte repris et relu) |
| C19 pas de licence | Basse | fait (mention « all rights reserved ») |
| C20 « validated by an independent judge » | Haute | fait (« final acceptance test not run » dans Limites) |
| C21 Traefik vs nginx | Moyenne | fait (pile alignée sur le schéma : nginx, FastAPI, Redis) ; à confirmer par Anthony contre le docker-compose réel |
| C22 `refonte` jamais fusionnée | Haute | à valider par Anthony : `revue-0212` reprend et dépasse `refonte` ; geste de fusion plus bas |
| C23 « part of the group » vs « the students » | Moyenne | fait avec la formulation de `main` (« une partie du groupe ») ; à confirmer par Anthony |
| C24 `.claude/settings.json` public | Haute | fait sur `revue-0212` (le commit `dbd913c` reste dans l'historique de la branche ; disparaît si la fusion est faite en squash) |
| C25 identité git imposée | Moyenne | fait (même fichier) |
| C26 liens Drive dans l'historique de `refonte` | Haute | à valider par Anthony : couper le partage public des deux fichiers Drive, puis supprimer la branche `refonte` |
| C27 adresse de l'école dans les commits de `refonte` | Moyenne | à valider par Anthony : supprimer `refonte` après la fusion ; mes commits utilisent l'adresse ingevision.cloud |
| C28 trois identités d'auteur | Basse | non fait : un `.mailmap` publierait les trois adresses ; disparaît en pratique avec le squash et la suppression de `refonte` |
| C29 branche de revue publique | Moyenne | à valider par Anthony : supprimer `revue-0212` après fusion |
| C30 messages de commit FR/EN | Basse | fait pour les nouveaux commits (anglais) ; historique de `main` non réécrit (règle) |
| C31 historique lourd (GIF) | Basse | à valider par Anthony : le GIF n'est que dans `refonte` ; disparaît en supprimant la branche |
| C32 aucune release | Basse | à valider par Anthony (releases proposées plus bas) |
| C33 aucune CI | Moyenne | fait (pytest ; pas de vérification des liens externes, LinkedIn et GitHub bloquent les robots) |
| C34 pas de contact | Basse | fait (pied avec fiche projet, LinkedIn, GitHub) |
| C35 fiche en ligne = ancien README | Haute | à valider par Anthony : republier la fiche depuis le nouveau README |
| C36 fiche sans capture réelle | Moyenne | à valider par Anthony (geste plus bas) |
| C37 « En VR » incrusté en français | Basse | fait (légende en anglais, image utilisée telle quelle) |
| C38 pas d'image en tête | Moyenne | fait |
| C39 fonctions non illustrées | Moyenne | fait (résultats + casque sous « How a session runs ») |
| C40 trame incomplète | Moyenne | fait (pourquoi, démo, déroulé, architecture, état, limites, contact, droits) ; « My role » : voir C7 |

## Réglages GitHub proposés (à faire par Anthony, Settings → General / About)

- Description : `Supply chain course: students design a European network, simulate it, then rebuild it with Physical Internet options and compare. Web, phone or Meta Quest.`
- Site : `https://ingevision.cloud/en/?p=lomo`
- Topics : `supply-chain`, `physical-internet`, `logistics`, `simulation`, `education`, `serious-game`, `unity`, `meta-quest`, `virtual-reality`, `multiplayer`, `showcase`

## Gestes à valider par Anthony

1. Relire `revue-0212`, puis fusionner dans `main` en **squash** (une PR `revue-0212` → `main`, « Squash and merge »), en retirant avant fusion `docs/audit-0212.md` et ce fichier si tu ne veux pas les publier sur `main`.
2. Google Drive : passer les deux vidéos LoMo en « Accès restreint » (C26).
3. Supprimer les branches `refonte` puis `revue-0212` après fusion (C22, C27, C29, C31).
4. Vidéo complète (2 min 17) : la joindre à une release GitHub `v2-2026-10` ou la publier sous `ingevision.cloud/videos/`, puis rendre l'aperçu du README cliquable vers elle (C6).
5. Releases proposées : `v1-2026-06` « First version used in class » et `v2-2026-10` « Rebuilt inside HITeC, web and headset » (C32).
6. Fiche ingevision.cloud : régénérer le texte LoMo depuis le nouveau README et afficher `/img/lomo.webp` et l'aperçu `demo.webp` (C35, C36).
7. Section « My role » à écrire (C7). Proposition à corriger : « I designed and built LoMo alone / with … : web pages, Unity room engine, indicator service, simulation engine, deployment. » Je ne l'ai pas publiée faute de source.
8. Confirmer : HITeC nommable (C2, C27), formulation du refus du casque (C23), nginx plutôt que Traefik (C21), signification du nom LoMo (C12), nombre d'étudiants du cours de juin (C13).
