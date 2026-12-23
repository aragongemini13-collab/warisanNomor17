// node render.mjs <dir> <a,b,c | start-end> 
import {createRequire} from 'module';import {execSync} from 'child_process';import fs from 'fs';import path from 'path';
const {chromium}=createRequire(execSync('npm root -g').toString().trim()+'/')('playwright');
const [,,dir,spec]=process.argv;fs.mkdirSync(dir,{recursive:true});let L;
if(spec.includes('-')){const [a,b,s]=spec.split(/[-:]/).map(Number);L=[];for(let i=a;i<=b;i+=s||1)L.push(i)}else L=spec.split(',').map(Number);
const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});
await p.goto('file://'+path.resolve('film.html'));await p.evaluate(j=>setT(j),JSON.parse(fs.readFileSync('timing.json')));
for(const n of L){const u=await p.evaluate(n=>shot(n),n);fs.writeFileSync(`${dir}/f${String(n).padStart(4,'0')}.jpg`,Buffer.from(u.slice(23),'base64'))}
await b.close();console.log('ok',L.length);
