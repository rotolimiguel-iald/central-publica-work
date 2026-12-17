// Offline. Synthetic inputs only, no provider calls.
import {prepareRequest,decodeRequest,codecAvailable,PROTOCOL,CODEC} from 'file:///C:/IALD/projetos_pyhton/IALD/app/chat_wire_codec.mjs'
import {deflateSync} from 'node:zlib'
import {createHash} from 'node:crypto'
import {performance} from 'node:perf_hooks'
import assert from 'node:assert/strict'
const session={account:'demo',transport:{protocol:PROTOCOL,codec:CODEC,bases:false}}
const msg=(text)=>({account:'demo',request_id:'probe_a',iald_conv:'test_v417',messages:[{role:'user',content:text}]})
const lines=Array.from({length:1150},(_,i)=>'Leitura de teste '+i+' | x = '+(i*i%2481)+' | grupo '+(i%8)+' | preservar a referência de origem.').join('\n')
const noise=Buffer.concat(Array.from({length:16384},(_,i)=>createHash('sha256').update('test_'+i).digest()))
const blob=deflateSync(noise).toString('base64')
const attachment=()=>({...msg('Leia o anexo sintético'),attachment:blob})
const median=xs=>xs.sort((a,b)=>a-b)[xs.length>>1]
assert(await codecAvailable())
const rows=[]
for (const [name,obj] of [['short',msg('Explique a equação em linguagem simples.')],['text',msg(lines)],['base64',attachment()]]){
 const raw=new TextEncoder().encode(JSON.stringify(obj))
 const cost=[],rebuild=[]
 let res
 for(let i=0;i<12;i++){
  const t=performance.now()
  res=await prepareRequest(raw,session)
  const middle=performance.now()
  const recovered=res.mode==='envelope'?await decodeRequest(res.body,session.account):res.body
  const end=performance.now()
  assert.deepEqual(recovered,raw)
  if(i){cost.push(middle-t);rebuild.push(end-middle)}
 }
 rows.push({name,bytes:raw.length,wire:res.body.length,mode:res.mode,reason:res.reason,ms_encode:+median(cost).toFixed(3),ms_decode:+median(rebuild).toFixed(3),matching:12})
}
const tiny=msg('Vamos continuar.')
const tinyRaw=new TextEncoder().encode(JSON.stringify(tiny))
let probes=0
const short=await prepareRequest(tinyRaw,session,{available:async()=>{probes++;return true}})
assert.equal(short.mode,'identity')
const maxTinyWireSaving=1023
const blocked=await prepareRequest(new TextEncoder().encode(JSON.stringify(msg(lines))),{...session,account:'other'}).then(()=>false,()=>true)
assert(blocked)
console.log(JSON.stringify({node:process.version,rounds:11,warmups:1,rows,account_mismatch_refused:blocked,short_probes:probes,maxTinyWireSaving,scope:'Synthetic JSON, real app codec with Node. No upload, no service, no inference, no device timing.'}))
