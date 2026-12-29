# Live from git — historical publication procedure

The sole current public reference is <https://node.spencer-morais.pt/>. See [verified public transition](REFERENCE-NODE-NOMENCLATURE.md#verified-public-transition-29-december-2026-utc) and the [public migration source](https://github.com/StrataMesh-Laboratory/stratamesh-core/tree/rebrand/spencer-morais-public-surface/deploy/node-public-migration). The prior apex used `stratamesh-spa` and **D1** `site_content_chunks`. This is a historical deployment procedure, not authority to write D1 or deploy; do not execute it for the current node.

`.github/workflows/live-from-git.yml` on `main`:

1. Primary — push with a path filter. Only the changed files are shipped.
2. Fallback — `PATH_MAP` in `ops/bin/d1-put-html.py` writes every key that file aliases (`landing-pt.html` → `home-pt` + `home` + `landing-pt`). `workflow_dispatch` with force_all rewrites the full map.

No wrangler deploy. No 6th cron. Token: `secrets.GOD_API`.

`GOD_API` is a GitHub Actions secret, bound only to the D1 step. It is not in git. Logs must not echo it.
