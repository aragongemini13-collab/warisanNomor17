// Penyusun adegan: membaca episode.json + timing.json
let EP,SHOTS=[];
const POSE={diam:{L:[-75,-120],R:[75,-120]},angkat:{L:[-90,-330],R:[92,-335],eL:[-105,-250],eR:[108,-250],front:"LR",gerak:1},tunjuk:{L:[-75,-120],R:[122,-214],eR:[88,-176],front:"R"},
 sodor:{L:[-70,-122],R:[98,-168],eR:[74,-140],front:"R",isi:"R"},pegang:{L:[-32,-140],R:[32,-140],eL:[-88,-150],eR:[88,-150],isi:"C"},pikir:{L:[-10,-150],eL:[-90,-130],R:[26,-232],eR:[96,-150],front:"LR"},
 pinggang:{L:[-52,-128],eL:[-120,-160],R:[52,-128],eR:[120,-160]},telepon:{L:[-75,-120],R:[66,-276],eR:[112,-190],front:"R",isi:"T"},tutup_muka:{L:[-50,-258],eL:[-112,-190],R:[50,-258],eR:[112,-190],front:"LR"},
 kepal:{L:[-62,-190],eL:[-100,-140],R:[62,-190],eR:[100,-140],front:"LR",getar:1},ketawa:{L:[-20,-150],eL:[-105,-140],R:[104,-190],eR:[100,-160],front:"L"},raih:{L:[-118,-236],eL:[-84,-180],R:[118,-236],eR:[84,-180],front:"LR",getar:1}};
const EMO={senang:"calm",tertawa:"laugh",sedih:"sad",menangis:"tear",kaget:"shock",marah:"hold",datar:"flat",tanya:"ask",curiga:"whisper",tua:"old",mengunyah:"chew"};
const ARAH={kiri:-1,kanan:1,depan:0};
const cermin=p=>{const m=v=>v&&[-v[0],v[1]];return{L:m(p.R),R:m(p.L),eL:m(p.eR),eR:m(p.eL),front:p.front=="R"?"L":p.front,isi:p.isi=="R"?"L":p.isi}};
function aktor(a,i,n,s,u,D){const id=a.id,cm=(n>1&&i==n-1&&(a.pose=="sodor"||a.pose=="tunjuk")),p=cm?cermin(POSE[a.pose]):POSE[a.pose]||POSE.diam,em=a.emosi2&&u>(a.ganti??.5)?a.emosi2:a.emosi,m=EMO[em]||"calm",lg=m=="laugh";
 const X=n==1?[270]:n==2?(D?[136,398]:[158,392]):[88,270,452];let x=X[i]??270,sc=D?1.95:n==3?.98:1.12,y=D?1115:n==3&&i==1?800:872;if(a.pos&&n==1)x={kiri:150,kanan:390,tengah:270}[a.pos]||270;
 const tm=t-s.a;let en=1;if(a.masuk){en=back(.05,.55,tm);if(a.masuk=="loncat")y+=(1-en)*400;else x+=(a.masuk=="kiri"?-1:1)*(1-en)*420}
 if(a.jalan){const v=a.jalan=="kiri"?-1:1;x+=v*(u-.5)*(D?120:190);y-=abs(sin(tm*8))*9}
 const j=lg?abs(sin(tm*10+i))*(D?7:9):0,gt=(p.getar?sin(t*55)*1.6:0),w=p.gerak?sin(tm*13)*12:0;
 if(!D)shadow(x,y+4,92*sc);
 const L=[p.L[0]+w+gt,p.L[1]],R=[p.R[0]+w+gt,p.R[1]],bd=a.bawa&&BENDA[a.bawa],k=TALAM[a.bawa]||.72;
 g(x,y-j,sc,a.jalan?sin(tm*8)*2:0,()=>orang(id,{m,look:ARAH[a.lihat]??(n==1?0:i==0?.8:i==n-1?-.8:0),L,R,eL:p.eL,eR:p.eR,front:bd&&p.isi=="C"?"":(p.front||""),seed:i+1+id.length,hr:lg?sin(tm*10)*2.5:(m=="sad"||m=="tear"?4:0),keringat:a.keringat,
  hold:sk=>{if(!bd)return;const q=()=>bd(a.teks);if(p.isi=="C"||!p.isi){g(0,a.bawa=="kunci"?-186:-150,k,sin(t*2)*1.5,q);if(p.isi=="C"){hand(-46,-142,16,sk);hand(46,-142,16,sk)}}else if(p.isi=="T"){g(74,-286,.45,12,q);hand(66,-272,16,sk)}else{const q2=p.isi=="L"?L:R,z=p.isi=="L"?-1:1;g(q2[0]+14*z,q2[1]-34,k*.8,6*z+sin(t*2)*2,q);hand(q2[0],q2[1],16,sk)}}}))}
