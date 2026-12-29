# Hugging Face Hub — catalog of means

**Lab only.** The Hub is a catalog of **objects / means**, not a subject and not an ACB.
GitHub remains source of truth for code. Public design discussion belongs in [Core Discussions](https://github.com/StrataMesh-Laboratory/stratamesh-core/discussions); technical issues in [Core Issues](https://github.com/StrataMesh-Laboratory/stratamesh-core/issues). The former forum is historical only. [Public portal](https://node.spencer-morais.pt/) · [Canonical glossary](https://github.com/StrataMesh-Laboratory/stratamesh-core/blob/main/GLOSSARY.md) · [GitHub Issues](https://github.com/StrataMesh-Laboratory/stratamesh-core/issues) · [GitHub Discussions](https://github.com/StrataMesh-Laboratory/stratamesh-core/discussions).
Static Hub commits and whoami / bucket **catalog** are live under metabolic stasis.
**HF Inference Providers are HOLD** until the prepaid Free grant refills (`canPay=false`, period end 1st UTC, currently 2026-09-01T00:00:00Z).

Do not download the RealworldQA bucket onto Fog. Do not put `hf_` tokens in this repo, in a page field, or on workers.dev. Worker secret `HF_TOKEN` and Cloudflare AI Gateway are **not created** (STASIS / prepared).

Desk split and renewal dates: [ops/EDGE-GROK-DESK-CONTRACT.md](../ops/EDGE-GROK-DESK-CONTRACT.md).

## Org

- Hub org: [huggingface.co/stratamesh](https://huggingface.co/stratamesh) (admin: `calhegasmorais`)
- Institutional operator: ISM (institutional operator, latent; non-commercial project) · Fog `FOG-NODE-PT-CM-001` · Edge `EDGE-GROK-CMN-001` · **n=2** (Mac Fog + EDGE-GROK local; public `/health` n=1 is session-origin flag)

## Map (GitHub ↔ Hub)

| GitHub (code) | Hub (means) | Kind | Note |
|---------------|-------------|------|------|
| [stratamesh-core](https://github.com/StrataMesh-Laboratory/stratamesh-core) | [stratamesh/README](https://huggingface.co/spaces/stratamesh/README) | static Space | Org card. Free. |
| same | [stratamesh/lab](https://huggingface.co/datasets/stratamesh/lab) | dataset | Public lab facts. No weights, no tokens, no secrets. |
| git `src/academy/` | (catalog in git; Hub dataset later) | academy formations | Ollama pulls GGUF via `hf.co/…`. Worker does **not** infer. |
| same | [stratamesh/edge-grok](https://huggingface.co/stratamesh/edge-grok) | model (private) | Desk means, not a being. |
| [spencer-morais-node](https://github.com/StrataMesh-Laboratory/spencer-morais-node) | same org card | — | Node surface lives on GitHub + node.spencer-morais.pt |
| [stratamesh-laboratory](https://github.com/StrataMesh-Laboratory/stratamesh-laboratory) | same org card | — | Charter / posture |
| [stratamesh-impact-fund](https://github.com/StrataMesh-Laboratory/stratamesh-impact-fund) | — | — | Fund is GitHub evidence, not Hub weights |
| — | [stratamesh/RealworldQA-bucket](https://huggingface.co/buckets/stratamesh/RealworldQA-bucket) | bucket (public, Xet) | Catalog only (~297 GiB). Source [xai-org/RealworldQA](https://huggingface.co/datasets/xai-org/RealworldQA). **Never pull onto Fog.** |

User-private twin model: [calhegasmorais/edge-grok](https://huggingface.co/calhegasmorais/edge-grok) (private).

## Stasis rails that touch the Hub

| Surface | Meter | Now |
|---------|-------|-----|
| Hub whoami / repo catalog / static README commits | none (metadata) | **LIVE** |
| Bucket catalog (size/count via Hub API) | none (metadata) | **LIVE** |
| HF Inference Providers | $0.10/mo prepaid, `canPay=false` | **HOLD** until **2026-09-01T00:00:00Z** |
| Worker `HF_TOKEN` / AI Gateway / workers.dev | CF Workers 100k/UTC day | **STASIS** until **2026-08-29T00:00:00Z**; do not create |

Non-user-initiated inference → HOLD. P0_BORROW may not borrow HF at remaining 0. SuperGrok and watchdog 04:00 do **not** refill this meter. No plan upgrade. No PAYG.

See [ops/METABOLISM.md](../ops/METABOLISM.md) and [COMMUNITY-CHANNELS.md](./COMMUNITY-CHANNELS.md).
