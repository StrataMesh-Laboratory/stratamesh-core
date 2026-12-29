#!/usr/bin/env python3
"""Original procedural visual intro. No external assets, no audio."""
import math, random, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
ROOT=Path(__file__).parent
PAL=(23,31,34); SIL=(197,220,216); CHALK=(243,240,233); MUTE=(129,153,154)
SERIF='/usr/share/fonts/opentype/urw-base35/P052-Roman.otf'
SANS='/usr/share/fonts/truetype/artifacts/inter/Inter_500Medium.ttf'
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
if not Path(SANS).exists(): SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def clamp(x): return max(0,min(1,x))
def smooth(a,b,t):
 x=clamp((t-a)/(b-a));return x*x*(3-2*x)
def fade(a,b,c,d,t):return smooth(a,b,t)*(1-smooth(c,d,t))
def c(col,a):return (*col,int(255*clamp(a)))
def drawline(d,pts,col,alpha,width=1):d.line(pts,fill=c(col,alpha),width=max(1,int(width)),joint='curve')
def ring(d,xy,r,col,alpha,width=1):
 x,y=xy;d.ellipse((x-r,y-r,x+r,y+r),outline=c(col,alpha),width=max(1,int(width)))
def font(p,s):return ImageFont.truetype(p,max(10,int(s)))
def tracked(d,xy,txt,f,col,alpha,spacing=2):
 widths=[d.textlength(ch,font=f) for ch in txt];x=xy[0]-(sum(widths)+spacing*(len(txt)-1))/2
 for ch,w in zip(txt,widths):d.text((x,xy[1]),ch,font=f,fill=c(col,alpha),anchor='lm');x+=w+spacing
def title(d,xy,txt,f,col,alpha):
 d.text(xy,txt,font=f,fill=c(col,alpha),anchor='mm',stroke_width=0)
def plate(d,cx,cy,w,h,alpha):
 d.rounded_rectangle((cx-w/2,cy-h/2,cx+w/2,cy+h/2),radius=max(3,int(w*.025)),fill=c((18,30,34),.75*alpha),outline=c(MUTE,.60*alpha),width=1)
 for sx in [-1,1]:
  for sy in [-1,1]:
   p=(cx+sx*w/2,cy+sy*h/2);drawline(d,[p,(p[0]-sx*w*.08,p[1])],SIL,.75*alpha,2);drawline(d,[p,(p[0],p[1]-sy*h*.1)],SIL,.75*alpha,2)
def bg(w,h):
 xx,yy=np.meshgrid(np.linspace(-1,1,w),np.linspace(0,1,h))
 rad=np.exp(-((xx*.90)**2+(yy-.18)**2*4.5))
 vig=np.clip(1-.28*(xx**2+(yy-.45)**2),.60,1)
 base=np.zeros((h,w,3),float)
 for k,(b,g) in enumerate(zip((22,30,33),(40,55,57))):base[:,:,k]=(b+(g-b)*rad)*vig
 rng=np.random.default_rng(42);base+=rng.normal(0,.70,(h,w,1))
 return Image.fromarray(np.uint8(np.clip(base,0,255)),'RGB')
def stars(d,w,h,t):
 r=random.Random(327)
 for i in range(90):
  x=r.random()*w;y=r.random()*h*.76;a=(.07+.18*r.random())*(.6+.4*math.sin(t*.7+i)**2)
  d.point((x,y),fill=c(SIL,a))
