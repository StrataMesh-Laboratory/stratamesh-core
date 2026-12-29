import fs from 'node:fs/promises';import path from 'node:path';import {createHash} from 'node:crypto';import assert from 'node:assert/strict';import {nodePublicAssets} from './public-assets.mjs';
const dir=process.env.NODE_ASSET_DIR??'site-assets';const p=JSON.parse(await fs.readFile('texture-provenance.json'));let calls=0;
const env={STATIC:{async fetch(req){calls++;const n=new URL(req.url).pathname;return new Response(await fs.readFile(path.join(dir,n)))}}};
for(const [route,v] of Object.entries(p)){const r=await nodePublicAssets(new Request('https://node.spencer-morais.pt'+route),env);assert.equal(r.status,200);assert.equal(createHash('sha256').update(Buffer.from(await r.arrayBuffer())).digest('hex'),v.sha256)}
assert.equal(calls,9);assert.equal(await nodePublicAssets(new Request('https://node.spencer-morais.pt/os/assets/os-BeQQlxD3.js'),env),null);assert.equal(await nodePublicAssets(new Request('https://node.spencer-morais.pt/os/tex/unknown.jpg'),env),null);
console.log('9/9 exact texture bytes and no OS/unknown path exposure');
