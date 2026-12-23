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
const talk=w=>{const s=T.segments.find(s=>s.who===w&&t>=s.start-.03&&t<=s.end+.03);return s?cl((T.env[f]||0)/.13):0};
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
const CC={bayu:["#c98a5b","#5fa08c","#54678f"],raka:["#d79a68","#f4efe6","#2c2f4a"],law:["#e0ab7c","#3f4b63","#333c52"],bapak:["#bd8157","#e9d9ad","#7a5a48"]};
function person(who,o={}){const{m="calm",look=0,L=[-75,-120],R=[75,-120],eL,eR,legs=true,front="",hr=0,seed=0,glasses="up",mouthOpen=0,still=0,hold}=o;
 const[sk,sh,tr]=CC[who],tk=talk(who=='law'?'pengacara':who),bl=who=="bapak"?0:(still?0:blink(seed+who.length)),br=still?0:sin(t*2.6+seed)*1.0;
 if(legs){limb("M-24 -115 L-26 -14",tr,34);limb("M24 -115 L26 -14",tr,34);
  for(const x of[-32,32]){if(who=="bayu"){el(x,-6,27,10,sk);pa(`M${x-24} 4 h48`,0,9,"#d9503f");pa(`M${x-10} -4 L${x+(x>0?6:-6)} -16 L${x+12} -4`,0,5,"#d9503f")}else pa(`M${x-26} 4 q0 -22 26 -22 q26 0 26 22z`,"#241a2e")}}
 c.save();c.translate(0,-br*1.2);
 const arm=(sx,h,e)=>{const[ex,ey]=e||[(sx+h[0])/2+(sx>0?18:-18),(-205+h[1])/2+8];const d=`M${sx} -205 Q${ex} ${ey} ${h[0]} ${h[1]}`;limb(d,who=="bayu"?sk:sh,24);
  if(who=="bayu"){const q=.4,a=(1-q)**2,b=2*q*(1-q),k=q*q,q1=.2;limb(`M${sx} -205 Q${lerp(sx,ex,q)} ${lerp(-205,ey,q)} ${a*sx+b*ex+k*h[0]} ${a*-205+b*ey+k*h[1]}`,sh,30)}
  el(h[0],h[1],16,15,sk)};
 const bL=()=>arm(-46,L,eL),bR=()=>arm(46,R,eR);
 if(!front.includes("L"))bL();if(!front.includes("R"))bR();
 pa("M-56 -205 Q-54 -228 -26 -230 L26 -230 Q54 -228 56 -205 L52 -108 Q0 -96 -52 -108z",sh);
 if(who=="bayu"){pa("M-20 -230 Q0 -208 20 -230",sk);pa("M-49 -160 H49 M-50 -146 H50",0,5,"#e9e2c6");pa("M22 -118 l10 -8 l8 10",0,3)}
 if(who=="raka"){pa("M-20 -231 L0 -190 L20 -231z",sk);pa("M-20 -231 L-26 -210 L0 -190 L26 -210 L20 -231");pa("M0 -190 V-104",0,4);pa("M-14 -222 Q0 -186 14 -222",0,6,"#f0b429");rc(-53,-116,106,14,"#6b3a2a",3,4);rc(-10,-118,20,18,"#f0b429",3,4)}
 if(who=="law"){pa("M-20 -231 L0 -165 L20 -231z","#fff");pa("M-6 -226 H6 L9 -185 L0 -172 L-9 -185z","#b23a48",4);pa("M-20 -231 L-30 -200 L0 -160 L30 -200 L20 -231 M0 -160 V-104")}
 if(who=="bapak"){pa("M0 -228 V-104",0,4);pa("M-16 -230 L0 -214 L16 -230");for(const y of[-195,-165,-135])el(0,y,3.5,3.5,O,0)}
 if(o.mid)o.mid();
 c.save();c.translate(0,-230);c.rotate((hr+(still?0:sin(t*1.7+seed*2)*1.3+tk*sin(t*9)*1.6))*PI/180);c.translate(0,230-br*1.3);
 el(-63,-296,13,16,sk);el(63,-296,13,16,sk);
 pa("M-62 -300 C-64 -372 -36 -386 0 -386 C36 -386 64 -372 62 -300 C62 -250 40 -226 0 -226 C-40 -226 -62 -250 -62 -300z",sk);
 al(.35,()=>{el(-38+look*6,-275,11,7,"#e0604f",0);el(38+look*6,-275,11,7,"#e0604f",0)});
 if(who=="bayu")pa("M-66 -312 C-84 -350 -66 -388 -40 -392 L-46 -412 L-18 -399 L-8 -424 L10 -401 L36 -416 L38 -393 C68 -386 78 -350 65 -312 L54 -342 L38 -350 L26 -338 L8 -354 L-10 -338 L-26 -352 L-44 -336z","#33222e");
 if(who=="raka"){pa("M-65 -308 C-76 -360 -54 -406 4 -406 C62 -406 76 -360 65 -308 L58 -336 C40 -362 0 -350 -40 -364 L-58 -334z","#1f1a2b");pa("M-38 -380 Q0 -396 42 -378",0,5,"#7d7597")}
 if(who=="law")pa("M-65 -300 C-76 -350 -50 -398 0 -398 C50 -398 76 -350 65 -300 L55 -338 C20 -366 -10 -340 -52 -346z","#6d6670");
 if(who=="bapak"){pa("M-64 -330 C-62 -400 62 -400 64 -330 Q0 -350 -64 -330z","#2b2438");pa("M-64 -322 q-6 20 0 34 M64 -322 q6 20 0 34",0,11,"#e8e4e0")}
 face(m,look,tk,bl);
 if(who=="law"){for(const x of[-24,24]){al(.15,()=>el(x+look*5,-305,21,20,"#fff",0));el(x+look*5,-305,21,20)}pa(`M${-4+look*5} -305 h8`)}
 if(who=="bapak"){const h=mouthOpen;if(h>.1)el(look*7,-256,9,3+h*8,"#8c2340",4);else pa(`M${look*7-14} -257 q14 9 28 0`,0,4);pa(`M${-24+look*7} -270 q12 -12 24 -2 q12 -10 24 2 q-12 6 -24 2 q-12 4 -24 -2z`,"#efebe6",4)}
 if(who=="raka"){const y=glasses=="up"?-352:-316;pa(`M-48 ${y} h42 q0 30 -21 30 q-21 0 -21 -30z M6 ${y} h42 q0 30 -21 30 q-21 0 -21 -30z M-6 ${y+4} h12`,"#1a1530");pa(`M-38 ${y+6} l10 0 M16 ${y+6} l10 0`,0,4,"#b7b0e0")}
 pa(`M${look*9-3} -286 q9 9 -3 11`,0,4);c.restore();
 if(front.includes("L"))bL();if(front.includes("R"))bR();if(hold)hold();c.restore()}