def room(w,h,t,a):
 im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);s=min(w,h);cx=w/2;hy=h*.48
 # a controlled forward dolly, with a steel-glass perspective chamber
 for i in range(19):
  x=cx+(i-9)*w*.15;drawline(d,[(cx+(i-9)*w*.010,hy),(x,h)],MUTE,.34*a,1)
 for i in range(12):
  f=((i/12+t*.09)%1)**2.1;y=hy+(h-hy)*f
  drawline(d,[(0,y),(w,y)],SIL,.30*a*(.35+.65*f),1)
 for i in range(6):
  z=((i/6+t*.07)%1);f=.10+z**1.7*1.1;ww=w*f;hh=h*.57*f
  x0=cx-ww/2;x1=cx+ww/2;y0=hy-hh;y1=hy+hh*.6
  drawline(d,[(x0,y1),(x0,y0),(x1,y0),(x1,y1)],MUTE,.60*a*(.4+z*.6),2)
  drawline(d,[(x0,y0),(x0+ww*.12,y0)],SIL,.92*a,3)
  drawline(d,[(x1-ww*.12,y0),(x1,y0)],SIL,.92*a,3)
 # brushed-metal illuminated floor rails, scaled perspective
 for side in (-1,1):
  x0=cx+side*w*.026;x1=cx+side*w*.30
  drawline(d,[(x0,hy),(x1,h)],SIL,.48*a,2)
  drawline(d,[(x0+side*w*.007,hy),(x1+side*w*.028,h)],MUTE,.22*a,1)
 # asymmetric machinery silhouettes; in portrait more vertically composed
 for side in (-1,1):
  x=cx+side*w*.36;ww=w*.17;panelh=h*.35
  d.polygon([(x-ww/2,hy+h*.06),(x+ww/2,hy+h*.06),(x+ww*.75,hy+panelh),(x-ww*.75,hy+panelh)],fill=c((28,44,47),.75*a),outline=c(MUTE,.35*a))
  for j in range(3):
   yy=hy+h*.10+j*h*.060
   drawline(d,[(x-ww*.40,yy),(x+ww*.40,yy)],SIL,.24*a,1)
   d.rectangle((x+side*ww*.25-2,yy-2,x+side*ww*.25+2,yy+2),fill=c(SIL,.6*a))
  d.polygon([(x-ww*.5,hy-h*.16),(x+ww*.5,hy-h*.16),(x+ww*.4,hy+h*.035),(x-ww*.4,hy+h*.035)],fill=c((13,25,30),.9*a),outline=c(SIL,.45*a))
  for j in range(4):drawline(d,[(x-ww*.34,hy-h*.125+j*h*.034),(x+ww*.34,hy-h*.125+j*h*.034)],MUTE,.34*a,1)
 # cinematic central console, restrained information architecture
 pc=hy-h*.055;pw=w*(.49 if w>h else .76);ph=h*(.32 if w>h else .23)
 plate(d,cx,pc,pw,ph,a)
 f=font(MONO,s*.014);tracked(d,(cx,pc-ph*.37),'STRATAMESH  /  LAB',f,SIL,.78*a,s*.003)
 # concentric node iris in console
 r=min(pw,ph)*.27
 for j in range(3):ring(d,(cx,pc),r*(1+j*.35),SIL,.51*a,2)
 for j in range(6):
  ang=t*.8+j*math.pi/3; x=cx+math.cos(ang)*r*1.7;y=pc+math.sin(ang)*r*1.7
  drawline(d,[(cx,pc),(x,y)],SIL,.5*a,2);ring(d,(x,y),r*.12,SIL,.74*a,1)
 d.ellipse((cx-r*.16,pc-r*.16,cx+r*.16,pc+r*.16),fill=c(SIL,.9*a))
 tracked(d,(cx,pc+ph*.37),'NODE  ·  ARCHITECTURE',font(MONO,s*.010),MUTE,.80*a,s*.002)
 return im
# fixed seed, coherent topology, perspective orbit
P=[];N=40
for i in range(N):
 theta=math.pi*(3-math.sqrt(5))*i;z=1-2*(i+.5)/N;r=math.sqrt(max(0,1-z*z));P.append((r*math.cos(theta),r*math.sin(theta),z))
EDGES=set()
for i,p in enumerate(P):
 ds=sorted((sum((p[k]-q[k])**2 for k in range(3)),j) for j,q in enumerate(P) if j!=i)
 for _,j in ds[:3]:EDGES.add(tuple(sorted((i,j))))