const EFEK={uang:()=>{for(let i=0;i<26;i++){const y=((rnd(i+50)*1000+t*(170+rnd(i)*120))%1050)-60;g(-10+rnd(i+9)*560+sin(t*3+i)*22,y,.8,sin(t*4+i*2)*50,note,.8*(.35+.65*abs(cos(t*5+i))))}},
 tanya:s=>{[[62,330,52,-14],[474,250,64,12],[250,140,44,-6],[88,160,40,10],[450,440,38,-10]].forEach(([x,y,z,r],i)=>{const k=max(0,back(s.a+.15+i*.18,s.a+.4+i*.18,t));g(x,y+sin(t*2.4+x)*8,k,r+sin(t*2+x)*5,()=>tx("?",0,0,z*1.4,"#ffd56b",12))})},
 haha:s=>{HA("HA",100,170,54,-14,s.a+.1);HA("HA",250,130,76,6,s.a+.35);HA("HA",400,180,50,15,s.a+.6)},
 silang:s=>{const p=max(0,back(s.b-.75,s.b-.5,t));g(270,430,p,0,()=>{pa("M-90 -90 L90 90 M90 -90 L-90 90",0,46);pa("M-90 -90 L90 90 M90 -90 L-90 90",0,28,"#e8483c")})},
 kaget:()=>{al(.8,()=>{for(let i=0;i<20;i++){const a=i*PI/10+floor(t*10)%2*.15;pa(`M${270+255*cos(a)} ${430+400*sin(a)} L${270+(560+rnd(i)*60)*cos(a)} ${420+640*sin(a)}`,0,9,"#fff6d8")}})},
 petir:s=>{const d=t-s.a;if(d<.09||(d>.16&&d<.24)){c.fillStyle="rgba(255,255,255,.75)";c.fillRect(-600,-600,1740,2500)}},
 hujan:()=>al(.55,()=>{for(let i=0;i<60;i++){const y=((rnd(i)*1100+t*1300)%1100)-80,x=-40+rnd(i+30)*640;pa(`M${x|0} ${y|0} l-8 34`,0,3,"#cfe6ff")}}),
 pesta:()=>{for(let i=0;i<40;i++){const y=((rnd(i+3)*1000+t*(150+rnd(i)*130))%1050)-60;g(rnd(i+20)*560-10+sin(t*2+i)*18,y,1,t*200+i*40,()=>rc(-7,-4,14,8,["#d9503f","#f0b429","#5caa75","#6d8fd0"][i%4],1,2))}},
 debu:()=>{for(let i=0;i<10;i++){const d=(t*.8+rnd(i))%1;al(.7*(1-d),()=>el(60+rnd(i+4)*420+d*30,900-d*70,10+d*22,8+d*16,"#e6cfa6",0))}}};
function kamera(s,u,D){const e=u*u*(3-2*u),base=s.jenis=="lebar"?[270,520,1.0]:s.jenis=="sedang"?[270,600,1.32]:D?[270,520,1.02]:[270,480,1];let[x,y,z]=base,r=0;const n=(s.aktor||[]).length;if(s.jenis=="sedang"&&n>1)z=1.16;if(s.jenis=="lebar"&&n==3)z=.98;
 const v=s.kamera||"maju";if(v=="maju")z*=1+.13*e;else if(v=="mundur")z*=1.15-.15*e;else if(v=="geser"){z*=1.12;x+=lerp(-26,26,e)}else if(v=="miring"){z*=1.04+.12*e;r=lerp(0,-4,e)}else z*=1.02+.03*e;
 if(s.fokus!=null&&n>1&&D){x=lerp(270,s.fokus?350:190,e);z*=1.08}return[x,y,z,r+sin(s.i*2.1)*.8]}
