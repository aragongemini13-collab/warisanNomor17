// Subtitle per kata: maks 3 kata sekaligus, kata aktif kuning
let KEL=[];
const teksTebal=(s,x,y,z,fl,ol)=>{c.font=`${z}px Teks`;c.textAlign='center';c.textBaseline='alphabetic';c.lineJoin='round';c.lineWidth=ol||z*.26;c.strokeStyle="#24132b";c.strokeText(s,x,y);c.fillStyle=fl;c.fillText(s,x,y)};
function setTeks(T){KEL=[];for(const s of T.segments){let k=[];const tutup=()=>{if(k.length)KEL.push({k,a:k[0][1],b:k[k.length-1][2]});k=[]};for(const w of s.tok||[]){k.push(w);if(k.length>=3||/[.!?,]$/.test(w[0])||k.map(q=>q[0]).join(' ').length>15)tutup()}tutup()}for(let i=0;i<KEL.length-1;i++)KEL[i].b=Math.min(KEL[i+1].a,KEL[i].b+.45)}
function teks(){const q=KEL.find(q=>t>=q.a-.02&&t<q.b);if(!q)return;c.save();c.setTransform(2,0,0,2,0,0);const W_=q.k.map(w=>w[0].replace(/[.,]+$/,'').replace(/["“”]/g,'').toUpperCase());let z=44;c.font=`${z}px Teks`;const sp=13,tw=()=>W_.reduce((a,w)=>a+c.measureText(w).width,0)+sp*(W_.length-1);if(tw()>480){z*=480/tw();c.font=`${z}px Teks`}
 const pop=1+.1*Math.exp(-(t-q.a)*16);c.translate(270,712);c.scale(pop,pop);let x=-tw()/2;const lebar=W_.map(w=>c.measureText(w).width);W_.forEach((w,i)=>{const on=t>=q.k[i][1]-.02&&(i==W_.length-1||t<q.k[i+1][1]-.02);teksTebal(w,x+lebar[i]/2,0,z,on?"#ffd56b":"#fff");x+=lebar[i]+sp});c.restore()}
// Tanda akun kecil di kiri atas (di luar area tombol TikTok)
const AKUN="@saudarasekandung.id";
function tanda(){c.save();c.setTransform(2,0,0,2,0,0);c.globalAlpha=.8;c.font='15px Teks';const w=c.measureText(AKUN).width;teksTebal(AKUN,22+w/2,98,15,"#fff",5);c.restore()}
