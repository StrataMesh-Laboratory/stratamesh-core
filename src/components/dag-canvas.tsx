// Reconstructed from tracked OS bundle function hn (2f9568b). Read-only canvas.
import { useEffect, useRef } from "react";
import { tipSet, type Vertex } from "@/lib/dlt-engine";
export function DagCanvas({vertices, highlight}: {vertices: Vertex[]; highlight?: string[]}) {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const canvas=ref.current, ctx=canvas?.getContext("2d"); if (!canvas || !ctx) return;
    const width=canvas.parentElement?.clientWidth || 640, scale=Math.min(2,window.devicePixelRatio || 1);
    canvas.width=width*scale; canvas.height=260*scale; canvas.style.width=width+"px"; canvas.style.height="260px";
    ctx.setTransform(scale,0,0,scale,0,0);ctx.fillStyle="#171f22";ctx.fillRect(0,0,width,260);
    const visible=vertices.slice(-28), tips=new Set(tipSet(vertices).map(v=>v.id)), selected=new Set(highlight??[]), positions=new Map<string,{x:number;y:number}>();
    visible.forEach((v,i)=>positions.set(v.id,{x:28+(i%8)*((width-40)/7),y:36+Math.floor(i/8)*72}));
    ctx.strokeStyle="#617476";ctx.lineWidth=1;
    for (const v of visible) {const p=positions.get(v.id);if(!p)continue;for(const id of v.tips){const q=positions.get(id);if(!q)continue;ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.stroke();}}
    ctx.font="9px ui-monospace, monospace";ctx.textAlign="center";
    for(const v of visible){const p=positions.get(v.id);if(!p)continue;const radius=7+Math.min(8,v.weight);ctx.beginPath();ctx.arc(p.x,p.y,radius,0,Math.PI*2);ctx.fillStyle=selected.has(v.id)?"#c5dcd8":tips.has(v.id)?"#8bbd95":"#202b2e";ctx.fill();ctx.strokeStyle="#c5dcd8";ctx.stroke();ctx.fillStyle="#ccd4d1";ctx.fillText(v.kind.slice(0,6),p.x,p.y+radius+12);}
  },[vertices,highlight]);
  return <canvas ref={ref} className="mt-3 w-full border border-line" role="img" aria-label="GDA — vértices e pontas"/>;
}
