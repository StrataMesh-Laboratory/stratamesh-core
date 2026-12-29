# EDGE-GROK Actions package

The former forum publication portion is historical only. Current technical discussion is [Core Discussions](https://github.com/StrataMesh-Laboratory/stratamesh-core/discussions) and issues are [Core Issues](https://github.com/StrataMesh-Laboratory/stratamesh-core/issues). Existing workflow definitions and schedules are unchanged; no former forum post is authorised by this document.

**Purpose:** all *laborious* desk/dev automation runs on **public GitHub-hosted Linux** (net **$0**). Earlier execution split assigned git/live and legacy forum publishing to Grok; the forum route is no longer a current public channel.

```bash
# Grok only (Q-gated). Actions never runs this:
python3 ops/bin/desk-execute.py --from-pack artifacts/PUBLISH-PACK.json
```

Locked: no `workers.dev`, no 6th CF cron, no wrangler **deploy** from GHA, probe **`/health`** not status-worker **`/status`**, lab `n=2` / `mesh_member=true` / `f_max=0` until n≥3.

## Split of labour

```mermaid
flowchart LR
  subgraph gha [GitHub Actions — labor]
    Tick[desk-tick x6]
    Prep[desk-prepare]
    Dev[dev-labor / protocol / gossip]
    Drift[gitlive-drift]
    Inv[worker-inventory]
  end
  subgraph grok [Grok — execute]
    Ex["desk-execute.py --from-pack"]
    Git[Git Data commit]
    Live[CF PUT /content]
    Disc[Historical forum draft; do not post]
  end
  Tick -->|artifact desk-tick| Prep
  Drift --> Prep
  Prep -->|artifact PUBLISH-PACK| Ex
  Ex --> Git
  Ex --> Live
  Ex --> Disc
```

| Actions (labor, $0 runners) | Grok (execute) |
|---|---|
| `/health` canary + Fog honesty | `commit_files` Git Data API |
| GraphQL remaining + circuit | CF `PUT /scripts/{id}/content` |
| live SHA vs git drift | GitHub evidence; historical forum reply no longer a current channel |
| 5-cron inventory | Fog + cloudflared process |
| protocol / process-gossip / metabolism tests | Judgment, P0 narrative |
| secrets-guard on PRs | SuperGrok chat |
| Archive-only forum draft + execute recipe on #52 (do not publish forum draft) | |
| origin-archive tarball | |

`desk-publish` from Actions is **prepare only**. If `GITHUB_ACTIONS` is set, `desk-execute.py` exits 2.

Hourly Grok `#52` *observe* retires after 48h green ticks. Grok *execute* stays one command at Lisbon peaks.

`#52` comments are **deduped** (same drift signature within 6h; tick FAIL within 3h).

## Cadence (UTC = WEST−1 in August)

| UTC cron | Lisbon | Actions | Grok |
|---|---|---|---|
| `0 3 * * *` | 04:00 | tick + prepare | — |
| `0 8 * * *` | 09:00 | tick + prepare | execute if pack says ALLOW+drift |
| `0 11 * * *` | 12:00 | tick + prepare | — |
| `0 17 * * *` | 18:00 | tick + prepare + t/20 **draft** | `desk-execute --from-pack` |
| `0 20 * * *` | 21:00 | tick + prepare | — |
| `0 22 * * *` | 23:00 | tick + prepare | execute if needed |
| `0 9 * * *` | 10:00 | mesh-health = desk-tick | — |
| `25 */6` | — | gitlive-drift | — |

Prepare crons are `5 3,8,11,17,20,22` (five minutes after tick).

## Config (single source)

| File | Used by |
|---|---|
| [`ops/config/health-probes.json`](../ops/config/health-probes.json) | desk-tick, mesh-health |
| [`ops/config/worker-allow.json`](../ops/config/worker-allow.json) | desk-execute, gitlive-drift |

## Workflows

| File | Role |
|---|---|
| `desk-tick.yml` | observe + artifact |
| `desk-prepare.yml` | pack + draft + #52 hint if drift and Q-gate ALLOW |
| `desk-publish.yml` | **alias** → prepare (no PUT) |
| `dev-labor.yml` | compile + metabolism + dry tick + no workers.dev YAML |
| `gitlive-drift.yml` | hashes |
| `worker-inventory.yml` | cron cap 5 |
| `secrets-guard.yml` | PR leak scan |
| `release-lab.yml` | dispatch GitHub prerelease (tag only; former forum path historical) |
| `mesh-health.yml` | reusable desk-tick |
| `wrangler-action-hold.yml` | `--version` only |
| `gha-fail-watch.yml` | failed Actions log + #52 notify; Grok fixes |

## Grok execute

```bash
gh run download <run_id> -n desk-prepare
python3 ops/bin/desk-execute.py --from-pack artifacts/PUBLISH-PACK.json
python3 ops/bin/desk-execute.py --live --scripts stratamesh-token,stratamesh-gossip
```

Q-gate: live GraphQL remaining known, `hour_spent < 1.25× hourly_cap`, remaining ≥ 500. Fail closed. Allow-list from `worker-allow.json` only.

Former forum drafts remain historical records only; do not post them or request new forum authentication.

## Secrets

| Name | Where | Used by |
|---|---|---|
| `GOD_API` / `CLOUDFLARE_EMAIL` | Actions **and** Grok `/tmp` | tick/prepare GraphQL+GET content; Grok PUT |
| `GH_PAT` | Grok `/tmp/gh_pat` only | Git Data execute |
| Historical forum credential | Previous private configuration | Not a current public publishing mandate |

Do not put SuperGrok, DeoMail, Dropbox, or Reddit in Actions.

## Honesty

Fog `/health` via tunnel (not Worker 100k): `n=2` `mesh_member===true` `f_max=0`. CI never hits status-worker `/status` (17 bindings). Never `workers.dev`. Browser `/` is destyle; roster is JSON.
