// Alat gambar dasar (dipakai semua part)
const O="#3a1f3d",W=540,H=960,cv=document.getElementById('c'),c=cv.getContext('2d',{alpha:false});
const {sin,cos,PI,abs,min,max,floor,exp}=Math;
const cl=(x,a=0,b=1)=>min(b,max(a,x)),ss=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*t*(t*(t*6-15)+10)},lerp=(a,b,t)=>a+(b-a)*t;
const back=(a,b,t)=>{t=cl((t-a)/(b-a));const k=1.9;return 1+(k+1)*(t-1)**3+k*(t-1)**2},rnd=i=>{const x=sin(i*127.1+11.7)*43758.5453;return x-floor(x)};
let T,t=0,f=0;
function paint(p,fl,sw,st=O){if(fl&&fl!=="none"){c.fillStyle=fl;c.fill(p)}if(sw){c.strokeStyle=st;c.lineWidth=sw;c.lineCap=c.lineJoin='round';c.stroke(p)}}
const el=(x,y,rx,ry,fl,sw=5,st)=>{const p=new Path2D;p.ellipse(x,y,max(.1,rx),max(.1,ry),0,0,7);paint(p,fl,sw,st)};
const rc=(x,y,w,h,fl,r=4,sw=5,st)=>{const p=new Path2D;p.roundRect(x,y,w,h,r);paint(p,fl,sw,st)};
const cache={},pa=(d,fl="none",sw=5,st=O)=>paint(cache[d]||(Object.keys(cache).length<4000?cache[d]=new Path2D(d):new Path2D(d)),fl,sw,st);
const tx=(s,x,y,z,fl=O,ol=0,al='center')=>{c.font=`bold ${z}px "DejaVu Sans"`;c.textAlign=al;c.textBaseline='alphabetic';if(ol){c.lineJoin='round';c.lineWidth=ol;c.strokeStyle=O;c.strokeText(s,x,y)}c.fillStyle=fl;c.fillText(s,x,y)};
const g=(x,y,k,r,fn,ky)=>{c.save();c.translate(x,y);c.rotate((r||0)*PI/180);c.scale(k,ky??k);fn();c.restore()};
const al=(a,fn)=>{c.save();c.globalAlpha*=cl(a);fn();c.restore()};
const limb=(d,col,w)=>{const p=new Path2D(d);paint(p,0,w+10);paint(p,0,w,col)};
const glow=(x,y,r,a=1,col='255,214,110')=>{const q=c.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,`rgba(255,244,190,${.95*a})`);q.addColorStop(.4,`rgba(${col},${.45*a})`);q.addColorStop(1,`rgba(${col},0)`);c.fillStyle=q;c.fillRect(x-r,y-r,2*r,2*r)};
const tint=(col)=>{c.fillStyle=col;c.fillRect(-700,-700,2000,2500)};
const _talk=w=>{const s=T.segments.find(s=>s.who===w&&t>=s.start-.03&&t<=s.end+.03);return s?cl((T.env[f]||0)/.13):0};
const blink=s=>{const p=(t+s*1.37)%3.1;return p<.13?1-abs(p-.065)/.065:0};

