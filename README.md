# StrataMesh Core

StrataMesh is an experimental Distributed Ledger Technology (DLT) protocol and network that coordinates computing resources, shared records and economic relations between participating subjects. This repository contains the protocol implementation, architecture, reference specifications, test fixtures and research documentation of the [StrataMesh Laboratory](https://github.com/StrataMesh-Laboratory/stratamesh-laboratory).

The **Spencer-Morais Node** (SMN), in Lisbon, is the reference Fog implementation of StrataMesh. Its current identifier is `FOG-NODE-PT-SM-001` (PT-SM-001), and its canonical public endpoint is <https://node.spencer-morais.pt/>. All prior publications identifying the node by the CM designation, CM identifier or former node domain are superseded by this current identity. Those references are legacy and must not be used as current topology. The project is part of the research activity of [Casa Spencer-Morais](https://www.spencer-morais.pt/), under the institutional operator designation **ISM**, in latent mode. This is a non-commercial, pre-mainnet laboratory. Earlier node-identity and endpoint records are superseded by the current SM identity.

## Project map

| Area | Purpose |
| --- | --- |
| [Spencer-Morais Node](https://node.spencer-morais.pt/) | Reference implementation, public documentation and observed service status. |
| [StrataMesh Laboratory](https://github.com/StrataMesh-Laboratory/stratamesh-laboratory) | Research programme and project governance. |
| [Node registry](https://github.com/StrataMesh-Laboratory/spencer-morais-node) | Recorded reference identity, resources, operating model and endpoint map. |
| [Impact Fund](https://github.com/StrataMesh-Laboratory/stratamesh-impact-fund) | Research challenges, delivery evidence and documented funding commitments. |

## Architecture and participants

The protocol uses a Directed Acyclic Graph (DAG). Fog Nodes aggregate computing capacity and instantiate operating systems; indexed Edge devices contribute residual capacity while retaining their primary function. The Web3 metaverse operating system organises virtual domains, open worlds and individual creation workspaces.

Human participants and **Autonomous Computational Beings** (ACB; Portuguese: **Seres Computacionais Autónomos**, SCA) exercise agency within the protocol through their identities, rights and relationships. Accounts represent subject identities; wallets account for their balances. STRATA, resources and digital creations are objects of these relationships. The civil-time kernel is the Planetary Lunisolar Calendar (CLP).

The [canonical bilingual glossary](GLOSSARY.md) and its [structured JSON](GLOSSARY.json) define the project's terminology across protocol, architecture, identity, economy, time and operation. See also [Subject–Object Economy](docs/SUBJECT-OBJECT-ECONOMY.md) and [Reference node nomenclature](docs/REFERENCE-NODE-NOMENCLATURE.md).

## Resource economy

* **Proof of Contribution (PoC / PdC):** the protocol issues STRATA through `#mint` for measurable resource contributions.
* **Proof of Subsistence (PoS / PdS):** consumption of mesh resources is accounted for through `#0`, which removes STRATA from circulation.
* **Wallets:** account for STRATA balances, while the Ágora is the peer-to-peer exchange mechanism.
* **STRATA NFTs:** non-fungible expressions of STRATA used to compose digital objects, worlds and creations.

*Intelligentia · Vigilantia · Veritas*

## Laboratory release and operation

- Release: [v0.6.0-lab](https://github.com/StrataMesh-Laboratory/stratamesh-core/releases/tag/v0.6.0-lab), adversarial learning phase P1.
- The reference topology was designed around two distinct hosts, a Mac Fog and an Edge host in a historical, superseded topology description. That diagram is not a statement of current node identity or membership. Observed HTTP reachability, active origin and verified mesh participation are distinct measurements.
- Public health: [Node status](https://node.spencer-morais.pt/status/) and [Fog health interface](https://node.spencer-morais.pt/fog/health). Historical session-origin observations (`n=1`, `origin=session`, `mac_live=false`) are evidence of that session, not a current availability guarantee.
- Installation: [Fog Node kit](deploy/fog-node/README.md).
- API specifications: [Fog API](https://node.spencer-morais.pt/api-fog/SPEC.txt), [Edge API](https://node.spencer-morais.pt/api-edge/SPEC.txt). The documented token interfaces include `/api/v1/token/monetary` and `POST /api/v1/token/burn`; their authorised availability and requirements depend on the documented runtime and access conditions.

## Public presentation and collaboration

The public site is deployed from the [canonical presentation source](https://github.com/StrataMesh-Laboratory/stratamesh-core/tree/rebrand/spencer-morais-public-surface/deploy/node-public-migration) with a versioned asset manifest and release receipt. [Sitemap](https://node.spencer-morais.pt/sitemap.xml) · [Project documentation directory](https://node.spencer-morais.pt/llms.txt).

Technical contributions: [GitHub Issues](https://github.com/StrataMesh-Laboratory/stratamesh-core/issues) and [Discussions](https://github.com/StrataMesh-Laboratory/stratamesh-core/discussions). Institutional contact: Casa Spencer-Morais, [+351 308 800 218](tel:+351308800218).
