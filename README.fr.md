# LoMo

[English](README.md) · **Français**

**Un cours de chaîne logistique : les étudiants conçoivent un réseau logistique européen, le simulent, puis le refont avec les options de l'Internet physique et mesurent l'écart.** Il tourne sur HITeC, la plateforme pédagogique de réalité virtuelle multijoueur de l'école, et se joue ensemble sur ordinateur, téléphone ou casque Meta Quest.

> Dépôt vitrine. Le code, les scénarios et le contenu du cours sont privés ; rien ici ne s'installe ni ne s'exécute.

![La carte du réseau de départ, un centre de traitement ouvert à Madrid, un calcul de 150 jours et ses quatre résultats, puis le passage au transport hyperconnecté vu sur un téléphone (légendes en anglais)](docs/demo.webp)

*Aperçu animé de la version web : interface en français, légendes en anglais. Comptes de démonstration et scénario de test.*

<details><summary>Aperçu en version française</summary>

![La carte du réseau de départ, un centre de traitement ouvert à Madrid, un calcul de 150 jours et ses quatre résultats, puis le passage au transport hyperconnecté vu sur un téléphone](docs/demo.fr.webp)

</details>

## Pourquoi

L'Internet physique propose que les entreprises partagent entrepôts, usines et transporteurs au lieu que chacune possède les siens. L'idée reste abstraite tant que les étudiants ne la voient pas changer les coûts, les délais et le carbone d'un réseau qu'ils ont construit eux-mêmes. LoMo a été conçu pour un module de master d'une école d'ingénieurs.

## Déroulé d'une séance

- **Salle.** Le professeur ouvre une salle et charge un scénario : fournisseurs, une usine, un centre de distribution, des clients dans toute l'Europe, une année en trois saisons.
- **Postes.** Chaque étudiant prend une installation. Un changement fait sur n'importe quel appareil s'affiche chez tous.
- **Décisions.** Les étudiants ouvrent des centres de traitement sur la carte (taille S, M ou L), puis règlent étagères, camions et lignes de production saison par saison. Une liste bloque le calcul tant qu'il manque quelque chose.
- **Simulation.** Le professeur lance 150 jours de livraisons. Les résultats tiennent en quatre familles (efficience, carbone, service, coût), puis installation par installation.
- **Cinq réglages.** Le réseau de base, puis quatre réglages de l'Internet physique : transport hyperconnecté, centres de distribution et de traitement ouverts, fabrication distribuée, usines ouvertes. Chacun est comparé au réseau de base.

![Résultats d'un calcul sur le scénario de test : efficience 20,1 %, carbone 2 404 593 kg, qualité de service 96,2 %, coût total 10 441 934 €](docs/results.webp)

*Écran des résultats après un calcul de 150 jours sur le scénario de test (image extraite de l'aperçu). Les valeurs viennent de données de test, pas d'un cours.*

![Le poste LoMo vu dans l'application Unity du casque](docs/vr.webp)

*Le même cours dans le casque Meta Quest.*

## Architecture

![Architecture de LoMo (en anglais) : les navigateurs passent par le site HITeC, les casques par un moteur de salle en Netcode ; le moteur de salle envoie le réseau au service d'indicateurs, qui fait simuler les livraisons par le moteur de simulation](docs/architecture.svg)

<details><summary>Diagramme en français</summary>

![Architecture de LoMo : les navigateurs passent par le site HITeC, les casques par un moteur de salle en Netcode ; le moteur de salle envoie le réseau au service d'indicateurs, qui fait simuler les livraisons par le moteur de simulation](docs/architecture.fr.svg)

</details>

- **Clients :** navigateur web (PC ou téléphone) et application Unity HITeC sur Meta Quest.
- **Moteur de salle :** Unity, une instance par salle, synchronisée avec le web par Netcode for GameObjects et WebSocket.
- **Service d'indicateurs :** Node.js et TypeScript, une trentaine d'indicateurs (finance, service, stock, carbone).
- **Moteur de simulation :** Python, FastAPI, Redis.
- **Hébergement :** Docker et nginx sur un serveur de l'école, réseau de l'école seulement.

## État

- **Juin 2026.** Première version utilisée en cours. Une partie du groupe a refusé le casque : le cours a été refait d'abord pour le web, casque en option.
- **Octobre 2026.** Refait dans HITeC, web et casque dans la même salle.
- **Depuis le 1er novembre 2026.** En pause, pas en production. L'instance de test du serveur de l'école est arrêtée.

## Limites

- La recette finale de la version d'octobre n'a pas été faite.
- Conçu pour une école et un module.
- Le code est privé : ce dépôt ne fait que documenter le projet.

---

**Anthony Hunt** · [Fiche du projet](https://ingevision.cloud/?p=lomo) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

© 2026 Anthony Hunt. Textes et images : tous droits réservés ; le code n'est pas publié.
