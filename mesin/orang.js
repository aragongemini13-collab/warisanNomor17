// Tokoh. CAST diisi dari episode.json: {id:{kulit,baju,celana,rambut,warna_rambut,kacamata,gaya,kumis,sandal}}
let CAST={};
const DASAR={bapak:{kulit:"#bd8157",baju:"#e9d9ad",celana:"#7a5a48",rambut:"peci",gaya:"kemeja",kumis:true},
 raka_kecil:{kulit:"#d79a68",baju:"#d9503f",rambut:"klimis",warna_rambut:"#1f1a2b"},bayu_kecil:{kulit:"#c98a5b",baju:"#5fa08c",rambut:"acak"},anak3:{kulit:"#c58656",baju:"#d98a4e",rambut:"sisir",warna_rambut:"#2b1f2a"}};
const RB={acak:c=>pa("M-66 -312 C-84 -350 -66 -388 -40 -392 L-46 -412 L-18 -399 L-8 -424 L10 -401 L36 -416 L38 -393 C68 -386 78 -350 65 -312 L54 -342 L38 -350 L26 -338 L8 -354 L-10 -338 L-26 -352 L-44 -336z",c),
 klimis:c=>{pa("M-65 -308 C-76 -360 -54 -406 4 -406 C62 -406 76 -360 65 -308 L58 -336 C40 -362 0 -350 -40 -364 L-58 -334z",c);pa("M-38 -380 Q0 -396 42 -378",0,5,"#7d7597")},
 sisir:c=>pa("M-65 -300 C-76 -350 -50 -398 0 -398 C50 -398 76 -350 65 -300 L55 -338 C20 -366 -10 -340 -52 -346z",c),
 panjang:c=>pa("M-66 -290 C-80 -350 -52 -402 0 -402 C52 -402 80 -350 66 -290 L56 -330 C36 -352 6 -366 -6 -372 C-16 -350 -40 -336 -56 -326z",c),
 botak:()=>pa("M-30 -374 Q-14 -382 4 -380",0,5,"rgba(255,255,255,.6)"),
 peci:c=>{pa("M-64 -330 C-62 -400 62 -400 64 -330 Q0 -350 -64 -330z","#2b2438");pa("M-64 -322 q-6 20 0 34 M64 -322 q6 20 0 34",0,11,"#e8e4e0")},hijab:()=>{}};
