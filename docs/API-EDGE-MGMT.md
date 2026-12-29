# api.edge — integration management API

**Laboratory automation edge:** `EDGE-GROK-CMN-001` · external assistant (underlying registration unchanged) · **lab only**

## Canonical public surface

<https://node.spencer-morais.pt/api-edge/> — public GET only, verified 29 December 2026. Do not call the retired domain or workers.dev. Registration, deletion, wizard mutations, per-integration lookup, personal VA and desk remain pending authorized migration. The full upstream operation definitions remain in the canonical [OpenAPI document](https://node.spencer-morais.pt/api-edge/openapi.json), including the explicit pending extension.

| Method | Path | Canonical status |
|--------|------|------------------|
| GET | `/health`, `/v1/meta`, `/v1/catalog` | Public read |
| GET | `/v1/integrations` | Public registry read |
| GET | `/openapi.json`, `/llms.txt`, `/SPEC.txt` | Public documentation |
| GET | `/v1/mesh` | Observed upstream health, not readiness |
| POST | `/v1/integrations` | Pending canonical registration |
| GET/DELETE | `/v1/integrations/{id}` | Pending |
| GET/POST | `/v1/wizard/*` | Pending |

## Historical POST body (register — pending)

```json
{
  "id": "contrib-example-01",
  "name": "My contributor edge",
  "type": "contributor_edge",
  "node_id": "EDGE-CONTRIB-…",
  "health_url": "https://…/health",
  "agent_product": "claude|chatgpt|gemini|…",
  "notes": "optional"
}
```

Rejected fields matching `secret|password|private_key|api_key|token` (except documentation hints).

## Policy

- Public read
- Historical write contract = lab catalog only (`registered_lab`, `mesh_member: false`)
- Mesh listing still requires fog health-check of public `/health`
- KV TTL 90 days for voluntary registrations
- Desk UI: https://node.spencer-morais.pt/edge/

## Public read example

```bash
curl -sS https://node.spencer-morais.pt/api-edge/openapi.json
curl -sS https://node.spencer-morais.pt/api-edge/v1/integrations | jq .
```

Submission and all other mutations remain pending: do not infer authorization or availability from the historical body schema.
