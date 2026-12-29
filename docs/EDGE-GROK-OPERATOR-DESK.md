# EDGE-GROK operator desk — laboratory interface record

Canonical public surface: <https://node.spencer-morais.pt/edge/>. The previous Worker implementation is retained in source; protected desk operations require authorised end-to-end verification.
Version: `1.5.0-operator-desk`
Lab only. grok@ is a Fog **user** / `external_assistant`, not SCA.

## Source of truth

- Live script: Cloudflare Worker `stratamesh-edge-grok` (`workers/stratamesh-edge-grok.js`)
- **Not live:** `workers/stratamesh-edge.js` (synthetic IoT hub / invented child edges). Do not revive those stubs.

## Public (unauthenticated)

`/` `/health` `/status` `/mesh` `/mesh/activate` `/ping-fog` `/openapi.json` `/llms.txt` `/.well-known/agent-catalog.json`

## Operator (Fog Bearer)

Auth: `GET https://stratamesh-auth.stratamesh.workers.dev/me` with `Authorization: Bearer`.
Allow `secret` or `top_secret`, including admin, SECRET staff, `external_assistant`, grok@.

- `GET /ops` HTML dash
- `GET /internal/v1/identity` `kind=user`, not SCA
- `GET /internal/v1/posture` live probes
- `GET /internal/v1/automations` desk catalog
- `GET /internal/v1/torch` gates + capability

CORS for `/ops` and `/internal/*`: `https://node.spencer-morais.pt` and `https://node.spencer-morais.pt/edge`.

## Automations (desk_owned)

Runner: STRATAGROK desk. **No Worker crons**. Not internalized until Orchestrator `SCA-ORCH-CMN-001` + AIOps team are shown able to fulfill (handler + replay). grok@ is not an SCA.

| Routine | Cron (Europe/Lisbon) |
|---|---|
| Night Diagnostic FOG | `0 23 * * *` |
| StrataMesh 24h Dev Cycle | `0 9 * * *` |
| Former forum ops pulse | Historical `0 18 * * *` schedule, archive only; no current forum write authorised |
| Watchdog P0 Mesh Escalate | `0 0-8 * * *` |
| x.ai grok@ reset retry | `19 21 * * *` |

Current public technical discussion: [Core Discussions](https://github.com/StrataMesh-Laboratory/stratamesh-core/discussions) and [Core Issues](https://github.com/StrataMesh-Laboratory/stratamesh-core/issues); public status: <https://node.spencer-morais.pt/status/>. The previous forum pulse is an archive, not a live publishing or registration mandate. Existing automation schedules are not changed by this documentation.

## Nested SSL

The retired multi-label hostname had a TLS limitation. Do not treat it as a current service or recreate it. Canonical integration API: <https://node.spencer-morais.pt/api-edge/> (public GET only; protected operations pending).
