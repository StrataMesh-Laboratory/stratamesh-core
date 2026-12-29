// Canonical public routes. Service bindings resolve the same public handlers without DNS legacy.
const N='https://node.spencer-morais.pt';
const edge='https://edge.calhegasmorais.pt',fund='https://fund.calhegasmorais.pt';
const edgePaths=['/health','/mesh','/.well-known/agent-catalog.json','/.well-known/security.txt','/llms.txt','/openapi.json','/status'];
const fundPaths=['/contributors','/challenges','/en','/api/v1/lab-progress','/claim'];
export const rewrites=Object.freeze({
 '/':Object.freeze({'/fog/':N+'/fog/','/auth/':null}),
 '/edge/':Object.freeze(Object.assign(Object.fromEntries(edgePaths.flatMap(p=>[[p,N+'/edge'+p],[edge+p,N+'/edge'+p]])),{'https://status.calhegasmorais.pt/':N+'/status/','https://api-edge.calhegasmorais.pt/v1/install-guide':N+'/api-edge/v1/install-guide','https://api-edge.calhegasmorais.pt/SPEC.txt':N+'/api-edge/SPEC.txt','https://gossip.calhegasmorais.pt/peers':N+'/gossip/peers','https://fog.calhegasmorais.pt/health':N+'/fog/health'})),
 '/fund/':Object.freeze(Object.assign(Object.fromEntries(fundPaths.flatMap(p=>[[p,N+'/fund'+p],[fund+p,N+'/fund'+p]])),{'/':N+'/fund/','https://calhegasmorais.pt/':N+'/','https://calhegasmorais.pt/pagamentos':N+'/pagamentos'}))
});
// Only GET/HEAD public endpoints proven in actual deployed handlers; never route mutations, auth/internal, or arbitrary paths.
export const serviceRoutes=Object.freeze({
 ...Object.fromEntries(fundPaths.map(p=>['/fund'+p,['FUND',p]])),
 ...Object.fromEntries(edgePaths.filter(p=>p!=='/health'&&p!=='/.well-known/agent-catalog.json').map(p=>['/edge'+p,['EDGE',p]])),
 '/edge/health':['EDGE','/health'],
 '/edge/.well-known/agent-catalog.json':['PRIOR','/edge/agent-catalog.json'],
 '/api-edge/v1/install-guide':['EDGE_API','/v1/install-guide'],
 '/api-edge/SPEC.txt':['EDGE_API','/SPEC.txt'],
 '/gossip/peers':['GOSSIP','/peers'],
 '/gossip/health':['GOSSIP','/health'],
 '/fog/health':['FOG','/health'],
 '/status/health':['STATUS','/health'], '/status/live':['STATUS','/live'], '/status/summary':['STATUS','/summary'], '/status/inventory':['STATUS','/inventory'],
 '/aiops/health':['AIOPS','/health'], '/aiops/team':['AIOPS','/team'], '/aiops/last':['AIOPS','/last'],
 '/academy/health':['ACADEMY','/health'], '/academy/grades':['ACADEMY','/grades'], '/academy/v1/catalog':['ACADEMY','/v1/catalog'], '/academy/v1/formations':['ACADEMY','/v1/formations'], '/academy/SPEC.txt':['ACADEMY','/SPEC.txt'], '/academy/openapi.json':['ACADEMY','/openapi.json'],
 '/sandbox/health':['SANDBOX','/health'], '/sandbox/contract':['SANDBOX','/contract'],
 '/pagamentos':['ENI_PAY','/pagamentos'], '/pagamentos/':['ENI_PAY','/pagamentos'], '/pay':['ENI_PAY','/pagamentos'], '/pay/':['ENI_PAY','/pagamentos'],
 '/terms':['SPA_PUBLIC','/terms'], '/termos':['SPA_PUBLIC','/termos'], '/en/terms':['SPA_PUBLIC','/en/terms'],
 '/api/auth/terms':['SPA_PUBLIC','/api/auth/terms'], '/auth/api/auth/terms':['SPA_PUBLIC','/api/auth/terms'], '/api/auth/methods':['SPA_PUBLIC','/api/auth/methods'], '/auth/api/auth/methods':['SPA_PUBLIC','/api/auth/methods'],
 // Actual deployed SPA proxy bindings and documented public GET endpoints only.
 ...Object.fromEntries(['/health','/monetary','/supply','/tokenisation/kinds','/architecture','/ontology/nft'].flatMap(p=>[['/api/v1/token'+p,['SPA_PUBLIC','/api/v1/token'+p]],['/token'+p,['SPA_PUBLIC','/api/v1/token'+p]]])),
 '/api/v1/agora/health':['SPA_PUBLIC','/api/v1/agora/health'], '/agora/health':['SPA_PUBLIC','/api/v1/agora/health'], '/api/v1/agora/agora/rate':['SPA_PUBLIC','/api/v1/agora/rate'], '/api/v1/agora/rate':['SPA_PUBLIC','/api/v1/agora/rate'], '/agora/rate':['SPA_PUBLIC','/api/v1/agora/rate'],
 '/api/v1/dao/proposals':['SPA_PUBLIC','/api/v1/dao/proposals'], '/api/v1/dao/dao/list':['SPA_PUBLIC','/api/v1/dao/list'], '/api/v1/dao/list':['SPA_PUBLIC','/api/v1/dao/list'], '/dao/proposals':['SPA_PUBLIC','/api/v1/dao/proposals'], '/dao/health':['SPA_PUBLIC','/api/v1/dao/health'],
 '/api/v1/acb/health':['SPA_PUBLIC','/api/v1/acb/health'], '/api/v1/acb/acb/team':['SPA_PUBLIC','/api/v1/acb/team'], '/api/v1/acb/acb/status':['SPA_PUBLIC','/api/v1/acb/status'], '/api/v1/acb/list':['SPA_PUBLIC','/api/v1/acb/list'], '/acb/health':['SPA_PUBLIC','/api/v1/acb/health'],
 ...Object.fromEntries(['/health','/camadas','/eventos','/syscalls','/contratos','/caminho'].flatMap(p=>[['/holons'+p,['HOLONS',p]],['/api/v1/holons'+p,['HOLONS',p]]])),
 ...Object.fromEntries(['/health','/v1/meta','/v1/catalog','/v1/register-schema','/v1/install','/v1/integrations','/v1/va/instructions.txt','/openapi.txt','/openapi.json','/README','/llms.txt','/instructions.txt'].map(p=>['/api-edge'+p,['EDGE_API',p]])),
 ...Object.fromEntries(['/','/health','/SPEC.txt','/v1/install','/v1/install-guide','/v1/manifest','/instructions.txt','/v1/meta','/openapi.json','/openapi.txt','/README','/llms.txt'].map(p=>['/api-fog'+p,['FOG_API',p]]))
});