function face(m,l,tk,bl){const X=l*7,sh=1-bl;
 const eyes=(ry=17,p=8,py=0)=>{for(const x of[-23,23]){if(bl>.55){pa(`M${x+l*5-13} -304 q13 6 26 0`,"none",5);continue}
  el(x+l*5,-306,14,ry*max(.3,sh),"#fff",4);c.fillStyle=O;c.beginPath();c.arc(x+l*11,-306+py,p,0,7);c.fill();c.fillStyle="#fff";c.beginPath();c.arc(x+l*11+3,-309+py,2.5,0,7);c.fill()}};
 const br=(a,b,y=-334)=>pa(`M${-38+l*5} ${y+a} L${-12+l*5} ${y+b} M${38+l*5} ${y+a} L${12+l*5} ${y+b}`,"none",7);
 const mouth=(d)=>{if(tk>.12){const h=5+tk*15;el(X,-262+h*.3,13+tk*5,h,"#8c2340",4);if(tk>.45){c.fillStyle="#fff";c.fillRect(X-9,-262+h*.3-h+3,18,4)}}else pa(d,"none",5)};
 if(m=="sad"){eyes(15,8,4);br(4,-7);mouth(`M${X-15} -258 Q${X} -272 ${X+15} -258`)}
 if(m=="laugh"||m=="chew"){pa(`M${-38+X} -300 q14 -18 28 0 M${10+X} -300 q14 -18 28 0`,"none",6);br(-6,-10);
  if(m=="chew"){const k=sin(t*16);el(X-26,-268,17+k*3,15,"#d79a68",0);el(X+28,-268,18-k*3,16,"#d79a68",0);pa(`M${X-13} ${-260+k*2} q7 ${-6*k} 13 0 t13 0`,"none",5)}
  else{const o=tk>.05?.35+tk*.65:.75+.25*sin(t*22);c.save();c.translate(X,-281);c.scale(1,o);pa("M-28 2 Q0 -5 28 2 Q24 43 0 43 Q-24 43 -28 2z","#8c2340",5);pa("M-15 36 Q0 21 15 36 Q0 45 -15 36z","#f27c8b",0);pa("M-23 4 Q0 -1 23 4 L20 12 L-20 12z","#fff",0);c.restore()}}
 if(m=="shock"){eyes(21,6);br(-8,-10);tk>.12?mouth(""):el(X,-256,10,13,"#8c2340",4)}
 if(m=="calm"){eyes(15,8);br(0,0);mouth(`M${X-13} -263 Q${X} -254 ${X+13} -263`)}
 if(m=="flat"){eyes(15,8);br(0,0);mouth(`M${X-12} -260 h24`)}
 if(m=="hold"){eyes(13,8,1);br(-7,5,-328);mouth(`M${X-14} -260 q7 -6 14 0 t14 0`)}
 if(m=="ask"){eyes(17,8);br(-3,-9);mouth(`M${X-12} -261 Q${X} -256 ${X+12} -262`)}
 if(m=="whisper"){eyes(12,7);br(-4,3);tk>.05?el(X+6,-260,7+tk*4,5+tk*8,"#8c2340",4):pa(`M${X-10} -260 h20`,"none",5)}
 if(m=="old"){pa(`M${-36+X} -304 q13 10 26 0 M${10+X} -304 q13 10 26 0`,"none",5)}
}
const shadow=(x,y,rx=95)=>al(.28,()=>el(x,y,rx,rx*.16,"#2a1030",0));
function tin(lid=true){rc(-55,-80,110,80,"#b5553c",7);rc(-55,-58,110,38,"#e3c07a",0,4);tx("BISKUIT",0,-33,15,"#8a3322");al(.75,()=>{for(const[x,y,a,b]of[[-42,-68,12,6],[36,-10,16,7],[-30,-14,9,5],[44,-50,7,12],[-50,-38,5,12]])el(x,y,a,b,"#7a3a1d",0)});if(lid)tinlid()}
function tinlid(){rc(-61,-98,122,24,"#a34a35",7);pa("M-48 -87 h34 M8 -84 h20",0,4,"#d98a4e")}
const note=()=>{rc(-26,-14,52,28,"#e8707a",3,4);el(0,0,8,8,"#ffd9d0",3)};
const stack=n=>{for(let i=0;i<n;i++){const d=i*7%5-2;rc(-38+d,-20-i*18,76,18,"#e8707a",2,4);rc(-9+d,-20-i*18,18,18,"#fff3df",0,3)}};
function key(no="17"){const k="#c9963d";pa("M-20 0 H190 V44 H168 V22 H150 V40 H128 V0",k,8);rc(-26,-13,222,26,k,6,8);el(-90,0,72,68,k,8);el(-90,0,46,43,"#f4dca0",7);tx(no,-90,18,50,"#6b2d1e");pa("M20 -5 h60 M-140 -30 q14 -22 34 -26",0,7,"#ffeebb");al(.7,()=>{el(110,5,16,5,"#8d4a22",0);el(-50,48,12,6,"#8d4a22",0)})}
function room(a="#f0c98d",b="#e5b877",fl="#a9654a",hy=640){c.fillStyle=a;c.fillRect(-500,-500,1540,hy+500);c.fillStyle=b;al(.5,()=>{for(let x=-480;x<1040;x+=60)c.fillRect(x,-500,30,hy+500)});c.fillStyle=fl;c.fillRect(-500,hy,1540,900);
 al(.35,()=>{for(let x=-2400;x<3000;x+=110){const k=.448;pa(`M${270+(x-270)*k|0} ${hy} L${x+(x-270)*.35|0} 1150`,0,3)}for(const y of[.12,.32,.62,1])pa(`M-500 ${hy+(960-hy)*y|0} H1040`,0,3)});rc(-500,hy-22,1540,24,"#8a4c3a",0)}