EDGES=sorted(EDGES)
def mesh(w,h,t,a):
 im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);s=min(w,h);cx=w/2;cy=h*.46;scale=s*.48*(.82+.18*smooth(2,4.2,t));ang=t*.37;pts=[]
 for x,y,z in P:
  xx=x*math.cos(ang)+z*math.sin(ang);zz=z*math.cos(ang)-x*math.sin(ang);yy=y*.94+zz*.20
  sc=scale/(1.30+.24*zz);pts.append((cx+xx*sc,cy+yy*sc,zz))
 for j in range(4):ring(d,(cx,cy),scale*(1.15+j*.15),MUTE,.10*a,1)
 # restrained matte luminous points behind sharp graph structure
 halo=Image.new('RGBA',(w,h));hd=ImageDraw.Draw(halo)
 for x,y,z in pts:
  rr=s*.012*(1.1-.3*z);hd.ellipse((x-rr,y-rr,x+rr,y+rr),fill=c(SIL,.20*a))
 halo=halo.filter(ImageFilter.GaussianBlur(s*.007))
 im=Image.alpha_composite(im,halo);d=ImageDraw.Draw(im)
 for i,j in EDGES:
  px,py,pz=pts[i];qx,qy,qz=pts[j];intro=smooth(2.2+i*.026,3.8+i*.026,t)
  f=(1-(pz+qz+2)/4);p_end=(px+(qx-px)*intro,py+(qy-py)*intro)
  drawline(d,[(px,py),p_end],SIL,(.25+.55*f)*a,2.1)
  phase=(t*.42+i*.17+j*.03)%1
  if intro>.98 and (i+j)%3==0:
   xx=px+(qx-px)*phase;yy=py+(qy-py)*phase;d.ellipse((xx-2,yy-2,xx+2,yy+2),fill=c(CHALK,.8*a))
 for i,(x,y,z) in sorted(enumerate(pts),key=lambda k:k[1][2],reverse=True):
  rr=(3.5+3.4*(1-z))*s/720;ring(d,(x,y),rr*1.8,SIL,.75*a,1);d.ellipse((x-rr/2,y-rr/2,x+rr/2,y+rr/2),fill=c(CHALK,(.55+.30*(1-z)/2)*a))
 # centre optical anchor, no invented counts/status
 r=s*.052;ring(d,(cx,cy),r,SIL,.84*a,2);ring(d,(cx,cy),r*1.31,MUTE,.70*a,1)
 for k in range(6):
  ang=t*.4+k*math.pi/3;drawline(d,[(cx+math.cos(ang)*r*.62,cy+math.sin(ang)*r*.62),(cx+math.cos(ang)*r,cy+math.sin(ang)*r)],SIL,.65*a,1)
 d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=c(CHALK,.95*a))
 tracked(d,(cx,min(h*.87,cy+scale*1.12)),'DISTRIBUTED  ·  ARCHITECTURE',font(MONO,s*.015),SIL,.72*a,s*.003)
 return im
def city(w,h,t,a):
 im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);s=min(w,h);cx=w/2;hy=h*.61
 # horizon plane and subtle gridded city
 for i in range(-16,17):
  drawline(d,[(cx+i*w*.006,hy),(cx+i*w*.13,h)],SIL,.19*a,1)
 for j in range(12):
  f=((j/12+t*.027)%1)**2.0;y=hy+(h-hy)*f
  drawline(d,[(0,y),(w,y)],MUTE,.15*a*(.4+f),1)
 rng=random.Random(77)
 for layer in (0,1,2):
  count=34-layer*8;bh=h*(.11+layer*.065);base=hy+h*.028*layer
  for i in range(count):
   x=(i+.52*rng.random())*w/count;ww=w/count*(.45+.32*rng.random());hei=bh*(.24+.76*rng.random())
   if abs(x-cx)<w*.085:hei*=.58
   top=base-hei;depth=ww*.24
   d.polygon([(x,base),(x,top),(x+ww,top),(x+ww,base)],fill=c((30+layer*5,45+layer*5,48+layer*5),.94*a),outline=c(MUTE,.38*a))
   d.polygon([(x+ww,top),(x+ww+depth,top-depth*.6),(x+ww+depth,base-depth*.6),(x+ww,base)],fill=c((11,24,28),.75*a),outline=c(MUTE,.22*a))
   for k in range(max(1,int(hei/(h*.024)))):
    yy=top+(k+.6)*h*.024
    drawline(d,[(x+ww*.17,yy),(x+ww*.78,yy)],SIL,.27*a,1)
   if (i+layer*7)%7==0:
    drawline(d,[(x+ww*.48,top),(x+ww*.48,top-h*.027)],SIL,.52*a,1)
    d.ellipse((x+ww*.48-2,top-h*.027-2,x+ww*.48+2,top-h*.027+2),fill=c(SIL,.74*a))
 # thin luminous horizon
 drawline(d,[(0,hy),(w,hy)],SIL,.48*a,1)
 # elegant crossing orbital trajectories from node
 for side in (-1,1):
  for j in range(3):
   pts=[]
   for k in range(45):
    f=k/44;pts.append((cx+side*w*(.04+f*(.65+j*.06)),hy-h*(.015+.25*math.sin(f*math.pi*.55)+j*.016*f)))
   drawline(d,pts,SIL,.19*a,1)
 return im
