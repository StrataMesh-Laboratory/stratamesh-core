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
 '/terms':['SPA_PUBLIC','/terms'], '/termos':['SPA_PUBLIC','/termos'], '/en/terms':['SPA_PUBLIC','/en/terms']
});
