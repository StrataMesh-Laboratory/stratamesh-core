
## Who this is for

We are **not** recruiting “generic crypto developers.”

If you already contribute upstream to **libp2p, KubeEdge, Golem, Akash, IPFS, IOTA, Kubernetes, LangGraph/AG2, EdgeX, Akri, Godot/Bevy** (or similar), there is likely a **track** where your existing expertise maps onto a StrataMesh problem — networking, edge, compute economics, agents, worlds, or identity.

- Outreach map: [`docs/COMMUNITY-OUTREACH-MAP.md`](docs/COMMUNITY-OUTREACH-MAP.md)
- Tracks: [`docs/CONTRIBUTOR-TRACKS.md`](docs/CONTRIBUTOR-TRACKS.md)
- Wanted problems: [`docs/WANTED.md
- Why you fit: [`docs/WHY-YOUR-EXPERTISE-MATTERS.md`](docs/WHY-YOUR-EXPERTISE-MATTERS.md)
- Outreach playbook: [`docs/OUTREACH-PLAYBOOK.md`](docs/OUTREACH-PLAYBOOK.md)`](docs/WANTED.md)
- Research challenges (no payment or grant offer): [node.spencer-morais.pt/fund/challenges](https://node.spencer-morais.pt/fund/challenges)
- Funding arrangements remain separately verified; no institutional payment offer is made on this page.

Use issue template **Track contribution** and label `track:*`.

# Contributing to StrataMesh Laboratory

**Open contribution is welcome.** Canonical code lives under [`StrataMesh-Laboratory`](https://github.com/StrataMesh-Laboratory).

`@amcmorais` is **one contributor** (and organisation administrator; not a legal or commercial operator). Reviews and merges are organisation work, not a personal mainline.

## Where to contribute

| Repository | Focus |
|------------|--------|
| [stratamesh-core](https://github.com/StrataMesh-Laboratory/stratamesh-core) | Protocol core, workers, DAG, tip selection, docs |
| [stratamesh-laboratory](https://github.com/StrataMesh-Laboratory/stratamesh-laboratory) | Charter, posture, research ladder |
| [spencer-morais-node](https://github.com/StrataMesh-Laboratory/spencer-morais-node) | Reference Fog node registry |
| [stratamesh-impact-fund](https://github.com/StrataMesh-Laboratory/stratamesh-impact-fund) | Contribution evidence · research challenges · funding subject to separately verified arrangements |

**Do not** use [`amcmorais/stratamesh-core`](https://github.com/amcmorais/stratamesh-core) — it is **archived** (outdated personal path).

## How (fork → PR)

1. Fork the target repo under your account.
2. Branch from `main` (`feat/…`, `fix/…`, `docs/…`).
3. Open a Pull Request against `StrataMesh-Laboratory/<repo>:main`.
4. Fill the PR template; link issues / impact challenges when relevant.
5. Keep changes reviewable; add tests for behavioural core changes.

Issues and [Impact challenges](https://node.spencer-morais.pt/fund/challenges) (`impact-challenge` label) are first-class entry points. Funded work uses the same PR path with metrics on the issue.

## Lab honesty

This is **lab / not mainnet**. Do not claim production finality, aBFT, or live PQ. See the public roadmap in `stratamesh-core`.

## Licence

Unless noted otherwise, contributions are under the repository’s licence (MIT on core).

## Conduct

Be precise, technical, and respectful. No harassment. Security-sensitive reports: use private vulnerability reporting on GitHub where available, or request a private disclosure channel via Casa Spencer-Morais: [+351 308 800 218](tel:+351308800218); do not post exploit details publicly.


## Core-specific

See also `docs/ROADMAP-PUBLIC-v0.3.md`. Tip-selection and validation changes need tests (`src/`).

CI (`.github/workflows/protocol-invariants.yml`) runs, on push/PR touching `src/` or the wire/threat docs:

- `python3 src/test_tip_selection.py`
- `python3 src/test_economic_invariants.py` (WIRE I1–I6 miniature `LabLedger` + DAG replay)
- `python3 src/protocol_benchmark.py --nodes 4 --rounds 12 --seed 42`

That workflow does **not** hit Workers or public URLs (see `mesh-health.yml` for daily surface probes). Passing it is lab in-process evidence, not multi-host gossip or mainnet.

Process-level gossip (`.github/workflows/process-gossip.yml`) runs `python3 src/test_process_gossip.py` on push/PR touching `src/` or that workflow: three OS processes, kill-one, SQLite restart catch-up. It does **not** hit Workers or public URLs (see `mesh-health.yml`). Passing it is **one-host process evidence**, not multi-machine mesh, mainnet, or aBFT.