const shadow=(x,y,rx=95)=>al(.28,()=>el(x,y,rx,rx*.16,"#2a1030",0));
function tin(lid=true){rc(-55,-80,110,80,"#b5553c",7);rc(-55,-58,110,38,"#e3c07a",0,4);tx("BISKUIT",0,-33,15,"#8a3322");al(.75,()=>{for(const[x,y,a,b]of[[-42,-68,12,6],[36,-10,16,7],[-30,-14,9,5],[44,-50,7,12],[-50,-38,5,12]])el(x,y,a,b,"#7a3a1d",0)});if(lid)tinlid()}
function tinlid(){rc(-61,-98,122,24,"#a34a35",7);pa("M-48 -87 h34 M8 -84 h20",0,4,"#d98a4e")}
const note=()=>{rc(-26,-14,52,28,"#e8707a",3,4);el(0,0,8,8,"#ffd9d0",3)};
const stack=n=>{for(let i=0;i<n;i++){const d=i*7%5-2;rc(-38+d,-20-i*18,76,18,"#e8707a",2,4);rc(-9+d,-20-i*18,18,18,"#fff3df",0,3)}};
function key(){const k="#c9963d";pa("M-20 0 H190 V44 H168 V22 H150 V40 H128 V0",k,8);rc(-26,-13,222,26,k,6,8);el(-90,0,72,68,k,8);el(-90,0,46,43,"#f4dca0",7);tx("17",-90,18,50,"#6b2d1e");pa("M20 -5 h60 M-140 -30 q14 -22 34 -26",0,7,"#ffeebb");al(.7,()=>{el(110,5,16,5,"#8d4a22",0);el(-50,48,12,6,"#8d4a22",0)})}
function room(a="#f0c98d",b="#e5b877",fl="#a9654a",hy=640){c.fillStyle=a;c.fillRect(-500,-500,1540,hy+500);c.fillStyle=b;al(.5,()=>{for(let x=-480;x<1040;x+=60)c.fillRect(x,-500,30,hy+500)});c.fillStyle=fl;c.fillRect(-500,hy,1540,900);
 al(.35,()=>{for(let x=-2400;x<3000;x+=110){const k=.448;pa(`M${270+(x-270)*k|0} ${hy} L${x+(x-270)*.35|0} 1150`,0,3)}for(const y of[.12,.32,.62,1])pa(`M-500 ${hy+(960-hy)*y|0} H1040`,0,3)});rc(-500,hy-22,1540,24,"#8a4c3a",0)}
function win(x,y,w,h,n){rc(x-8,y-8,w+16,h+16,"#8a4c3a");rc(x,y,w,h,n?"#26346b":"#a5dff0",0);c.save();c.beginPath();c.rect(x,y,w,h);c.clip();
 if(n){el(x+w*.68,y+h*.3,24,24,"#fff2c4",0);el(x+w*.68-10,y+h*.3-6,21,21,"#26346b",0);[[.15,.2],[.3,.5],[.2,.75],[.8,.7],[.42,.14]].forEach(([a,b],i)=>al(.5+.5*sin(t*3+i*2),()=>el(x+w*a,y+h*b,2.5,2.5,"#fff",0)))}
 else{const d=(t*6)%(w*1.6);pa(`M${x} ${y+h} V${y+h*.7} Q${x+w*.3} ${y+h*.5} ${x+w*.55} ${y+h*.72} Q${x+w*.8} ${y+h*.55} ${x+w} ${y+h*.7} V${y+h}z`,"#6fb36b",4);el(x-w*.2+d,y+h*.25,w*.2,10,"#fff",0)}
 c.restore();pa(`M${x+w/2} ${y} V${y+h} M${x} ${y+h/2} H${x+w}`,0,9,"#8a4c3a")}
