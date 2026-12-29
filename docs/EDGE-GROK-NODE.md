# EDGE-GROK-CMN-001 — lab edge node on Cloudflare

**Status:** Lab edge of the **n=2** SMN pair · **Linked fog:** `FOG-NODE-PT-CM-001`<br>
**Local:** EDGE-GROK process `EDGE-GROK-CMN-001` (counts as the second host).  
**Public CF Worker** (`stratamesh-edge-grok`) is an observer/relay, not a third Fog and not a 6th host. Custom domain only — not workers.dev as origin.  
**IDs:** not a physical FOG host, not mainnet. Current lab cut **v0.6.0-lab**, Adversarial P1.

## Endpoints

| URL | Role |
|-----|------|
| https://node.spencer-morais.pt/edge/health | Health + identity |
| https://node.spencer-morais.pt/edge/status | Link probe to fog status + gossip |
| https://node.spencer-morais.pt/edge/ping-fog | Fog reachability only |
| https://stratamesh-edge-grok.stratamesh.workers.dev/* | Same worker (workers.dev) |

## Mesh membership

`stratamesh-gossip` lists this edge **only if** `GET {EDGE_GROK_URL}/health` returns HTTP 200.  
If the edge is down, it disappears from `/api/v1/gossip/peers` (anti-stub).

```bash
curl -s https://node.spencer-morais.pt/gossip/peers | jq .
# PENDING canonical endpoint; do not execute: curl -s /status | jq .
```

## Capabilities (v1.0.0-edge-grok)

- Always-on edge observer/relay identity on CF Free Workers  
- Live health-check link to Spencer-Morais status pulse<br>
- Gossip observe (peer count / protocol)  
- Lab flags: `lab: true` · no mainnet claims  

## Not in scope (yet)

- Full DAG tip publish from edge  
- Physical resource meters / PoC emission from this edge  
- Multi-operator SPA grace  

Those require protocol depth beyond a CF edge observer.