function orang(id,o={}){const K=CAST[id]||DASAR[id]||{},{m="calm",look=0,L=[-75,-120],R=[75,-120],eL,eR,legs=true,front="",hr=0,seed=0,still=0,hold}=o;
 const sk=K.kulit||"#c98a5b",sh=K.baju||"#5fa08c",tr=K.celana||"#54678f",ga=K.gaya||"kaos",rb=K.rambut||"acak",rc_=K.warna_rambut||"#33222e",kaos=ga=="kaos",tk=still?0:_talk(id),bl=K.rambut=="peci"&&K.kumis?0:(still?0:blink(seed*1.3+id.length)),br=still?0:sin(t*2.6+seed);
 if(legs){if(ga=="gamis"){pa("M-50 -118 L-62 -8 Q0 6 62 -8 L50 -118z",sh);for(const x of[-24,24])el(x,-4,20,9,"#4a3550")}else{limb("M-24 -115 L-26 -14",tr,34);limb("M24 -115 L26 -14",tr,34);
  for(const x of[-32,32]){if(K.sandal){el(x,-6,27,10,sk);pa(`M${x-24} 4 h48`,0,9,"#d9503f");pa(`M${x-10} -4 L${x+(x>0?6:-6)} -16 L${x+12} -4`,0,5,"#d9503f")}else pa(`M${x-26} 4 q0 -22 26 -22 q26 0 26 22z`,"#241a2e")}}}
 c.save();c.translate(0,-br*1.2);
 if(rb=="panjang"){pa("M-66 -300 C-84 -396 84 -396 66 -300 L74 -196 Q0 -170 -74 -196z",rc_)}
 const arm=(sx,h,e)=>{const[ex,ey]=e||[(sx+h[0])/2+(sx>0?18:-18),(-205+h[1])/2+8];const d=`M${sx} -205 Q${ex} ${ey} ${h[0]} ${h[1]}`;limb(d,kaos?sk:sh,24);
  if(kaos){const q=.4,a=.36,b=.48,k=.16;limb(`M${sx} -205 Q${lerp(sx,ex,q)} ${lerp(-205,ey,q)} ${a*sx+b*ex+k*h[0]} ${a*-205+b*ey+k*h[1]}`,sh,30)}el(h[0],h[1],16,15,sk)};
 const bL=()=>arm(-46,L,eL),bR=()=>arm(46,R,eR);if(!front.includes("L"))bL();if(!front.includes("R"))bR();
 pa("M-56 -205 Q-54 -228 -26 -230 L26 -230 Q54 -228 56 -205 L52 -108 Q0 -96 -52 -108z",sh);
 if(kaos){pa("M-20 -230 Q0 -208 20 -230",sk);pa("M-49 -160 H49 M-50 -146 H50",0,5,"rgba(255,248,220,.8)")}
 if(ga=="perlente"){pa("M-20 -231 L0 -190 L20 -231z",sk);pa("M-20 -231 L-26 -210 L0 -190 L26 -210 L20 -231");pa("M0 -190 V-104",0,4);pa("M-14 -222 Q0 -186 14 -222",0,6,"#f0b429");rc(-53,-116,106,14,"#6b3a2a",3,4);rc(-10,-118,20,18,"#f0b429",3,4)}
 if(ga=="jas"){pa("M-20 -231 L0 -165 L20 -231z","#fff");pa("M-6 -226 H6 L9 -185 L0 -172 L-9 -185z","#b23a48",4);pa("M-20 -231 L-30 -200 L0 -160 L30 -200 L20 -231 M0 -160 V-104")}
 if(ga=="kemeja"){pa("M0 -228 V-104",0,4);pa("M-16 -230 L0 -214 L16 -230");for(const y of[-195,-165,-135])el(0,y,3.5,3.5,O,0)}
 if(ga=="gamis"){pa("M-30 -150 q30 14 60 0",0,4,"rgba(255,255,255,.55)")}
 if(ga=="celemek"){pa("M-20 -230 Q0 -210 20 -230",sk);pa("M-30 -196 H30 L42 -104 Q0 -94 -42 -104z","#f4e6c0",4);pa("M-30 -196 L-40 -226 M30 -196 L40 -226",0,4)}
 c.save();c.translate(0,-230);c.rotate((hr+(still?0:sin(t*1.7+seed*2)*1.3+tk*sin(t*9)*1.6))*PI/180);c.translate(0,230-br*1.3);
 if(rb=="hijab"){pa("M0 -400 C-60 -400 -84 -350 -80 -290 C-78 -240 -76 -215 -64 -196 Q0 -160 64 -196 C76 -215 78 -240 80 -290 C84 -350 60 -400 0 -400z",K.warna_rambut||"#d9764a");el(0,-300,57,66,sk);pa("M-40 -218 Q0 -192 44 -222",0,4)}
 else{el(-63,-296,13,16,sk);el(63,-296,13,16,sk);pa("M-62 -300 C-64 -372 -36 -386 0 -386 C36 -386 64 -372 62 -300 C62 -250 40 -226 0 -226 C-40 -226 -62 -250 -62 -300z",sk)}
 al(.35,()=>{el(-36+look*6,-275,11,7,"#e0604f",0);el(36+look*6,-275,11,7,"#e0604f",0)});
 (RB[rb]||RB.acak)(rc_);
 if(m=="tear"){face("sad",look,tk,bl);for(const s of[-1,1]){const d=(t*.9+(s>0?.5:0))%1;al(1-d*.6,()=>pa(`M${s*30+look*7} ${-290+d*46} q-8 14 0 18 q8 -4 0 -18z`,"#8fd6f5",3))}}else face(m,look,tk,bl);
 if(K.kacamata=="bulat"){for(const x of[-24,24])el(x+look*5,-305,21,20,0);pa(`M${-4+look*5} -305 h8`)}
 if(K.kumis){if(tk<=.12&&m=="old")pa(`M${look*7-14} -257 q14 9 28 0`,0,4);pa(`M${-24+look*7} -270 q12 -12 24 -2 q12 -10 24 2 q-12 6 -24 2 q-12 4 -24 -2z`,"#efebe6",4)}
 if(K.kacamata=="hitam"){const y=m=="sad"||m=="tear"||m=="shock"?-364:-352;pa(`M-48 ${y} h42 q0 30 -21 30 q-21 0 -21 -30z M6 ${y} h42 q0 30 -21 30 q-21 0 -21 -30z M-6 ${y+4} h12`,"#1a1530");pa(`M-38 ${y+6} l10 0 M16 ${y+6} l10 0`,0,4,"#b7b0e0")}
 pa(`M${look*9-3} -286 q9 9 -3 11`,0,4);
 if(o.keringat)for(const s of[-1,1]){const d=(t*1.1+(s>0?.4:0))%1;al(1-d,()=>pa(`M${s*56} ${-352+d*50} q-7 12 0 16 q7 -4 0 -16z`,"#8fd6f5",3))}
 c.restore();if(front.includes("L"))bL();if(front.includes("R"))bR();if(hold)hold(sk);c.restore()}