def frame(w,h,t,base):
 s=min(w,h);im=base.convert('RGBA');d=ImageDraw.Draw(im);stars(d,w,h,t)
 aa=fade(0,.8,2.1,3.6,t);bb=fade(1.9,3.1,5.6,7.0,t);cc=smooth(5.1,7.2,t)
 for layer,opacity in ((room,aa),(mesh,bb),(city,cc)):
  if opacity>0:im=Image.alpha_composite(im,layer(w,h,t,opacity))
 overlay=Image.new('RGBA',(w,h));d=ImageDraw.Draw(overlay)
 # thin framing corners, subtle silver vertical accents, unobtrusive
 af=smooth(.3,1.3,t)*.45
 m=s*.045;z=s*.035
 for x,y,dx,dy in [(m,m,1,1),(w-m,m,-1,1),(m,h-m,1,-1),(w-m,h-m,-1,-1)]:
  drawline(d,[(x+dx*z,y),(x,y),(x,y+dy*z)],MUTE,.45*af,1)
 # visual node motif survives transition and becomes institutional logotype
 f=smooth(6.7,7.85,t);ty=h*(.30 if w>h else .35)
 if f>0:
  centre=(w/2,ty-h*.108)
  r=s*.040
  ring(d,centre,r,SIL,.75*f,1);ring(d,centre,r*1.24,MUTE,.54*f,1)
  for j in range(6):
   angle=math.pi*j/3;xy=(centre[0]+math.cos(angle)*r*.75,centre[1]+math.sin(angle)*r*.75)
   drawline(d,[centre,xy],SIL,.63*f,1);d.ellipse((xy[0]-1.8,xy[1]-1.8,xy[0]+1.8,xy[1]+1.8),fill=c(CHALK,.9*f))
  d.ellipse((centre[0]-2,centre[1]-2,centre[0]+2,centre[1]+2),fill=c(CHALK,.9*f))
  if w>h:
   fs=s*.082;ff=font(SERIF,fs); title(d,(w/2,ty),'Spencer-Morais Node',ff,CHALK,f)
   suby=ty+h*.087
  else:
   fs=s*.092;ff=font(SERIF,fs);title(d,(w/2,ty),'Spencer-Morais',ff,CHALK,f)
   title(d,(w/2,ty+h*.059),'Node',ff,CHALK,f);suby=ty+h*.122
  linew=w*(.50 if w>h else .76);ly=suby-h*.029
  # true silver hairline gradient, echoing Casa rule
  stops=[(0,(102,124,132)),(.25,(209,220,224)),(.42,(247,250,251)),(.55,(159,177,184)),(.70,(219,230,232)),(1,(113,135,143))]
  for ix in range(int(linew)):
   u=ix/max(1,linew);seg=next(j for j in range(len(stops)-1) if u<=stops[j+1][0]);a1,col1=stops[seg];a2,col2=stops[seg+1];v=(u-a1)/(a2-a1);co=tuple(int(col1[k]+(col2[k]-col1[k])*v) for k in range(3));d.point((int(w/2-linew/2+ix),int(ly)),fill=c(co,f))
  tracked(d,(w/2,suby),'STRATAMESH LAB',font(SANS,s*.021),SIL,.90*f,s*.007)
 # opening from black, final hold (no fade to black so transition to site feels clean)
 im=Image.alpha_composite(im,overlay).convert('RGB')
 return Image.blend(Image.new('RGB',(w,h),(12,18,20)),im,smooth(0,.55,t))
def render(w,h,name):
 base=bg(w,h);out=ROOT/(name+'.mp4')
 cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','24','-i','-','-an','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for i in range(240):
  im=frame(w,h,i/24,base)
  if i==216:im.save(ROOT/(name+'.jpg'),quality=92,optimize=True)
  p.stdin.write(im.tobytes())
 p.stdin.close();assert p.wait()==0
 print(out, out.stat().st_size, flush=True)
if __name__=='__main__':
 for w,h,name in [(1280,720,'spencer-morais-node-intro-desktop'),(720,1280,'spencer-morais-node-intro-portrait')]:render(w,h,name)