function portrait(x,y,k=1){g(x,y,k,0,()=>{rc(-62,-76,124,152,"#8a5a2b");rc(-48,-62,96,124,"#bfd9c8",0);c.save();c.beginPath();c.rect(-46,-60,92,120);c.clip();c.translate(0,134);c.scale(.46,.46);person("bapak",{m:"old",legs:false,still:1});c.restore()})}
function plant(x,y,k=1){g(x,y,k,0,()=>{for(const[a,b]of[[-45,-120],[45,-125],[-22,-165],[22,-170],[0,-185]]){const s=sin(t*1.3+a)*3;pa(`M0 -50 Q${a*1.2-16} ${b+10} ${(a*1.7+s).toFixed(1)} ${b} Q${a*.8+18} ${b+50} 0 -50z`,"#4f9a68")}pa("M-34 -52 H34 L26 0 H-26z","#d9764a")})}
const table=(x,y,w,h)=>{rc(x+16,y+20,22,h,"#8f5236");rc(x+w-38,y+20,22,h,"#8f5236");rc(x,y,w,26,"#a9663f",6)};
const hand=(x,y,rx=16,col="#c98a5b")=>el(x,y,rx,rx*.94,col);
const catalog=()=>{rc(-52,-36,104,72,"#fff",3);rc(-44,-28,88,40,"#8fd0e8",0,3);pa("M-32 6 q2 -14 14 -14 l8 -10 h22 l10 11 q12 2 11 13z","#d9503f",4);el(-16,7,7,7,O,2);el(16,7,7,7,O,2);tx("KATALOG MOBIL",0,29,10)};
const HA=(s,x,y,z,r,a)=>{const k=back(a,a+.18,t);if(t>a&&t<a+1.5)al(1-ss(a+1.1,a+1.5,t),()=>g(x+sin(t*18+x)*3,y-(t-a)*18,max(0,k),r,()=>tx(s,0,0,z,"#fff",12)))};
function burst(col="#ffd9a0",a0=0){al(.35,()=>{for(let i=0;i<24;i+=1){const a=i*PI/12+t*.12+a0;c.fillStyle=col;c.beginPath();c.moveTo(270,480);c.lineTo(270+1500*cos(a),480+1500*sin(a));c.lineTo(270+1500*cos(a+.12),480+1500*sin(a+.12));c.fill()}})}
function door(x,y,w,h,col,open=0,inside){rc(x-12,y-12,w+24,h+12,"#5b3526",4);rc(x,y,w,h,"#120d2a",0);if(inside){c.save();c.beginPath();c.rect(x,y,w,h);c.clip();inside();c.restore()}const k=1-open*.75;c.save();c.translate(x,y);c.transform(k,-open*.09,0,1,0,0);rc(0,0,w,h,col,2);rc(w*.16,h*.08,w*.68,h*.34,"rgba(0,0,0,.12)",3,4);rc(w*.16,h*.54,w*.68,h*.36,"rgba(0,0,0,.12)",3,4);el(w*.88,h*.48,7,7,"#e8b84a",4);el(w*.88,h*.53,3.5,5,O,0);c.restore()}

// ---- camera ----
function cam(K){let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const a=K[i],b=K[i+1]||a,k=b[0]>a[0]?ss(a[0],b[0],t):0,v=[1,2,3,4].map(j=>lerp(a[j]||0,b[j]||0,k));return v}
let shake=0;
function view([x,y,z,r],t0){const p=1+.045*exp(-(t-t0)*7);const s=shake*(f%2?1:-1);c.translate(270+s,480-s*.6);c.rotate(r*PI/180);c.scale(z*p,z*p);c.translate(-x+sin(t*.9)*1.5,-y+cos(t*.7)*2)}
const kick=(a,A=9)=>{if(t>=a&&t<a+.35)shake+=A*exp(-(t-a)*12)};

