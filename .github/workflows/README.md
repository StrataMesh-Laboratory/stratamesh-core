# Workflows

Canonical map: [`docs/EDGE-GROK-ACTIONS-PACKAGE.md`](../../docs/EDGE-GROK-ACTIONS-PACKAGE.md).

Earlier execution split: Actions performs labour; Grok handled git/live and previous forum publication. Former forum drafts are archive-only; public technical discussion is [Core Discussions](https://github.com/StrataMesh-Laboratory/stratamesh-core/discussions), issues are [Core Issues](https://github.com/StrataMesh-Laboratory/stratamesh-core/issues). This notice does not change any workflow definition or schedule.

v0.5.1-lab metabol: STASIS/HOLD = burn-rate pace (never freeze Workers, never `env STASIS=1`, never 503 login because `decide()` is STASIS). The lab target is Adversarial P1 with two independent participants (Fog + EDGE). A session-only or unavailable observation does not demonstrate current mesh operation. Hold HTML on academy/aiops/fund/edge is `outdated-aliases`, not a wrangler-deploy success. Tailscale is phased out — do not fail the lab if it is down; prefer local hops `:8788`/`:8790`. No new GH cron that hits CF Workers. No 6th CF cron. Never `workers.dev`. Never auth Worker PUT from Actions.

| Workflow | Role |
|---|---|
| `desk-tick.yml` | 6 Lisbon slots · `/health` + honesty · **artifact `desk-tick`** |
| `desk-prepare.yml` | Q-gate + drift + historical t/20 **draft** (archive-only; no publication) · **artifact `desk-prepare`** |
| `desk-publish.yml` | alias of prepare — **no PUT** |
| `dev-labor.yml` | compile + metabolism + dry tick + no workers.dev in YAML |
| `gitlive-drift.yml` | live SHA vs git (`ops/config/worker-allow.json`) |
| `worker-inventory.yml` | fail if cron > 5 |
| `secrets-guard.yml` | Scan active PRs and all main pushes; historical closed-PR edits do not replay obsolete code |
| `release-lab.yml` | dispatch GitHub prerelease |
| `mesh-health.yml` | Pass only with observed n≥2 or verified mesh membership; unknown/unavailable remains unverified |
| `metabolic-stasis.yml` | GraphQL remaining sample + pace only (never Worker freeze) |
| `edge-uptime.yml` | Canonical EDGE health, stable registered service identity; hold HTML is FAIL |
| `desk-collegium.yml` | Validate active capacity (parked referrals remain visible), read-only Actions observations and lab snapshot |
| `outdated-aliases.yml` | Read-only canonical public route verification; no automatic stale Pages deployment or broad legacy ledger writes |
| `live-from-git.yml` | Legacy ledger writes only for explicit full publication or exact mapped changes; empty plans cause no writes |
| `origin-align.yml` | Private archive publication requires an independently configured and verified institutional ingress |
| `fog-tailnet-health.yml` | observe-only; Tailscale down ≠ lab fail |
| `gha-fail-watch.yml` | failed-run log + #123 notify (no re-run) |
| `apply-and-merge-pr.yml` | inspect / optional squash; **refuses protocol/consensus/crypto/auth** |
| `auto-create-pr.yml` | **removed from git** — disable leftover Actions workflow; never force-merge protocol |

`universal-contribution-audit.yml` `approve_and_merge` is maintainer dispatch; must not be used to force-merge protocol. Optional desk notification requires an explicitly configured institutional endpoint and a genuine task receipt. The canonical public Node is [node.spencer-morais.pt](https://node.spencer-morais.pt/), published from its asset release; the old ledger is not the public entry-point authority.

Probes: [`ops/config/health-probes.json`](../../ops/config/health-probes.json).  
Allow-list: [`ops/config/worker-allow.json`](../../ops/config/worker-allow.json).

Never `workers.dev`. Never a 6th CF cron. Never `/status` on the status Worker from CI.
