// Properti. Titik asal = tengah benda, ukuran kira-kira 110x90. s = teks opsional
const garis=(y0,n,w=80,g=14)=>{for(let i=0;i<n;i++)pa(`M${-w/2} ${y0+i*g} h${i==n-1?w*.6:w}`,0,4,"rgba(58,31,61,.6)")};
const muat=(s,x,y,z,w,fl,ol)=>{c.font=`bold ${z}px "DejaVu Sans"`;const k=min(1,w/c.measureText(s).width);tx(s,x,y,z*k,fl,ol)};
const BENDA={
 kaleng:()=>g(0,40,1,0,()=>tin()), kaleng_buka:()=>g(0,40,1,0,()=>tin(false)),
 rengginang:()=>g(0,40,1,0,()=>{for(const[x,y]of[[-34,-90],[0,-98],[34,-90],[-18,-110],[18,-112]]){el(x,y,25,11,"#f3d9a0",4);el(x-6,y,2.5,2,"#c99a55",0);el(x+6,y-3,2.5,2,"#c99a55",0)}tin(false)}),
 kunci:(s)=>g(-20,0,.5,-14,()=>key(/^\d{1,2}$/.test(s||"")?s:"17")),
 foto:(s)=>{rc(-62,-52,124,104,"#fffdf4",3);c.save();c.beginPath();c.rect(-54,-44,108,72);c.clip();c.fillStyle="#cdb58a";c.fillRect(-54,-44,108,72);c.fillStyle="#b08e62";for(let i=0;i<4;i++)c.fillRect(-52+i*27,-34,23,40);c.fillStyle="#8f6f4c";c.fillRect(-54,10,108,20);g(-22,64,.24,0,()=>orang("bapak",{m:"old",still:1}));g(22,64,.24,0,()=>orang(CAST.ratna?"ratna":Object.keys(CAST).find(k=>k!="bapak"&&k!=(EP||{}).narator)||"bapak",{m:"calm",still:1}));c.fillStyle="rgba(150,100,40,.18)";c.fillRect(-54,-44,108,72);c.restore();muat(s||"",0,45,14,104)},
 foto_anak:()=>{rc(-62,-52,124,104,"#fffdf4",3);c.save();c.beginPath();c.rect(-54,-44,108,78);c.clip();c.fillStyle="#cdb58a";c.fillRect(-54,-44,108,78);c.fillStyle="#8f6f4c";c.fillRect(-54,14,108,20);g(0,66,.25,0,()=>orang("bapak",{m:"old",still:1}));g(-34,52,.15,0,()=>orang("raka_kecil",{m:"laugh",still:1}));g(0,54,.15,0,()=>orang("bayu_kecil",{m:"calm",still:1}));g(34,52,.15,0,()=>orang("anak3",{m:"calm",still:1}));c.fillStyle="rgba(150,100,40,.2)";c.fillRect(-54,-44,108,78);c.restore()},
 surat:(s)=>{rc(-50,-60,100,120,"#fff8e4",3);muat(s||"SURAT",0,-36,17,86);garis(-20,5)},
 sertifikat:(s)=>{rc(-72,-54,144,108,"#fdf6dc",3);rc(-64,-46,128,92,"none",2,3,"#c9963d");muat("SERTIFIKAT",0,-22,17,112);muat(s||"a.n. BAYU",0,4,16,112,"#b23a48");pa("M-46 20 h52",0,4,"rgba(58,31,61,.6)");el(38,24,13,13,"#d9503f",4)},
 tagihan:(s)=>{rc(-46,-62,92,124,"#fff",2);muat(s||"TAGIHAN",0,-38,17,80,"#d9503f");garis(-22,4,70);rc(-34,34,68,20,"#d9503f",3,3);muat("BELUM LUNAS",0,49,10,62,"#fff")},
 uang:()=>g(0,42,1.1,0,()=>stack(4)),
 koper:()=>{rc(-22,-54,44,22,"none",8,7);rc(-64,-38,128,84,"#8a4c3a",8);pa("M-64 0 H64",0,4);rc(-12,-8,24,18,"#f0b429",3,4)},
 hp:(s)=>{rc(-30,-54,60,108,"#1d1830",9);rc(-24,-42,48,82,"#a5dff0",3,0);muat(s||"",0,4,14,44)},
 buku:(s)=>{rc(-46,-58,92,116,"#4f8f86",4);rc(-46,-58,14,116,"#38685f",2,4);muat(s||"CATATAN",6,-14,14,66,"#fff")},
 kotak:()=>{rc(-58,-38,116,80,"#c08a4a",3);rc(-64,-54,128,24,"#a8733a",3);rc(-9,-54,18,96,"#f0d9a0",0,3)},
 kopi:()=>{rc(-26,-24,52,48,"#fff",6);pa("M26 -12 q22 2 18 18 q-4 12 -18 8",0,7);for(let i=0;i<2;i++)al(.8,()=>pa(`M${-9+i*18} -34 q${sin(t*4+i)*6} -9 0 -20`,0,4,"#fff"))},
 gembok:()=>{pa("M-22 -8 V-28 Q-22 -52 0 -52 Q22 -52 22 -28 V-8",0,17);pa("M-22 -8 V-28 Q-22 -52 0 -52 Q22 -52 22 -28 V-8",0,8,"#b9b4c6");rc(-36,-10,72,58,"#d9a53f",8);el(0,14,7,7,O,0);rc(-3,14,6,18,O,2,0)},
 papan:(s)=>{rc(-84,-40,168,72,"#fff6da",5);muat(s||"",0,6,30,148,"#8a3322");rc(-8,32,16,50,"#8a4c3a",2)},
 mobil:()=>{const b=sin(t*22)*.6;g(0,b,1,0,()=>{pa("M-150 20 Q-152 -14 -118 -20 L-78 -26 Q-54 -72 -14 -74 H42 Q76 -72 98 -28 L134 -20 Q154 -14 152 20 Q150 34 136 34 H-136 Q-150 34 -150 20z","#d9503f",6);pa("M-62 -28 Q-44 -60 -14 -62 H8 V-28z","#bfe9f5");pa("M18 -28 V-62 H42 Q64 -60 82 -28z","#bfe9f5");pa("M12 -26 V30",0,4);el(-142,2,8,9,"#ffe9a0",4);rc(140,-8,12,18,"#8c2340",3,4);pa("M20 -10 h16",0,5)});for(const x of[-84,88]){el(x,34,28,28,"#241a2e");el(x,34,12,12,"#d9d4e4",4)}if(sin(t*2.3)>.5){const k=(sin(t*2.3)-.5)*2;g(-104,-26,k,t*40,()=>pa("M0 -26 L4 -4 L26 0 L4 4 L0 26 L-4 4 L-26 0 L-4 -4z","#fff",0))}},
 lampu:()=>{pa("M0 -200 V-60",0,5);pa("M-40 -30 Q-36 -66 0 -66 Q36 -66 40 -30z","#d9764a");glow(0,-20,150,.5)},
 meja:()=>g(-150,0,1,0,()=>table(0,0,300,120)),
 kursi:()=>{rc(-34,-70,68,60,"#a9663f",6);rc(-40,-14,80,18,"#8f5236",5);rc(-34,4,12,50,"#8f5236",2);rc(22,4,12,50,"#8f5236",2)}
};
const TALAM={kaleng:.82,kaleng_buka:.82,rengginang:.8,mobil:.3,kunci:1.05,papan:.7,koper:.75,meja:.3,uang:.75,sertifikat:.8,lampu:.4};
