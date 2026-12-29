# Spencer-Morais Node public migration

Canonical host: https://node.spencer-morais.pt/. The original public frontend is built as versioned static assets and served by the Node-only router. The deployed Casa matte-home palette is derived from www.spencer-morais.pt. The existing public services are reached by explicitly allowlisted service bindings, never by DNS to the retired public host. Private routes, authentication writes and financial operations are not declared operational by this source.

## Reproduce the asset manifest

From this directory, using the repository revision that contains the reconciled public frontend:

```sh
python3 build-assets.py --repo ../.. --out ./build --style casa-style.mjs --texture-source /path/to/verified-original-textures --texture-provenance texture-provenance.json
cmp asset-manifest.json build/asset-manifest.json
cmp media.json build/media.json
NODE_ASSET_DIR=build/site-assets NODE_SOURCE_REPO=../.. node test-assets.mjs
```

The video is reconstructed from byte-exact chunks and supports HTTP Range requests; no transcoding or content replacement. The asset manifest is generated using the documented 32-character truncated SHA-256 of base64 content plus extension. `run_worker_first:true` and explicit route aliases protect internal media pieces, function source and the unrebuilt OS bundle from direct access. Do not publish the source as an automatically activated D1-backed release.

`test.mjs` uses independently captured public response fixtures (place them in `NODE_PUBLIC_FIXTURES`) and Miniflare/Workerd; test data is not a claim of operational authentication or API writes. Preserve the service bindings and current asset manifest when deploying code-only changes. Test public GET/HEAD, origin equivalence, security boundaries and rollback before any change. Avoid changing historical IDs, signed ledger data, the civil name or actual payment beneficiary.

## Canonical API documentation adapter (v8)

`api-docs.mjs` projects the complete existing Edge and Fog contracts into callable public GET operations and an explicit pending-operation extension; no write, credentials or upstream-dependent mesh operation is enabled. The pre-migration public response fixtures in `docs-source/` are historical regression inputs, never active network destinations or deployed assets. Run `node test-api-docs.mjs && node test-api-docs-worker.mjs` from this directory. The latter requires Miniflare. Retain the registered identities, provider authority and old contractual descriptions in the test fixtures; do not make a pending endpoint callable by merely editing its documentation.

## Original OS graphical assets (v9)

The nine original public textures from `stratamesh-fog`, R2 keys `os/tex/*`, are preserved byte-for-byte, with SHA-256, ETag/MD5 and size in `texture-provenance.json`. Obtain those nine exact objects from the authorized storage or their verified canonical public paths. The builder validates every byte against provenance, then reproduces the 105-file manifest. `NODE_ASSET_DIR=build/site-assets node test-textures.mjs` verifies all nine routes and confirms the unrecovered OS JS is not published. Only the exact texture paths are published; no state/auth or OS runtime activation.

The additional SVGs and copy were reconstructed from exact institutional landing PT/EN source. This does not certify historical status claims as current. The original authority-bearing state and UI action contracts are still unresolved; no test-only read-only adapter is included in the live payload.

## Canonical mesh observation (v10)

The exact public GET paths `/api-edge/v1/mesh`, `/api-fog/v1/mesh`, and `/api-fog/v1/origin` use the configured primary Fog tunnel `fog-origin.spencer-morais.pt/health` and existing pure service health/metadata bindings. No legacy DNS, no standby lease, no private API, no credential forwarding. A confirmed unavailable or unverified upstream is a negative observation, not fabricated topology or readiness. Configured metadata is explicitly separated from observed topology. `node test-mesh-read.mjs` verifies negative, positive, missing-binding, request-method and credential boundaries. The separate persistent standby lease remains unresolved; none is created by these GETs.

## Presentation nomenclature (v12)

Nine HTML sources and eight unique derived asset blobs reconcile the displayed Node brand and former ENI/domain labels, sandbox metadata and atelier fallback display. The civil operator name, registered email, persisted protocol identifier, consent document version, cookie domain and AUTH trust policy are unchanged. The builder is idempotent on the corrected sources and reproduces all 105 assets exactly. `python3 test-branding.py build/site-assets` checks the 37 public HTML source pages. Do not treat this presentation correction as an authenticated session or permission change.