const SH=[
[0,()=>{ // hook
 view(cam([[0,175,560,1.42,-2],[3.0,185,570,1.3,1],[3.65,415,620,1.55,0],[6.1,415,640,1.85,1.5]]),-9);
 room();win(60,170,150,190);portrait(400,250,1.05);plant(505,650,.8);shadow(165,815,110);shadow(400,850,90);
 g(48,800,1,0,()=>stack(9));g(285,770,.9,0,()=>stack(6));
 const b=abs(sin(t*6.5)),w=sin(t*13)*14;
 g(165,805-b*16,1.12,sin(t*6.5)*2.5,()=>person("raka",{m:"laugh",L:[-90+w,-330],R:[92+w,-335],eL:[-105,-250],eR:[108,-250],front:"LR",seed:1}));
 g(105,880,1.05,0,()=>stack(4));g(205,890,1.05,0,()=>stack(3));
 for(let i=0;i<26;i++){const sp=170+rnd(i)*120,y=((rnd(i+50)*1000+t*sp)%1000)-60,x=-10+rnd(i+9)*330+sin(t*3+i)*22;if(y<800)g(x,y,.8,sin(t*4+i*2)*50,note,.8*(.35+.65*abs(cos(t*5+i))))}
 g(415,850,1.02,0,()=>person("bayu",{m:"sad",look:t<3.6?-1:(t>4.6?0:-.3),L:[-32,-140],R:[32,-140],eL:[-88,-150],eR:[88,-150],hr:4,seed:2,hold:()=>{g(0,-116,.82,sin(t*2)*1.5,()=>tin());hand(-46,-140);hand(46,-140)}}));
 if(t>4.7)for(let i=0;i<4;i++){const a=4.75+i*.22,d=t-a;if(d>0&&d<.8)g(385+i*18,735+d*d*260,1,d*300,()=>pa("M-6 0 L0 -5 L7 1 L1 5z","#7a3a1d",3))}
 if(t>3.4){const a=t*5;g(415+cos(a)*62,640+sin(a*1.7)*26,1,0,()=>{el(0,0,5,4,O,0);al(.6,()=>{el(-4,-5-sin(t*60)*2,5,3,"#fff",2);el(4,-5+sin(t*60)*2,5,3,"#fff",2)})})}
}],
[6.05,()=>{ // merawat
 view(cam([[6.05,270,600,1.12,0],[9.6,262,590,1.2,-1]]),6.05);
 room("#f3b98a","#eaa574","#935740");win(330,150,150,200);al(.28,()=>pa("M330 150 L480 150 L330 1100 L-100 1100z","#ffe9a8",0));
 // kalender
 rc(55,170,130,120,"#fff8e8",5);rc(55,170,130,34,"#d9503f",5);tx("TAHUN KE",120,194,17,"#fff");
 const y=t<7.35?1:t<7.75?2:3;tx(String(y),120,276,66,O);for(const a of[7.35,7.75]){const d=(t-a)/.35;if(d>0&&d<1)al(1-d,()=>g(120+d*60,245+d*150,1,d*50,()=>{rc(-62,-38,124,76,"#fff8e8",3);tx(String(a<7.5?1:2),0,26,60)}))}
 shadow(215,850,150);rc(120,480,190,190,"#4a6d9c",16);rc(105,655,215,30,"#38547c",8);
 const c0=(t-6.05)%1.75,fe=ss(.1,.75,c0)*(1-ss(1.05,1.6,c0));
 g(215,735,1.1,0,()=>person("bapak",{m:"old",look:1,L:[-62,-105],R:[75,-120],legs:false,mouthOpen:fe,seed:3}));
 limb("M190 640 Q200 655 205 760",'#7a5a48',38);limb("M245 640 Q258 655 260 760","#7a5a48",38);for(const x of[206,264])pa(`M${x-28} 790 q0 -24 28 -24 q26 0 26 24z`,"#241a2e");
 pa("M130 610 Q215 585 305 612 L318 710 Q215 735 118 706z","#d9764a");pa("M128 640 Q215 618 310 642 M123 672 Q215 652 314 674",0,6,"#f4d9a0");
 el(120,765,72,72,0,13);el(120,765,72,72,0,3,"#b9b4c6");for(let i=0;i<8;i++){const a=i*PI/4;pa(`M120 765 L${120+68*cos(a)|0} ${765+68*sin(a)|0}`,0,3)}el(120,765,10,10,"#b9b4c6");
 shadow(425,862,95);const hx=lerp(-86,-150,fe),hy=lerp(-196,-350,fe);
 g(425,858,1.08,0,()=>person("bayu",{m:"calm",look:-1,L:[hx,hy],eL:[-92,-190],R:[-42,-152],eR:[38,-108],front:"LR",hr:-5,seed:2,hold:()=>{pa(`M${hx-6} ${hy-4} l-26 -12`,0,9);pa(`M${hx-6} ${hy-4} l-26 -12`,0,4,"#d9d4e4");el(hx-36,hy-19,11,7,"#e8e4ee",4);
  pa("M-84 -172 h62 q-4 34 -31 34 q-27 0 -31 -34z","#fff");for(let i=0;i<3;i++){const s=sin(t*4+i)*4;al(.8,()=>pa(`M${-70+i*16} -184 q${s-6} -10 0 -20 q${6-s} -10 0 -18`,0,4,"#fff"))}}}));
}],
[9.55,()=>{ // lebaran numpang makan
 view(cam([[9.55,270,560,1.05,1],[11.6,270,560,1.2,0],[13.45,262,555,1.3,-1.5]]),9.55);
 room("#9fd0b0","#8cc3a0","#8f5b45",700);
 pa("M-60 70 Q270 150 600 60",0,5);for(let i=0;i<6;i++){const x=20+i*100,y=95+18*sin(i*PI/5)+4;g(x,y,1,sin(t*2+i)*6,()=>{pa("M0 0 V22",0,4);pa("M0 20 L26 48 L0 76 L-26 48z","#a6cf4a");pa("M-13 34 L13 62 M13 34 L-13 62 M0 20 V76 M-26 48 H26",0,3,"#5c8a2c");pa("M-5 76 l-5 20 M5 76 l5 20",0,4,"#7fae35")})}
 rc(170,212,200,58,"#fff6da",6);tx("LEBARAN",270,253,34,"#3f8a5a");
 const ch=(sin(t*7)+1)/2,pk=ss(12.0,12.5,t);
 g(270,840,1.35,sin(t*7)*1.2,()=>person("raka",{m:"chew",L:[lerp(-60,-26,1-ch),lerp(-140,-250,1-ch)],R:[lerp(26,62,1-ch),lerp(-250,-140,1-ch)],eL:[-104,-150],eR:[104,-150],front:"LR",legs:false,seed:1,
  hold:()=>{const leg=(x,y,r)=>g(x,y,.9,r,()=>{pa("M0 0 V-26",0,12);pa("M0 0 V-26",0,5,"#fff");pa("M0 -18 C-24 -30 -20 -66 0 -68 C20 -66 24 -30 0 -18z","#b8692c")});leg(lerp(-60,-26,1-ch),lerp(-140,-250,1-ch)-6,-20);leg(lerp(26,62,1-ch),lerp(-250,-140,1-ch)-6,20)}}));
 rc(-200,715,940,40,"#a9663f",6);rc(-200,752,940,400,"#c95a4a",0);al(.6,()=>{for(let x=-190;x<740;x+=46)pa(`M${x} 760 l23 24 l23 -24`,0,4,"#f4d9a0")});
 const n=1+floor(cl((t-9.7)/2.6)*9);for(let i=0;i<n;i++){const d=i==n-1?back(9.7+i*.29,9.9+i*.29,t):1;el(72,706-i*13-(1-d)*40,54,13,"#fff",4);el(72,703-i*13-(1-d)*40,30,6,"#e6e0ea",0)}
 g(455,716-pk*0,1,sin(t*14)*pk*3,()=>{pa("M-66 -70 H66 L54 0 H-54z","#8d93a8");el(0,-70,66,15,"#e8a23c");el(-66,-48,10,8,0,7);el(66,-48,10,8,0,7);if(pk<.5)for(let i=0;i<3;i++)al(.7,()=>pa(`M${-24+i*24} -92 q${sin(t*4+i)*8} -14 0 -28`,0,5,"#fff"))});
 for(let i=0;i<12;i++){const d=(t*1.6+rnd(i))%1,a=-PI*rnd(i+3);el(270+cos(a)*d*130,520+sin(a)*d*50+d*d*160,3.5,3,"#fff3d8",2)}
}],
[13.4,()=>{ // wasiat
 kick(24.02,8);
 view(cam([[13.4,270,540,1.0,0],[15.7,270,520,1.12,0],[16.3,270,460,1.75,-1],[19.2,270,455,1.95,1],[19.3,150,640,1.25,0],[20.0,170,800,1.6,-1],[20.9,175,810,1.75,-1],[21.3,165,640,1.35,1],[22.8,170,630,1.5,0],[22.85,270,500,1.55,0],[24.8,270,520,1.85,-1.5],[25.1,270,540,1.02,0],[26.65,270,540,.98,0]]),t<19.3?13.4:t<22.85?19.3:t<25.1?22.85:25.1);
 const quiet=t>25.1;
 room("#dfc3a0","#d3b28a","#8f553f");win(20,150,110,180);portrait(270,190,1.15);plant(490,650,.9);
 shadow(270,650,80);const inF=t>22.85,pl=ss(23.75,24.02,t),lift=ss(22.9,23.3,t);
 g(270,700,1.0,0,()=>person("law",{m:quiet?"flat":"calm",look:quiet?0:t<19?0:.5*0,L:inF?[-48,lerp(-160,-128,pl)]:[-52,-165],R:inF?[48,lerp(-160,-128,pl)]:[52,-165],eL:[-100,-140],eR:[100,-140],seed:4,still:quiet?1:0,
  hold:()=>{if(inF)g(0,lerp(-122,-84,pl),.86,0,()=>tin());else g(0,-155,1,sin(t*2)*1,()=>{rc(-55,-60,110,84,"#fff8e4",3);tx("WASIAT",0,-36,19);pa("M-40 -20 h80 M-40 -5 h80 M-40 10 h50",0,4)})
  ;const y=inF?lerp(-156,-118,pl):-165;hand(-52,y,16,"#e0ab7c");hand(52,y,16,"#e0ab7c")}}));
 table(120,616,300,150);if(t>24.02&&t<24.5)for(let i=0;i<8;i++){const d=(t-24.02)/.48;al(1-d,()=>el(270+(i-3.5)*22*(1+d),612-d*18,9*(1-d)+2,7*(1-d)+2,"#e6cfa6",0))}
 // Raka
 const sj=t>19.95&&t<20.98;
 if(sj){const k=ss(19.95,20.2,t);shadow(150,900,140);g(120,896,1.25,0,()=>{c.scale(1,1+(1-k)*.5);limb("M-70 -14 H-6",CC.raka[2],34);pa("M-96 4 q-10 -30 12 -34 l14 10 v24z","#241a2e");limb("M50 -60 Q86 -40 112 -12","#f4efe6",26);
  pa("M-84 -34 Q-84 -104 -20 -112 Q50 -112 84 -56 L56 -26 Q10 -58 -20 -34 L-60 -12z","#f4efe6");pa("M-84 -34 Q-90 -92 -50 -104 L-18 -40 L-40 -6z",CC.raka[2]);el(92,-34,42,34,CC.raka[0]);pa("M70 -62 C96 -84 142 -66 136 -26 C120 -16 124 -52 74 -44z","#1f1a2b");pa("M66 -26 q8 -8 16 0",0,5);el(122,-8,17,11,CC.raka[0]);
  });for(let i=0;i<5;i++){const a=i*PI/4+PI;g(205,800,1,0,()=>pa(`M${cos(a)*70} ${sin(a)*50} L${cos(a)*(92+sin(t*9)*6)} ${sin(a)*70}`,0,6,"#fff0a8"))}}
 else{const up=back(20.98,21.3,t),after=t>=20.98,j=after?abs(sin((t-21)*7))*(t<22.8?10:0):0;shadow(125,900,115);
  const La=after&&!quiet&&t<22.85?[-84,-335]:[-75,-120];
  g(118,(after?lerp(960,890,up):890)-j,1.15,0,()=>person("raka",{m:t<17?"calm":quiet?"calm":"laugh",look:1,L:La,eL:La[1]<-300?[-104,-250]:undefined,R:after?[40,-150]:(t>17?[30,-190]:[75,-120]),eR:after||t>17?[100,-160]:undefined,front:"LR",seed:1,still:quiet?1:0,hold:()=>{if(after){g(26,-152,.95,8+sin(t*3)*2,catalog);hand(68,-136,16,"#d79a68")}}}))}
 shadow(425,915,95);g(425,905,1.05,0,()=>person("bayu",{m:t>23.9?"shock":t>19.3?"flat":"calm",look:t<15.9?-.3:-1,L:[-62,-108],R:[62,-108],seed:2,still:quiet?1:0}));
 if(quiet){ // cicak
  const p=(t-25.1)/1.55;g(430,lerp(330,150,p),1,sin(t*20)*8,()=>{pa("M0 34 Q14 58 -4 76",0,8);pa("M0 34 Q14 58 -4 76",0,3,"#c8b48a");const s=sin(t*20)*6;pa(`M-8 -6 L-22 ${-16+s} M8 -6 L22 ${-16-s} M-8 22 L-22 ${30-s} M8 22 L22 ${30+s}`,0,5);el(0,10,10,26,"#c8b48a",4);el(0,-22,10,11,"#c8b48a",4);el(-4,-26,2,2,O,0);el(4,-26,2,2,O,0)});
 }
}],
[26.62,()=>{ // tertawa
 const lg=t<28.05||t>30.4;if(lg)shake+=1.6;
 view(cam([[26.62,270,480,1.0,-1],[28.0,250,470,1.08,1],[29.4,240,440,1.12,-1],[31.25,265,470,1.18,-2]]),26.62);
 room("#e8a87a","#dd9465","#7d4436",760);burst();
 const b=lg?sin(t*20)*5:0;g(165,1000+b,2.0,lg?sin(t*10)*2:0,()=>person("raka",{m:"laugh",look:1,L:t>29.3?[-6,-168]:[-20,-150],eL:[-105,-140],R:t>29.4?[lerp(80,96,(sin(t*8)+1)/2),-190]:[104,-215],eR:[100,-170],front:"L",hr:-7+(lg?sin(t*10)*3:0),seed:1}));
 g(410,1090,1.6,0,()=>person("bayu",{m:"hold",look:-1,L:[-28,-140],R:[28,-140],eL:[-88,-150],eR:[88,-150],hr:4,seed:2,hold:()=>{g(0,-115,.82,0,()=>tin());hand(-46,-142);hand(46,-142)}}));
 if(t>29.35){const k=back(29.4,29.7,t);g(392,335,max(0,k)*.8,sin(t*3)*2,()=>{pa("M-105 -88 Q-120 -120 -70 -122 H80 Q118 -120 112 -70 V20 Q112 62 70 62 H-20 L-72 96 L-58 60 Q-108 60 -105 10z","#fff",6);g(0,30,.95,0,()=>{for(const[x,y]of[[-34,-92],[0,-100],[34,-92],[-18,-112],[18,-114]]){el(x,y,25,11,"#f3d9a0",4);el(x-6,y,2.5,2,"#c99a55",0);el(x+6,y-3,2.5,2,"#c99a55",0);el(x+1,y+4,2.5,2,"#c99a55",0)}tin(false)})})}
 HA("HA",100,150,54,-14,26.75);HA("HA",235,115,76,6,27.0);HA("HA",350,165,50,15,27.3);
}],
[31.25,()=>{ // kepal
 const k=ss(31.7,32.2,t);shake+=k*1.2;
 view(cam([[31.25,270,560,1.05,0],[32.72,285,600,1.32,2.5]]),31.25);
 room("#b9666a","#a9565c","#5e3340",800);burst("#e58a7a",1);
 g(250,1180,2.1,0,()=>person("bayu",{m:"hold",look:.2,L:[-75,-120],R:[75,-120],hr:-2,seed:2}));
 g(410,800,1.25*(1+k*.08),sin(t*60)*k*1.5,()=>{limb("M10 70 L20 220","#c98a5b",70);pa("M-62 -20 Q-66 -62 -30 -62 H40 Q70 -60 68 -20 V34 Q66 74 20 76 H-20 Q-62 74 -62 30z","#c98a5b",7);pa("M-30 -60 V-6 M2 -62 V-6 M34 -62 V-6",0,6);pa("M-62 0 Q-20 -14 30 4 Q44 18 24 28 Q-10 26 -30 34","#c98a5b",6)
  ;if(k>.5)for(const[a,b]of[[-95,-70],[-10,-105],[90,-80]])pa(`M${a} ${b} l${a*.18} ${b*.25}`,0,8,"#ffe9c4")});
}],
[32.72,()=>{ // bisik
 view(cam([[32.72,270,560,1.0,0],[34.9,270,590,1.12,-1],[38.0,262,560,1.42,1.5],[39.0,262,555,1.46,1.5]]),32.72);
 room("#8f86a8","#81779c","#5b4263",760);win(350,130,140,190,true);tint("rgba(43,32,80,.25)");
 const en=back(32.9,33.5,t);
 g(375,1130,2.0,0,()=>person("bayu",{m:t>35?"shock":"flat",look:t>34?-.6:.3,L:[-28,-140],R:[28,-140],eL:[-88,-150],eR:[88,-150],seed:2,hold:()=>{g(0,-116,.82,0,()=>tin());hand(-46,-142);hand(46,-142)}}));
 g(lerp(-190,122,en),1110,2.05,lerp(-6,0,en),()=>person("law",{m:"whisper",look:1,L:[-80,-110],R:[64,-262],eR:[98,-190],front:"R",hr:8,seed:4}));
 const k=talk('pengacara');if(k>.1)al(k,()=>pa("M262 500 q12 -10 22 -4 M264 520 q12 -2 22 6 M258 482 q10 -16 20 -16",0,6,"#fff"));
}],
[39.0,()=>{ // buka kaleng
 kick(40.45,7);
 view(cam([[39.0,270,560,1.0,0],[40.4,270,640,1.18,1],[43.4,270,610,1.25,-1],[44.5,215,665,2.2,-3],[45.45,205,668,2.45,-1]]),39.0);
 room("#3d4478","#363c6c","#2f2850",700);win(50,130,140,190,true);portrait(420,215,.9);tint("rgba(23,20,64,.3)");
 const op=t>40.45,r=ss(41.0,42.3,t),pry=ss(39.6,40.4,t);
 const wob=op?0:sin(t*34)*pry*2;
 g(270,960,1.5,0,()=>person("bayu",{m:op?"shock":"flat",look:0,L:op?[-95,-150]:[-46,-108],R:op?[95,-150]:[46,-108],eL:[-120,-170],eR:[120,-170],seed:2}));
 rc(-500,790,1540,400,"#8f5236",6);al(.5,()=>pa("M-500 840 H1040 M-500 900 H1040",0,3));
 g(270+wob,900,1.5,0,()=>{tin(!op)});if(!op){hand(180,772,24);hand(360,772,24)}
 if(op){const d=t-40.45;const y=min(0,-520*d+900*d*d),x=-min(d,.75)*250;g(270+x,d<.62?760+y:885,1.5,d<.62?-d*600:-12,()=>g(0,86,1,0,tinlid));
  glow(270,lerp(790,655,r),lerp(120,290,r),r*.9+.1);
  al(r,()=>{for(let i=0;i<14;i++){const a=i*PI/7+t*.25;if(sin(a)<-.5)continue;pa(`M${270+158*cos(a)} ${660+112*sin(a)} L${270+(192+sin(t*5+i)*8)*cos(a)} ${660+142*sin(a)}`,0,6,"#fff0a8")}});
  if(r>0){c.save();if(r<.6){c.beginPath();c.rect(-300,-300,1200,1090);c.clip()}g(lerp(270,247,r),lerp(850,655,r)+sin(t*2.5)*5,.82*lerp(.5,1,r),lerp(-90,-14,r)+sin(t*2)*2,key);c.restore();if(r<.6)g(270,900,1.5,0,()=>{tin(false)})}
  if(t>44.65){const p=(t-44.65)/.7;if(p<1)al(1-p,()=>el(172,675,60+p*70,56+p*66,0,8,"#fff6c8"))}}
}],
[45.45,()=>{ // pintu
 const st=[46.2,47.2,48.35],i=t<47.0?0:t<48.15?1:2,px=[90,290,490];
 for(const s of st)kick(s+.35,5);
 view(cam([[45.45,130,600,1.12,0],[46.8,140,600,1.15,0],[47.2,310,600,1.15,0],[47.95,320,600,1.17,0],[48.35,490,600,1.17,0],[49.3,490,610,1.2,1],[49.66,490,610,1.22,1]]),45.45);
 room("#5a6296","#525a8c","#453a63",700);tint("rgba(23,20,64,.18)");
 const cols=["#b0653f","#4f8f86","#a8525a","#c08a3c"],nm=["KAMAR","DAPUR","GUDANG"];
 [-90,110,310,510,710].forEach((x,j)=>{const k=j<3&&t>st[j]&&t<st[j]+.55?sin(t*70)*2:0;door(x+k,330,130,370,cols[j%4]);if(j<3){rc(x+20,268,90,34,"#f4e6c0",4,4);tx(nm[j],x+65,292,17)}
  if(j<3&&t>st[j]+.5){const p=back(st[j]+.5,st[j]+.75,t);g(x+65,500,max(0,p),0,()=>{pa("M-42 -42 L42 42 M42 -42 L-42 42",0,28);pa("M-42 -42 L42 42 M42 -42 L-42 42",0,17,"#e8483c")})}});
 const bx=t<46.0?-40+(t-45.45)*20:[-29,171,371][0]+200*(ss(46.85,47.2,t)+ss(47.95,48.35,t)),x=bx+169,mv=(t>46.85&&t<47.2)||(t>47.95&&t<48.35),b=mv?abs(sin(t*18))*14:0;
 const tr=st.some(s=>t>s&&t<s+.45);shadow(x+30,872,85);
 g(x+30,868-b,.98,mv?5:0,()=>person("bayu",{m:t>48.9?"sad":"hold",look:t>49?0:-.4,L:[-84,-292+(tr?sin(t*50)*3:0)],eL:[-104,-190],R:[70,-118],front:"L",seed:2,hold:()=>g(-104,-296+(tr?sin(t*50)*3:0),.24,180+(tr?sin(t*50)*7:0),key)}));
}],
[49.66,()=>{ // tanya penonton
 const op=ss(52.35,53.15,t);kick(53.4,6);
 view(cam([[49.66,270,560,1.0,0],[52.3,270,570,1.12,1],[53.35,300,520,1.2,-1],[55.1,390,450,1.75,-4]]),49.66);
 room("#3d4478","#363c6c","#2f2850",720);tint("rgba(23,20,64,.25)");portrait(120,250,1);
 door(330,250,170,470,"#8a5038",op,()=>{const s=ss(52.9,53.4,t);c.fillStyle="#1a1238";c.fillRect(300,200,300,600);
  g(lerp(520,430,s),770,1.12,-4,()=>person("raka",{m:"laugh",look:-1,glasses:"down",legs:false,seed:1,still:1}));c.fillStyle="rgba(18,10,48,.62)";c.fillRect(300,200,300,600);
  if(t>53.4){const k=cl(1-abs(t-53.75)/.35);g(lerp(520,430,s)-34,418,1+k*.6,t*60,()=>{al(k,()=>pa("M0 -30 L5 -5 L30 0 L5 5 L0 30 L-5 5 L-30 0 L-5 -5z","#fff",0))})}
  g(lerp(520,430,s),770,1.12,-4,()=>{const y=-316;pa(`M-48 ${y} h42 q0 30 -21 30 q-21 0 -21 -30z M6 ${y} h42 q0 30 -21 30 q-21 0 -21 -30z M-6 ${y+4} h12`,"#0c0820",5,"#8d86d8")})});
 const q=[[60,470,46,-14,50.0],[475,200,58,12,50.3],[230,150,40,-6,50.6],[70,120,36,10,50.9]];
 for(const[x,y,z,r,a]of q){const k=max(0,back(a,a+.25,t));if(t>a)al(1-op*.8,()=>g(x,y+sin(t*2.4+x)*8,k,r+sin(t*2+x)*5,()=>tx("?",0,0,z*1.5,"#ffd56b",12)))}
 glow(190,800,230,.55);
 g(210,1130,1.75,0,()=>person("bayu",{m:t>53.5?"shock":"ask",look:t>53.45?1:0,L:[32,-166],eL:[-90,-120],R:t>51.3&&t<52.4?[88,-235+sin(t*10)*4]:[72,-120],front:"L",seed:2,hold:()=>{g(0,-170+sin(t*2.2)*2,.44,-10,key);hand(34,-172)}}));
}]];
function frame(n){f=n;t=n/30;shake=0;let i=SH.length-1;while(i>0&&t<SH[i][0]-1e-6)i--;c.setTransform(2,0,0,2,0,0);c.fillStyle="#222";c.fillRect(0,0,W,H);c.save();SH[i][1]();c.restore();
 const q=c.createRadialGradient(270,480,330,270,480,640);q.addColorStop(0,'rgba(30,10,50,0)');q.addColorStop(1,'rgba(30,10,50,.42)');c.fillStyle=q;c.fillRect(0,0,W,H);
 if(i&&t-SH[i][0]<.1){c.fillStyle=`rgba(255,248,230,${.5*(1-(t-SH[i][0])/.1)})`;c.fillRect(0,0,W,H)}teks()}
// mulut Bayu hanya bergerak saat bicara langsung ke penonton
const _talk=talk;
window.setT=j=>{T=j;setTeks(j);for(const s of T.segments)if(s.who=="bayu"&&s.start<49)s.who="narasi"};
window.shot=n=>{frame(n);return cv.toDataURL('image/jpeg',.93)};
