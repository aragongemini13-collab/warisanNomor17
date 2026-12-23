import {createRequire} from 'module';import {execSync} from 'child_process';import fs from 'fs';
const {chromium}=createRequire(execSync('npm root -g').toString().trim()+'/')('playwright');process.chdir(new URL('.',import.meta.url).pathname);
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error(e.message);process.exit(1)});await p.goto('file://'+process.cwd()+'/branding.html');await p.evaluate(()=>siap);
await p.evaluate(k=>{CAST={...DASAR,...k}},JSON.parse(fs.readFileSync('../cerita/warisan-17/part-4/episode.json')).tokoh);
for(const [n,f] of [['profil','Foto Profil Saudara Sekandung'],['logoT','Logo Saudara Sekandung transparan'],['lembar','Branding Saudara Sekandung']])fs.writeFileSync(f+'.png',Buffer.from((await p.evaluate(n=>window[n](),n)).split(',')[1],'base64'));await b.close();
