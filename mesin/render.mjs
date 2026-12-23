// node render.mjs <halaman.html> <episode.json|-> <timing.json> <folder> <a-b[:langkah] | a,b,c | sampul>
import {createRequire} from 'module';import {execSync} from 'child_process';import fs from 'fs';import path from 'path';import {pathToFileURL} from 'url';
const {chromium}=createRequire(execSync('npm root -g').toString().trim()+'/')('playwright');
const [,,html,ep,tm,dir,spec]=process.argv;fs.mkdirSync(dir,{recursive:true});let L=[];
if(spec.includes('-')){const [a,b,s]=spec.split(/[-:]/).map(Number);for(let i=a;i<=b;i+=s||1)L.push(i)}else if(spec!='sampul')L=spec.split(',').map(Number);
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});
await p.goto(pathToFileURL(path.resolve(html)).href);await p.evaluate(()=>window.siap);
const T=JSON.parse(fs.readFileSync(tm));await p.evaluate(([e,t])=>e?setT(e,t):setT(t),[ep=='-'?null:JSON.parse(fs.readFileSync(ep)),T]);
if(spec=='sampul'){const u=await p.evaluate(()=>sampul());fs.writeFileSync(dir+'/sampul.png',Buffer.from(u.split(',')[1],'base64'))}
for(const n of L){const u=await p.evaluate(n=>shot(n),n);fs.writeFileSync(`${dir}/f${String(n).padStart(4,'0')}.jpg`,Buffer.from(u.slice(23),'base64'))}
await b.close();console.log('ok',L.length);
