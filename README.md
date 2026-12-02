# LoMo

**English** · [Français](README.fr.md)

**A supply chain course: students design a European logistics network, simulate it, then rebuild it with Physical Internet options and measure the gap.** It runs on HITeC, the school's multiplayer VR teaching platform, and is played together on a computer, a phone or a Meta Quest headset.

> Showcase repository. The code, scenarios and course content are private; nothing here can be installed or run.

![The map of the starting network, a fulfilment centre opened in Madrid, a 150-day run and its four results, then the switch to hyperconnected transport seen on a phone](docs/demo.webp)

*Animated preview of the web version: French interface, English captions. Demo accounts and a test scenario.*

<details><summary>French version of the preview</summary>

![La carte du réseau de départ, un centre de traitement ouvert à Madrid, un calcul de 150 jours et ses quatre résultats, puis le passage au transport hyperconnecté vu sur un téléphone](docs/demo.fr.webp)

</details>

## Why

The Physical Internet proposes that companies share warehouses, factories and carriers instead of each owning its own. The idea stays abstract until students see it change costs, lead times and carbon on a network they built themselves. LoMo was made for a master's module in an engineering school.

## How a session runs

- **Room.** The teacher opens a room and loads a scenario: suppliers, a factory, a distribution centre, customers across Europe, a year in three seasons.
- **Seats.** Each student takes one facility. A change made on any device shows up for everyone.
- **Decisions.** Students open fulfilment centres on the map (size S, M or L), then set shelves, trucks and production lines season by season. A checklist blocks the run until nothing is missing.
- **Simulation.** The teacher runs 150 days of deliveries. Results come in four families (efficiency, carbon, service, cost), then facility by facility.
- **Five settings.** The baseline, then four Physical Internet settings: hyperconnected transport, open distribution and fulfilment centres, distributed manufacturing, open factories. Each one is compared with the baseline.

![Results of one run on the test scenario: efficiency 20.1 %, carbon 2,404,593 kg, service quality 96.2 %, total cost 10,441,934 €](docs/results.webp)

*Results screen after one 150-day run of the test scenario (frame from the preview above). The values come from test data, not from a class.*

![The LoMo station seen in the Unity headset app](docs/vr.webp)

*The same course in the Meta Quest headset (capture with a French title).*

## Architecture

![LoMo architecture: browsers go to the HITeC site, headsets to a room engine over Netcode; the room engine sends the network to the indicator service, which has the simulation engine run the deliveries](docs/architecture.svg)

<details><summary>French version of the diagram</summary>

![Architecture de LoMo : les navigateurs passent par le site HITeC, les casques par un moteur de salle en Netcode ; le moteur de salle envoie le réseau au service d'indicateurs, qui fait simuler les livraisons par le moteur de simulation](docs/architecture.fr.svg)

</details>

- **Clients:** web browser (PC or phone) and the HITeC Unity app on Meta Quest.
- **Room engine:** Unity, one instance per room, synced with the web over Netcode for GameObjects and WebSocket.
- **Indicator service:** Node.js and TypeScript, about thirty indicators (finance, service, stock, carbon).
- **Simulation engine:** Python, FastAPI, Redis.
- **Hosting:** Docker and nginx on a school server, school network only.

## Status

- **June 2026.** First version used in class. Part of the group turned down the headset, so the course was rebuilt web first, headset optional.
- **October 2026.** Rebuilt inside HITeC, web and headset in the same room.
- **Since 1 November 2026.** On hold, not in production. The test instance on the school server is stopped.

## Limits

- The final acceptance test of the October version has not been run.
- Built for one school and one module.
- The code is private: this repository only documents the project.

---

**Anthony Hunt** · [Project page](https://ingevision.cloud/en/?p=lomo) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

© 2026 Anthony Hunt. Text and images all rights reserved; the code is not published.
