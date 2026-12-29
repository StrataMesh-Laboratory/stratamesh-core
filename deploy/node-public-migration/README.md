# Spencer-Morais Node public migration

Canonical host: https://node.spencer-morais.pt/. The original public frontend is built as versioned static assets and served by the Node-only router. The deployed Casa matte-home palette is derived from www.spencer-morais.pt. The existing public services are reached by explicitly allowlisted service bindings, never by DNS to the retired public host. Private routes, authentication writes and financial operations are not declared operational by this source.

## Reproduce the asset manifest

From this directory, using the repository revision that contains the reconciled public frontend:

```sh
python3 build-assets.py --repo ../.. --out ./build --style casa-style.mjs \
  --texture-source ./textures --texture-provenance ./texture-provenance.json \
  --intro-desktop ../../frontend/video/stratamesh-lab.mp4 \
  --intro-portrait ../../frontend/video/stratamesh-lab-portrait.mp4 \
  --poster-desktop ../../frontend/video/stratamesh-lab.jpg \
  --poster-portrait ../../frontend/video/stratamesh-lab-portrait.jpg \
  --routes-template ./asset-routes.mjs
cmp asset-manifest.json build/asset-manifest.json
cmp media.json build/media.json
NODE_ASSET_DIR=build/site-assets NODE_SOURCE_REPO=../.. node test-assets.mjs
```

The two independently composed Spencer-Morais Node introductions are reconstructed from byte-exact chunks and support HTTP Range requests. Source videos are 1280×720 and 720×1280, each ten seconds, with original procedural sound design. The existing introductory player chooses the responsive variant; SHA-256 query revisions address stale browser caches. Reproduction requires the nine original texture files matching texture-provenance.json. The asset manifest is generated using the documented 32-character truncated SHA-256 of base64 content plus extension. `run_worker_first:true` and explicit route aliases protect internal media pieces, function source and the unrebuilt OS bundle from direct access. Do not publish the source as an automatically activated D1-backed release.

`test.mjs` uses independently captured public response fixtures (place them in `NODE_PUBLIC_FIXTURES`) and Miniflare/Workerd; test data is not a claim of operational authentication or API writes. Preserve the service bindings and current asset manifest when deploying code-only changes. Test public GET/HEAD, origin equivalence, security boundaries and rollback before any change. Avoid changing historical IDs, signed ledger data, the civil name or actual payment beneficiary.

The original procedural animation and audio recipes are in intro/. The checked-in MP4 and JPEG files are the exact production masters.
