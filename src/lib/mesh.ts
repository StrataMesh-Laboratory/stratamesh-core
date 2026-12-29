// Reconstructed pure laboratory projections from tracked OS bundle bt/xt/St/Ct/wt/Dt/jt/Mt/Nt.
// This module computes/display estimates only; no settlement, resource minting or network access.
import { NODE_ACCT, selectTipsIndependent, type Vertex } from "@/lib/dlt-engine";
import { residualMesh } from "@/lib/lab-kernel";
export type EdgeProjection={id:string; fogId:string; utilization:number; tempC:number; energy:number; quality:number; capacity:number};
export type PeerProjection={id:string; honest:boolean; tipWeight:number};
export const SAMPLE_SDL=`version: 1.0
services:
  residual:
    resources:
      cpu: 0.4
      storage: 2`;
export function auditEdge(edge:EdgeProjection,rate=0.08,at=new Date().toISOString()){
 const idle=Math.min(1,Math.max(0,1-edge.utilization)),thermal=edge.tempC>70?0:edge.tempC>55?0.4:1,energy=edge.energy<0.15?0:1,cmesh=residualMesh(edge.utilization,edge.capacity,edge.quality)*thermal*energy;
 return {quality:edge.quality,idle,thermal,energy,cmesh,amt:cmesh*rate,at};
}
export function edgeMesh(edge:EdgeProjection){return auditEdge(edge).cmesh;}
export function fogCapacity(self:number,edges:EdgeProjection[],fogId=NODE_ACCT){const residual=edges.filter(e=>e.fogId===fogId).reduce((sum,e)=>sum+edgeMesh(e),0);return {self,residual,total:self+residual};}
export function adversaryShare(peers:PeerProjection[]){const total=peers.reduce((sum,p)=>sum+p.tipWeight,0)||1;return peers.filter(p=>!p.honest).reduce((sum,p)=>sum+p.tipWeight,0)/total;}
export function byzantineBound(n:number){const fMax=Math.max(0,Math.floor((n-1)/3));return {n,fMax,quorum:2*fMax+1};}
export function independentViews(vertices:Vertex[],peers:PeerProjection[]){const honest=peers.filter(p=>p.honest).map(p=>p.id);return peers.map(p=>({nodeId:p.id,honest:p.honest,tips:selectTipsIndependent(vertices,p.honest?honest:peers.map(p=>p.id),2)}));}