function gambarShot(s){const D=s.jenis=="dekat",S=s.jenis=="sisip",u=cl((t-s.a)/(s.b-s.a)),o=s.opsi||{};if(o.getar)shake+=2.2;for(const e of s.efek||[])if(e=="petir"||e=="kaget"){if(t-s.a<.35)shake+=8*exp(-(t-s.a)*12)}
 view(kamera(s,u,D),s.a);(LOKASI[s.lokasi]||LOKASI.polos)(s.waktu||"siang",o);
 if(s.waktu=="malam"&&!["polos"].includes(s.lokasi))tint(S?"rgba(23,20,64,.35)":"rgba(23,20,64,.2)");if(s.waktu=="sore")tint("rgba(255,140,60,.1)");
 for(const b of (s.benda||[]).filter(b=>!b.depan))g({kiri:120,tengah:270,kanan:420}[b.pos]??270,b.y??(b.nama=="mobil"?800:830),b.skala||1.1,0,()=>BENDA[b.nama]&&BENDA[b.nama](b.teks));
 const A=s.aktor||[],ur=A.length==3?[1,0,2]:A.map((_,i)=>i);for(const i of ur)aktor(A[i],i,A.length,s,u,D);
 for(const b of (s.benda||[]).filter(b=>b.depan))g({kiri:120,tengah:270,kanan:420}[b.pos]??270,b.y??900,b.skala||1.2,0,()=>BENDA[b.nama]&&BENDA[b.nama](b.teks));
 if(S&&s.sisip){tint("rgba(30,14,54,.35)");const k=max(0,back(s.a,s.a+.4,t)),sk={kunci:1.7,mobil:1.5,foto:3.3,sertifikat:2.9,kaleng:3,papan:2.6}[s.sisip.nama]||2.8;glow(270,450,360,.75);g(270,450+sin(t*2.2)*6,k*sk,sin(t*1.6)*2.5-3,()=>BENDA[s.sisip.nama]&&BENDA[s.sisip.nama](s.sisip.teks))}
 for(const e of s.efek||[])EFEK[e]&&EFEK[e](s)}
function view([x,y,z,r],t0){const p=1+.045*exp(-(t-t0)*7),s=shake*(f%2?1:-1);c.translate(270+s,480-s*.6);c.rotate(r*PI/180);c.scale(z*p,z*p);c.translate(-x+sin(t*.9)*1.5,-y+cos(t*.7)*2)}
let shake=0;
function vinyet(){const q=c.createRadialGradient(270,480,330,270,480,640);q.addColorStop(0,'rgba(30,10,50,0)');q.addColorStop(1,'rgba(30,10,50,.42)');c.fillStyle=q;c.fillRect(0,0,W,H)}
function mulai(n){f=n;t=n/30;shake=0;c.setTransform(2,0,0,2,0,0);c.fillStyle="#222";c.fillRect(0,0,W,H)}
function frame(n){mulai(n);let i=SHOTS.length-1;while(i>0&&t<SHOTS[i].a-1e-6)i--;c.save();gambarShot(SHOTS[i]);c.restore();vinyet();const d=t-SHOTS[i].a;if(i&&d<.1){c.fillStyle=`rgba(255,248,230,${.45*(1-d/.1)})`;c.fillRect(0,0,W,H)}teks();tanda()}
window.setT=(ep,tm)=>{EP=ep;T=tm;CAST={...DASAR,...ep.tokoh};SHOTS=ep.shot.map((s,i)=>({...s,i,a:tm.shot[i][0],b:tm.shot[i][1]}));setTeks(tm)};
window.sampul=()=>{const S=EP.sampul;t=EP.sampul.t??1.3;mulai(39);T={segments:[],env:[]};c.save();LOKASI.polos("siang",{warna:S.warna||"biru"});glow(270,560,420,.8);const n=S.aktor.length;S.aktor.forEach((a,i)=>aktor(a,i,n,{a:-5,b:5,i:0},.5,true));if(S.benda)g(270,n>1?770:800,S.benda=="kunci"?1.3:1.9,-6,()=>BENDA[S.benda](S.teks));c.restore();vinyet();
 const L=S.judul;c.font='78px Teks';const z=min(74,...L.map(l=>78*500/c.measureText(l).width));L.forEach((l,i)=>teksTebal(l,270,118+i*(z+10),z,i==L.length-1?"#ffd56b":"#fff"));g(270,890,1,-3,()=>{rc(-92,-36,184,62,"#d9503f",12,6);teksTebal("PART "+EP.part,0,12,38,"#fff",8)});return cv.toDataURL('image/png')};
