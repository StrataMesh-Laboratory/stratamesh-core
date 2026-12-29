// Reconstructed from tracked OS bundle function gn (2f9568b). Read-only visualization.
import { useEffect, useRef } from "react";
import { residualMesh } from "@/lib/lab-kernel";
type EdgeView = {id:string; utilization:number; capacity:number; quality:number; tempC:number; energy:number};
type PeerView = {id:string; tipWeight:number; honest:boolean};
// Bundle Ct -> St.cmesh: residual capacity * thermal factor * energy factor.
function displayResidual(e:EdgeView) {return residualMesh(e.utilization,e.capacity,e.quality)*(e.tempC>70?0:e.tempC>55?0.4:1)*(e.energy<0.15?0:1);}
export function MeshCanvas({edges,peers,fogId}: {edges:EdgeView[]; peers:PeerView[]; fogId:string}) {
 const ref=useRef<HTMLCanvasElement>(null);
 useEffect(()=>{const canvas=ref.current,ctx=canvas?.getContext("2d");if(!canvas||!ctx)return;
 const width=canvas.parentElement?.clientWidth||640,scale=Math.min(2,window.devicePixelRatio||1),center=width/2;
 canvas.width=width*scale;canvas.height=280*scale;canvas.style.width=width+"px";canvas.style.height="280px";ctx.setTransform(scale,0,0,scale,0,0);ctx.fillStyle="#171f22";ctx.fillRect(0,0,width,280);
 peers.forEach((peer,i)=>{const angle=i/peers.length*Math.PI*2-Math.PI/2,r=peer.id===fogId?0:88,x=center+Math.cos(angle)*r,y=140+Math.sin(angle)*r;ctx.beginPath();ctx.arc(x,y,peer.id===fogId?22:10+peer.tipWeight*3,0,Math.PI*2);ctx.fillStyle=peer.honest?"#c5dcd855":"#c45c4a55";ctx.fill();ctx.strokeStyle=peer.honest?"#c5dcd8":"#c45c4a";ctx.stroke();if(peer.id!==fogId){ctx.beginPath();ctx.moveTo(center,140);ctx.lineTo(x,y);ctx.strokeStyle="#617476";ctx.stroke();}});
 edges.forEach((edge,i)=>{const angle=i/edges.length*Math.PI*2+0.4,x=center+Math.cos(angle)*118,y=140+Math.sin(angle)*118,r=displayResidual(edge);ctx.beginPath();ctx.arc(x,y,4+r*4,0,Math.PI*2);ctx.fillStyle="#8bbd95";ctx.fill();ctx.beginPath();ctx.moveTo(center,140);ctx.lineTo(x,y);ctx.strokeStyle="#617476";ctx.stroke();ctx.fillStyle="#ccd4d1";ctx.font="9px ui-monospace, monospace";ctx.textAlign="center";ctx.fillText(edge.id.replace("EDGE-",""),x,y+16);});
 ctx.fillStyle="#f3f0e9";ctx.font="10px ui-monospace, monospace";ctx.textAlign="center";ctx.fillText("NÉVOA",center,144);
 },[edges,peers,fogId]);return <canvas ref={ref} className="mt-3 w-full border border-line" role="img" aria-label="Malha Fog + Limiar residual"/>;
}
