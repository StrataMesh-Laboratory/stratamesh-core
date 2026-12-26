# EDGE-GROK local grounding (background, spare capacity)

This local process **is** `EDGE-GROK-SMN-001` in the live lab mesh (**n=2** with Mac Fog `FOG-NODE-PT-SM-001`). Adversarial LAB **P1**, cut **v0.6.0-lab**. Public `node.spencer-morais.pt/health` may still JSON `n=1` `origin=session` `mac_live=false` (session-origin flag — not lab n=1).


Local executables under the Grok session filesystem ground `EDGE-GROK-SMN-001` without contending with primary work.

## Policy

| Limit | Value |
|-------|-------|
| CPU nice | 19 (lowest) |
| ionice | class 3 idle |
| Heartbeat | every 300s |
| HTTP timeout | 5s |
| Max work per beat | 20s |
| Interference with primary | **none** (idle priority only) |

Public always-on edge remains the CF Worker: https://edge.spencer-morais.pt/

Local process only: soft probes to edge/fog/gossip and state under `state/last_heartbeat.json`.

## Commands (from session)

```bash
bash edge-grok/bin/edge-start
bash edge-grok/bin/edge-status
bash edge-grok/bin/edge-stop
python3 edge-grok/bin/edge-heartbeat   # one-shot
```

See also [EDGE-GROK-NODE.md](./EDGE-GROK-NODE.md).