function win(x,y,w,h,n){rc(x-8,y-8,w+16,h+16,"#8a4c3a");rc(x,y,w,h,n?"#26346b":"#a5dff0",0);c.save();c.beginPath();c.rect(x,y,w,h);c.clip();
 if(n){el(x+w*.68,y+h*.3,24,24,"#fff2c4",0);el(x+w*.68-10,y+h*.3-6,21,21,"#26346b",0);[[.15,.2],[.3,.5],[.2,.75],[.8,.7],[.42,.14]].forEach(([a,b],i)=>al(.5+.5*sin(t*3+i*2),()=>el(x+w*a,y+h*b,2.5,2.5,"#fff",0)))}
 else{const d=(t*6)%(w*1.6);pa(`M${x} ${y+h} V${y+h*.7} Q${x+w*.3} ${y+h*.5} ${x+w*.55} ${y+h*.72} Q${x+w*.8} ${y+h*.55} ${x+w} ${y+h*.7} V${y+h}z`,"#6fb36b",4);el(x-w*.2+d,y+h*.25,w*.2,10,"#fff",0)}
 c.restore();pa(`M${x+w/2} ${y} V${y+h} M${x} ${y+h/2} H${x+w}`,0,9,"#8a4c3a")}
function portrait(x,y,k=1){g(x,y,k,0,()=>{rc(-62,-76,124,152,"#8a5a2b");rc(-48,-62,96,124,"#bfd9c8",0);c.save();c.beginPath();c.rect(-46,-60,92,120);c.clip();c.translate(0,134);c.scale(.46,.46);orang("bapak",{m:"old",legs:false,still:1});c.restore()})}
function plant(x,y,k=1){g(x,y,k,0,()=>{for(const[a,b]of[[-45,-120],[45,-125],[-22,-165],[22,-170],[0,-185]]){const s=sin(t*1.3+a)*3;pa(`M0 -50 Q${a*1.2-16} ${b+10} ${(a*1.7+s).toFixed(1)} ${b} Q${a*.8+18} ${b+50} 0 -50z`,"#4f9a68")}pa("M-34 -52 H34 L26 0 H-26z","#d9764a")})}
const table=(x,y,w,h)=>{rc(x+16,y+20,22,h,"#8f5236");rc(x+w-38,y+20,22,h,"#8f5236");rc(x,y,w,26,"#a9663f",6)};
const hand=(x,y,rx=16,col="#c98a5b")=>el(x,y,rx,rx*.94,col);
const catalog=()=>{rc(-52,-36,104,72,"#fff",3);rc(-44,-28,88,40,"#8fd0e8",0,3);pa("M-32 6 q2 -14 14 -14 l8 -10 h22 l10 11 q12 2 11 13z","#d9503f",4);el(-16,7,7,7,O,2);el(16,7,7,7,O,2);tx("KATALOG MOBIL",0,29,10)};
const HA=(s,x,y,z,r,a)=>{const k=back(a,a+.18,t);if(t>a&&t<a+1.5)al(1-ss(a+1.1,a+1.5,t),()=>g(x+sin(t*18+x)*3,y-(t-a)*18,max(0,k),r,()=>tx(s,0,0,z,"#fff",12)))};
function burst(col="#ffd9a0",a0=0){al(.35,()=>{for(let i=0;i<24;i+=1){const a=i*PI/12+t*.12+a0;c.fillStyle=col;c.beginPath();c.moveTo(270,480);c.lineTo(270+1500*cos(a),480+1500*sin(a));c.lineTo(270+1500*cos(a+.12),480+1500*sin(a+.12));c.fill()}})}
function door(x,y,w,h,col,open=0,inside){rc(x-12,y-12,w+24,h+12,"#5b3526",4);rc(x,y,w,h,"#120d2a",0);if(inside){c.save();c.beginPath();c.rect(x,y,w,h);c.clip();inside();c.restore()}const k=1-open*.75;c.save();c.translate(x,y);c.transform(k,-open*.09,0,1,0,0);rc(0,0,w,h,col,2);rc(w*.16,h*.08,w*.68,h*.34,"rgba(0,0,0,.12)",3,4);rc(w*.16,h*.54,w*.68,h*.36,"rgba(0,0,0,.12)",3,4);el(w*.88,h*.48,7,7,"#e8b84a",4);el(w*.88,h*.53,3.5,5,O,0);c.restore()}

