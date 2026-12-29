import { casaStyle } from './casa-style.mjs';
// Public presentation only. Does not alter identity, authority, payment records or contracts.
const HOST='node.spencer-morais.pt';
const NODE='FOG-NODE-PT-CM-001';
const OLD_OPERATOR='André Manuel Calhegas Morais';
const OLD_ENI='https://github.com/amcmorais/amcm-eni';
const BASE='https://node.spencer-morais.pt';
const FUND=new Set(['/fund','/fund/','/fund/en','/fund/en/','/fund/challenges','/fund/challenges/','/fund/contributors','/fund/contributors/']);
const FINANCE=new Set(['/pagamentos','/pagamentos/','/pay','/pay/','/fund/claim','/fund/claim/']);
const TERMS=new Set(['/terms','/terms/','/termos','/termos/','/en/terms','/en/terms/']);
export function projectPublicOperator(j) {
  if (!j || typeof j!=='object' || Array.isArray(j) ||
      j.node_id!==NODE || j.foundation?.node?.node_id!==NODE ||
      ['signature','signature_input','content_digest','hmac','signed_payload'].some(k=>Object.hasOwn(j,k))) return false;
  let changed=false;
  if (j.operator===OLD_OPERATOR) {
    j.operator='ISM';
    j.operator_status='latent';
    j.commercial_activity='inactive';
    j.operator_note='Public project designation; no representation of registered legal entity or beneficiary.';
    changed=true;
  }
  if(j.links?.eni===OLD_ENI) {delete j.links.eni;changed=true}
  return changed;
}
const headers={'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff','Content-Security-Policy':"default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'"};
const contact=en=>'<p>'+(en?'Institutional telephone':'Telefone institucional')+': <a href="tel:+351308800218">+351 308 800 218</a></p>';
const page=(title,body,en=false)=>'<!doctype html><html lang="'+(en?'en-GB':'pt-PT')+'"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+title+' | Spencer-Morais Node</title><style>'+casaStyle+'</style><body><main class="wrap"><p class="kicker">Spencer-Morais Node · ISM</p><h1>'+title+'</h1>'+body+contact(en)+'<p><a href="'+BASE+'/">'+(en?'Return to Node':'Regressar ao Nó')+'</a></p></main></body></html>';
export function noncommercialPublicNotice(req) {
  const u=new URL(req.url);
  if(u.hostname!==HOST||u.protocol!=='https:'||!['GET','HEAD'].includes(req.method))return null;
  let body,status=503;
  const en=u.pathname.includes('/en')||u.searchParams.get('lang')==='en';
  // A ranged public Fund request must not fall through to untransformed PRIOR.
  if(FUND.has(u.pathname)&&req.headers.has('Range')) return new Response(null,{status:416,headers:{'Cache-Control':'no-store'}});
  if(FINANCE.has(u.pathname)){
    body=page(en?'Payment facilities unavailable':'Meios de pagamento indisponíveis',en?'<p>The non-commercial project is not soliciting new payments, donations or payout claims. No payment instructions are issued here. For existing arrangements, use the institutional telephone. Existing obligations and records are not modified.</p>':'<p>O projecto não comercial não solicita novos pagamentos, donativos ou pedidos de desembolso. Não são aqui emitidas instruções de pagamento. Para acordos existentes, utilize o telefone institucional. As obrigações e os registos existentes não são modificados.</p>',en);
  }else if(TERMS.has(u.pathname)){
    body=page(en?'Conditions of use':'Condições de utilização',en?'<p>The applicable registration terms have not been verified for publication on this domain. No new agreement or acceptance is requested here. Previous contractual versions and existing records are not modified.</p>':'<p>As condições de registo aplicáveis não foram validadas para publicação neste domínio. Não é aqui solicitado novo acordo ou aceitação. As versões contratuais anteriores e os registos existentes não são modificados.</p>',en);
  }else return null;
  return new Response(req.method==='HEAD'?null:body,{status,headers});
}
function plainTextMap(map){
 let text='';
 return {text(t){text+=t.text;if(!t.lastInTextNode){t.remove();return}let v=text;text='';for(const [a,b] of map)if(typeof a==='string'?v.includes(a):a.test(v)){v=typeof a==='string'?v.replaceAll(a,b):v.replace(a,b)}t.replace(v)}};
}
// Only template prose, controls and obsolete footer are edited.
// Research evidence, contributor/challenge tables, figures, budgets, dates,
// signed records and API bodies are not changed.
export function fundPublicRewriter(rw,{english=false}={}){
 const en=english;
 const choice=(pt,gb)=>en?gb:pt;
 const noIntake=choice('O projecto ISM está em estado latente e não comercial; não são solicitados novos financiamentos, donativos, reclamações de perfis ou compromissos nesta apresentação. Os registos e compromissos anteriores permanecem intactos.','ISM is the latent, non-commercial project designation; no new funding, donations, profile claims or commitments are solicited in this presentation. Previous records and commitments remain intact.');
 const map=[
  [/Por agora o Impact Fund segue.*?Evidência pública no GitHub\./,noIntake],
  [/For now the Impact Fund follows.*?Public GitHub evidence\./,noIntake],
  [/Não há pool de grants neste corte\..*?Fundo agrupado: mais tarde\./,noIntake],
  [/No grant pool this cut\..*?Pooled fund later\./,noIntake],
  [/Desafios estratificam o fundo\..*/,noIntake],
  [/Challenges stratify the fund\..*/,noIntake],
  [/Sponsors public for .*AMCM ENI.*/,noIntake],
  [/Organisation profile submitted.*AMCM ENI.*/,noIntake],
  [/No public Sponsors listing.*\/pagamentos.*/,noIntake],
  [/Cada desafio permanece aberto.*?O grantor escolhe qual projecto\/desafio financiar\./,'A investigação permanece organizada em desafios, métricas objectivas e evidência pública de entregas. Estados e compromissos anteriores são preservados.'],
  [/Each challenge stays open.*?The grantor chooses which project\/challenge to fund\./,'Research remains organised by challenge, objective metrics and public delivery evidence. Previous states and commitments are preserved.'],
  [/Reclamar perfil \(login público \+ email\) ou operador via \/pagamentos/,'Os perfis e registos anteriores mantêm-se. Novos pedidos não são solicitados aqui.'],
  [/Claim profile \(public login \+ email\) or operator via \/pagamentos/,'Existing profiles and records remain. No new requests are solicited here.'],
  [/O grantor escolhe GitHub Sponsors ou paga cada recipiente; o fundo agrupado ainda não está aberto/,'Os registos de financiamento anteriores não são alterados; não há nova solicitação.'],
  [/The grantor chooses GitHub Sponsors or pays each recipient; the pooled fund is not open yet/,'Historical funding records are not modified; there is no new solicitation.'],
  [/Grantor abre um Issue com métricas e financia via Sponsors ou \/pagamentos \(referência #issue\)\./,'Os desafios e as respectivas métricas constam dos registos de investigação.'],
  [/Grantor opens an Issue with metrics and funds via Sponsors or \/pagamentos \(reference #issue\)\./,'Challenges and their metrics remain in the research record.'],
  [/Contribuidor POST \/api\/v1\/accept ou comenta \/accept — desafio passa a aceite\. Sem EUR\./,'O estado de aceitação existente é preservado. Não é solicitada nova aceitação.'],
  [/Contributor POST \/api\/v1\/accept or comments \/accept — challenge becomes accepted\. No EUR\./,'Existing acceptance states are preserved. No new acceptance is solicited.'],
  [/Entrega com evidência; grantor confirma métricas; issue fecha e o grant é libertado\./,'Entregas, métricas e compromissos anteriores permanecem documentados.'],
  [/Delivery with evidence; grantor confirms metrics; issue closes and the grant is released\./,'Previous deliveries, metrics and commitments remain documented.'],
  ['Rails de financiamento','Registos de financiamento anteriores'],
  ['Funding rails','Historical funding records'],
  [' · /payout-methods · /claim (POST)',''],
  ['AMCM ENI',choice('ISM · designação latente','ISM · latent designation')],
  ['+44 7404 796458','+351 308 800 218'],
 ];
 const block=(e)=>{e.tagName='span';for(const k of ['href','target','rel','ping','download','tabindex','onclick'])e.removeAttribute(k);e.setInnerContent(choice('Não solicitado nesta apresentação','Not solicited in this presentation'),{html:false})};
 return rw.on('a[href]',{element(e){
  const href=e.getAttribute('href')||'';
  if(/^(?:https?:\/\/[^/]+)?\/(?:fund\/)?(?:claim|pagamentos|pay)(?:[/?#]|$)/i.test(href) ||
     /^https:\/\/github\.com\/sponsors\//i.test(href) ||
     /^https:\/\/github\.com\/[^/]+\/[^/]+\/issues\/new\?template=funded-problem\.yml/i.test(href) ||
     /^mailto:geral@eni\.calhegasmorais\.pt$/i.test(href))block(e);
  else if(href==='tel:+447404796458')e.setAttribute('href','tel:+351308800218');
 }})
 .on('.sponsor-panel',{element(e){e.remove()}})
 .on('button[data-accept]',{element(e){e.remove()}})
 .on('form#claimForm',{element(e){e.remove()}})
 // Fund challenge script only handled the removed accept button. Remove scripts
 // from the public Fund HTML to avoid interactive writes from this presentation.
 .on('script',{element(e){e.remove()}})
 .on('p.lead,p.note,p.mono,ol.steps li,h2,footer,p.muted',plainTextMap(map))
 .on('p.kicker',{element(e){e.after('<div role="note" class="section"><p>'+noIntake+'</p>'+contact(en)+'</div>',{html:true})}});
}
