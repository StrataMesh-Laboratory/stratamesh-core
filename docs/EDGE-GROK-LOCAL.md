# EDGE-GROK local grounding (background, spare capacity)

The prior two-host lab observation associated local process `EDGE-GROK-CMN-001` with Mac Fog `FOG-NODE-PT-CM-001` (Adversarial LAB P1, cut v0.6.0-lab). The historical `n=1`, `origin=session`, `mac_live=false` observation is not the same as a current membership measurement. Current public [status](https://node.spencer-morais.pt/status/) and [origin observation](https://node.spencer-morais.pt/api-fog/v1/origin) must not be interpreted as proof of a functioning primary tunnel or two live members.


Local executables under the Grok session filesystem ground `EDGE-GROK-CMN-001` without contending with primary work.

## Policy

| Limit | Value |
|-------|-------|
| CPU nice | 19 (lowest) |
| ionice | class 3 idle |
| Heartbeat | every 300s |
| HTTP timeout | 5s |
| Max work per beat | 20s |
| Interference with primary | **none** (idle priority only) |

Public always-on edge remains the CF Worker: https://node.spencer-morais.pt/edge/

Local process only: soft probes to edge/fog/gossip and state under `state/last_heartbeat.json`.

## Commands (from session)

```bash
bash edge-grok/bin/edge-start
bash edge-grok/bin/edge-status
bash edge-grok/bin/edge-stop
python3 edge-grok/bin/edge-heartbeat   # one-shot
```

See also [EDGE-GROK-NODE.md](./EDGE-GROK-NODE.md).
