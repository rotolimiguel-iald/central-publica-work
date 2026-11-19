// Exercise the two real illustration routes in-process. No HTTP, browser or provider.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {performance} from 'node:perf_hooks';
import {fileURLToPath,pathToFileURL} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url)),ui='C:/IALD/um_interface';
process.env.UM_ENGINE_DIR=path.join(ui,'native/engine');
const releases=[path.join(here,'baseline-021/art-api/um-api.mjs'),path.join(ui,'scripts/um-api.mjs')];
const {domainArtIds,pdfArtIds}=await import(pathToFileURL(path.join(ui,'scripts/domain-art.mjs')));
const stations=domainArtIds.filter(id=>!pdfArtIds.includes(id));
const apis=await Promise.all(releases.map(p=>import(pathToFileURL(p))));
const timings=[[],[]], digests=new Set();
for(const rev of [0,1,1,0,0,1]){
 const api=apis[rev].createUmApi({token:'offline-fixture',origin:'http://127.0.0.1:1',webRoot:path.join(ui,'src')});
 const buf=crypto.createHash('sha256');const start=performance.now();
 for(const station of stations){
   let status,body; const response={writeHead(code){status=code;},end(value){body=value;}};
   await api.handle({method:'GET',headers:{},url:'/um-api/art?id='+station},response,'/um-api/art');
   if(status!==200||typeof body!=='string'||!body.startsWith('<svg'))throw Error(station+' '+status);
   buf.update(body);
 }
 timings[rev].push(Math.round(performance.now()-start));digests.add(buf.digest('hex'));api.close();
}
if(digests.size!==1)throw Error('Scientific station illustrations changed in transit.');
const med=values=>[...values].sort((a,b)=>a-b)[1];
const receipt={stations:stations.length,identicalStationSVGs:true,pairs:3,milliseconds:timings,medianBeforeMs:med(timings[0]),medianAfterMs:med(timings[1]),scope:'Rotas SVG em processo, leitura e conferência locais; sem navegador, rede, GPU ou execução científica.'};
fs.writeFileSync(path.join(here,'gallery022.json'),JSON.stringify(receipt,null,2));console.log(JSON.stringify(receipt));
