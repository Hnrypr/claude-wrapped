// Gemeinsame Effekte: Marmor-Verlauf + Ringe + Korn (Canvas, deterministisch)
function hash(x,y){let h=Math.sin(x*127.1+y*311.7)*43758.5453;return h-Math.floor(h)}
function vn(x,y){const xi=Math.floor(x),yi=Math.floor(y),xf=x-xi,yf=y-yi;const u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf);
 const a=hash(xi,yi),b=hash(xi+1,yi),c=hash(xi,yi+1),d=hash(xi+1,yi+1);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v}
function fbm(x,y){let s=0,a=.5;for(let i=0;i<4;i++){s+=a*vn(x,y);x=x*2.02+11.3;y=y*2.02+7.7;a*=.5}return s/.9375}
function hex(h){return[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)]}
function ramp(stops,t){t=Math.max(0,Math.min(1,t));for(let i=1;i<stops.length;i++){if(t<=stops[i][0]){const[a,ca]=stops[i-1],[b,cb]=stops[i];let k=(t-a)/(b-a);k=k*k*(3-2*k);return[ca[0]+(cb[0]-ca[0])*k,ca[1]+(cb[1]-ca[1])*k,ca[2]+(cb[2]-ca[2])*k]}}return stops[stops.length-1][1]}
const MARBLE=[[0,'#0b0820'],[.16,'#19125c'],[.30,'#4a39d8'],[.42,'#8eaefc'],[.50,'#cdeedd'],[.545,'#6c981b'],[.59,'#c6eec2'],[.70,'#e8f5cc'],[.82,'#f7d48c'],[1,'#f3b55c']].map(([t,c])=>[t,hex(c)]);
function marble(cv,o={}){const W=cv.width,H=cv.height,ctx=cv.getContext('2d'),im=ctx.createImageData(W,H),d=im.data;
 const sc=o.scale||2.4,ang=o.angle??-0.5,seed=o.seed||0,ca=Math.cos(ang),sa=Math.sin(ang),R=new Float32Array(W*H);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){let u=x/W*sc*(W/H),v=y/H*sc;let px=(u*ca-v*sa)*.38+seed,py=(u*sa+v*ca)*1.35+seed*1.7;
  const qx=fbm(px+1.7,py+9.2),qy=fbm(px+8.3,py+2.8);R[y*W+x]=fbm(px+3.2*qx,py+3.2*qy+.5*Math.sin(px*2.2))}
 const srt=Float32Array.from(R).sort(),lo=srt[Math.floor(srt.length*(o.plo??.02))],hi=srt[Math.floor(srt.length*(o.phi??.985))];
 for(let i=0;i<W*H;i++){const tm=o.tmin||0;const c=ramp(MARBLE,tm+(1-tm)*Math.max(0,(R[i]-lo)/(hi-lo)));const g=(Math.random()-.5)*(o.grain??46);d[i*4]=c[0]+g;d[i*4+1]=c[1]+g;d[i*4+2]=c[2]+g;d[i*4+3]=255}
 ctx.putImageData(im,0,0)}
const RING=[[0,'#000000'],[.12,'#2f6a22'],[.25,'#86bd4c'],[.40,'#eda658'],[.55,'#ea8490'],[.70,'#7f74ee'],[.85,'#2c2a8f'],[1,'#000000']].map(([t,c])=>[t,hex(c)]);
// Ringe: konzentrische Ovale um (cx,cy), innen schwarz, Bandbreite bw (in Radius-Einheiten)
function rings(cv,o={}){const W=cv.width,H=cv.height,ctx=cv.getContext('2d'),im=ctx.createImageData(W,H),d=im.data;
 const cx=(o.cx??.5)*W,cy=(o.cy??.5)*H,ax=(o.ax??.62)*W,ay=(o.ay??.30)*H,bw=o.bw??.55,rep=o.repeat??1,glow=o.glow??[40,60,10];
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const dx=(x-cx)/ax,dy=(y-cy)/ay;let r=Math.sqrt(dx*dx+dy*dy);
  r+= (o.wob??.22)*(fbm(x/W*1.8+3,y/H*1.8+5)-.5)+.05*Math.sin(Math.atan2(dy,dx)*3+1.3);
  let t=(r-1)/bw;let c;if(t<0)c=[0,0,0];else{if(rep>1&&t<rep)t=t%1;c=ramp(RING,t)}
  // dunkel-olivgrüner Schimmer zum Rand
  const e=Math.max(0,r-1-bw*rep),k=Math.min(1,e*.9)*.55;c=[c[0]+glow[0]*k,c[1]+glow[1]*k,c[2]+glow[2]*k];
  const g=(Math.random()-.5)*(o.grain??40);const i=(y*W+x)*4;d[i]=c[0]+g;d[i+1]=c[1]+g;d[i+2]=c[2]+g;d[i+3]=255}
 ctx.putImageData(im,0,0)}
