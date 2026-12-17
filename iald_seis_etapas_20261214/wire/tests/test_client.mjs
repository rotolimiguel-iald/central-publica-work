// Browser code under Node with a Flask test client over stdio. No sockets.
import {readFileSync} from 'node:fs';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import {createInterface} from 'node:readline';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
import {createSessionTransport} from '../baseline/app/iald_transport.mjs';

const source = url => readFileSync(url, 'utf8').replaceAll('\r\n','\n');
const file = rel => new URL(rel, import.meta.url);
const esm = code => 'data:text/javascript;base64,'+Buffer.from(code).toString('base64');
const asJSON = value => new TextEncoder().encode(JSON.stringify(value));
const hash = raw => createHash('sha256').update(raw).digest('hex');
const pilotURL = esm(source(file('../stage/app/iald_pilot_wire.mjs')).replace(
  "'./chat_wire_codec.mjs'", JSON.stringify(file('../baseline/app/chat_wire_codec.mjs').href)));
const {preparePilot,PROTOCOL,estimate} = await import(pilotURL);
const info = JSON.parse(source(file('../BASELINE.json')));
const fromApp = name => {
  const raw = readFileSync(info.app+'/'+name);
  assert.equal(hash(raw),info.sources[name]);
  return raw.toString('utf8').replaceAll('\r\n','\n');
};
const python = spawn('C:/Python314/python.exe',['-B','-X','utf8',fileURLToPath(file('./fixture.py'))],
  {windowsHide:true,stdio:['pipe','pipe','inherit']});
const replies = createInterface({input:python.stdout,crlfDelay:Infinity})[Symbol.asyncIterator]();
async function flask(path, options={}) {
  const binary = options.headers?.['Content-Type'] === 'application/octet-stream';
  const data = options.body ? Buffer.from(options.body).toString('base64') : '';
  python.stdin.write(JSON.stringify({path,binary,data})+'\n');
  const reply = await replies.next();
  assert(!reply.done,'Flask closed the local fixture');
  return JSON.parse(reply.value);
}
const pilot = {enabled:true,features:['wire']};
const link = {bytesPerSecond:125000,rttMs:80};
const clock = () => 0;
const traces = [];
const passed = [];
async function run(name, fn) { await fn(); passed.push(name); }
async function call(path, options) {
  const res = await flask(path,options);
  assert.equal(res.code,200,JSON.stringify(res.body));
  traces.push([path,res.body.index,options.body.length,asJSON(res.body).length]);
  return res.body;
}
async function submit(data, expected) {
  const reply = await flask('/api/chat-jobs',{body:data});
  assert.equal(reply.code,202,JSON.stringify(reply.body));
  assert.equal(reply.restored,hash(expected));
}
const session = (await flask('/api/chat-jobs/session')).body, legacy = await createSessionTransport(session);
const config = {pilot,legacy,call,clock,link};
assert(legacy && session.wire.bases.length===2);
const account = session.account;
let sequence=1;
const message = (content, conv='synthetic') => ({
  account, request_id:'00000000-0000-4000-8000-'+String(sequence++).padStart(12,'0'), iald_conv:conv, stream:true, iald_mode:'think', temperature:0.7,
  messages:[{role:'user',content}],
});
const noise = Buffer.concat(Array.from({length:65536},(_,i)=>createHash('sha256').update('fixture-'+i).digest()));
const image = {type:'image_url', image_url:{url:'data:image/png;base64,'+noise.toString('base64')}};
const doc = '\n\n[ARQUIVO: amostra.txt]\n'+noise.subarray(0,80000).toString('base64')+'\n[FIM]\n';
const photo = conv => asJSON(message([image,{type:'text',text:'Leia Ψ'}],conv));
const mixed = (text, conv='mixed') => asJSON(message([image,{type:'text',text:doc+'\n'+text}],conv));
const prefix = name => {
  const line = fromApp('app/'+name).split('\n').find(s=>s.startsWith('export const SYSTEM_PROMPT'));
  return JSON.parse(line.slice(line.indexOf(' = ')+3,-1)).replace(/\/no_think\s*$/,'');
};
const withPrefix = (base,txt) => {
  const obj = message(txt);
  obj.messages.unshift({role:'system',content:base+'\nPreferência sintética 🙂'});
  return asJSON(obj);
};
const measurements = [];
async function suite(){
  await run('legacy for non-participant and failed negotiation',async()=>{
    const raw = withPrefix(prefix('kernel_prompt.js'),'hello');
    for(const eligibility of [{enabled:false,features:['wire']},{enabled:true,features:[]},null]) {
      const got = await preparePilot(raw,session,{...config,pilot:eligibility});
      assert.deepEqual(got.body,(await legacy.prepare(raw)).body);
    }
    const old = await preparePilot(raw,{...session,wire:null},config);
    assert.equal(old.mode,'envelope');
    await assert.rejects(preparePilot(raw,{...session,account:'e'.repeat(64)},config),/account_changed/);
    assert.equal(traces.length,0);
  });
  await run('cost wall',async()=>{
    const sizes = {legacyBytes:10429,finalBytes:7492,extraMs:65,link};
    assert.equal(estimate(sizes).use,false);
    assert.equal(estimate({...sizes,link:{bytesPerSecond:16000}}).use,true);
    assert.equal(estimate({...sizes,link:{bytesPerSecond:NaN}}).use,false);
    assert.equal(estimate({...sizes,extraMs:0,rounds:2}).use,false);
    const bytes = withPrefix(prefix('kernel_prompt.js'),'ok');
    const fallback = await preparePilot(bytes,session,{...config,link:{bytesPerSecond:1e9}});
    assert.notEqual(fallback.mode,PROTOCOL);
  });
  for(const name of ['kernel_prompt.js','kernel_prompt_loja.js']){
    await run('ACOM '+name+' and full integrity',async()=>{
      const raw = withPrefix(prefix(name),'Pedido ✨ 你好 ê 😀');
      const start = performance.now();
      const prepared = await preparePilot(raw,session,{...config,clock:()=>performance.now()});
      const prep = performance.now()-start;
      assert.equal(prepared.mode,PROTOCOL);
      assert(prepared.base);
      await submit(prepared.body,raw);
      measurements.push({name,raw:raw.length,legacy:prepared.cost.legacyBytes,packet:prepared.body.length,
        preparationMs:+prep.toFixed(3),estimatedGainMs:+(prepared.cost.legacyMs-prepared.cost.pilotMs).toFixed(3)});
      const unmatched = await preparePilot(withPrefix('!'+prefix(name),'texto'),session,config);
      assert.notEqual(unmatched.mode,PROTOCOL);
    });
  }
  await run('compressed reduced body',async()=>{
    const raw=withPrefix(prefix('kernel_prompt.js'),'Teste repetido. '.repeat(10000));
    const prepared=await preparePilot(raw,session,config);
    assert.equal(JSON.parse(new TextDecoder().decode(prepared.body)).iald_transport.encoding,'deflate-base64');
    await submit(prepared.body,raw);
  });
  await run('pre-ACK disconnect resumes only missing blocks',async()=>{
    traces.length=0;
    const raw=photo('recovery1');
    const dropped = async(path,opt)=>{
      const response=await call(path,opt);
      if (response.index===1) throw new Error('offline');
      return response;
    };
    await assert.rejects(preparePilot(raw,session,{...config,call:dropped}),/offline/);
    assert.deepEqual(traces.map(x=>x[1]),[undefined,0,1]);
    traces.length=0;
    const resumed=await preparePilot(raw,session,config);
    assert.deepEqual(traces.map(x=>x[1]),[undefined,2,3]);
    assert.equal(resumed.cost.missing,2);
    await submit(resumed.body,raw);
    measurements.push({name:'recovery',legacy:resumed.cost.legacyBytes,estimatedTotal:resumed.cost.totalBytes,
      actualControlBodies:traces.reduce((n,t)=>n+t[2]+t[3],0),sentBlocks:[2,3]});
  });
  await run('ACK altered or wrong scope',async()=>{
    const raw=photo('ack');
    for (const corruption of ['scope','hash']) {
      const changed=async(path,opt)=>{
        const res=await call(path,opt);
        if(corruption==='scope') res.iald_conv='other';
        else if(path.endsWith('/block')) res.sha256='0'.repeat(64);
        return res;
      };
      await assert.rejects(preparePilot(raw,session,{...config,call:changed}),/wire_(ack_scope|block_ack)/);
    }
  });
  await run('mixed document and image reused in one conversation',async()=>{
    traces.length=0;
    const a=mixed('Questão A?');
    const first=await preparePilot(a,session,config);
    assert.equal(first.references,2);
    assert.equal(first.cost.missing,5);
    await submit(first.body,a);
    measurements.push({name:'first',legacy:first.cost.legacyBytes,estimatedTotal:first.cost.totalBytes,
      actualControlBodies:traces.reduce((n,t)=>n+t[2]+t[3],0),packet:first.body.length});
    traces.length=0;
    const b=mixed('Questão B?');
    const second=await preparePilot(b,session,config);
    assert.equal(second.cost.missing,0);
    assert.equal(second.references,2);
    assert.equal(traces.length,1);
    await submit(second.body,b);
    measurements.push({name:'reuse',legacy:second.cost.legacyBytes,estimatedTotal:second.cost.totalBytes,
      actualControlBodies:traces.reduce((n,t)=>n+t[2]+t[3],0),packet:second.body.length});
    const c=mixed('Questão B?','other');
    assert.equal((await preparePilot(c,session,config)).cost.missing,5);
  });
  await run('ambiguous document markers never cache the question',async()=>{
    traces.length=0;
    const raw=asJSON(message(doc+'\nPergunta\n[FIM]\ncontinua'));
    const result=await preparePilot(raw,session,config);
    assert.notEqual(result.mode,PROTOCOL);
    assert.equal(traces.length,0);
  });
  await run('fast link uses legacy before blocks',async()=>{
    traces.length=0;
    const raw=photo('fast');
    const result=await preparePilot(raw,session,{...config,link:{bytesPerSecond:1e9}});
    assert.notEqual(result.mode,PROTOCOL);
    assert.equal(traces.length,0);
  });
  await run('capacity refusal before transfer',async()=>{
    const raw=photo('capacity');
    const denied=async path=>{
      assert(path.endsWith('/plan'));
      return {protocol:PROTOCOL,account,iald_conv:'capacity',available:false,reason:'wire_capacity'};
    };
    const result=await preparePilot(raw,session,{...config,call:denied});
    assert.equal(result.cost.reason,'wire_capacity');
    assert.deepEqual(result.body,(await legacy.prepare(raw)).body);
  });
  await run('durable job: lost block ACK then lost submit response',async()=>{
    let src = fromApp('app/iald.js');
    src = src.slice(src.indexOf('// Optional local module:'),src.indexOf('\n}',src.indexOf('    forgetOwner()'))+2);
    const fragment=source(file('../integration/iald.js.fragment'));
    const replace=(needle,value)=>{
      assert.equal(src.split(needle).length,2,needle);
      src=src.replace(needle,()=>value);
    };
    replace("import('./iald_transport.mjs')","import('"+file('../baseline/app/iald_transport.mjs').href+"')");
    replace('      byteTransport = negotiated;\n    }','      byteTransport = negotiated;\n    }\n    return session;');
    replace('    await verifyAccount(scope, signal);\n    // An uncertain POST',
      '    const wireSession = await verifyAccount(scope, signal);\n    // An uncertain POST');
    replace('    const prepared = byteTransport\n      ? await byteTransport.prepare(new TextEncoder().encode(fullJSON)) : { body: fullJSON };',
      fragment.slice(fragment.indexOf('    let prepared;')).replace("import('./iald_pilot_wire.mjs')","import('"+pilotURL+"')"));
    const {createDurableChatJobs}=await import(esm(src+'\nexport {createDurableChatJobs};'));
    const map=new Map(),storage={getItem:k=>map.get(k)??null,setItem:(k,v)=>map.set(k,v),removeItem:k=>map.delete(k)};
    let submits=0,recovered=0,drop=true,revoked=false;
    const blocks=[];
    const request=async(path,opt)=>{
      if(path==='/api/iald/pilot')return Response.json(pilot);
      if(path==='/api/chat-jobs' && opt.method==='POST'){
        const result=await flask(path,opt);
        assert.equal(result.code,202);
        submits++;
        throw Error('lost final response');
      }
      if(path==='/api/chat-jobs/session' || path.startsWith('/api/iald/wire/')){
        const {body,code}=await flask(path,opt);
        if(revoked && path.endsWith('/session'))delete body.wire;
        if(path.endsWith('/block')){
          blocks.push(body.index);
          if(drop){drop=false;throw Error('lost ACK');}
        }
        return Response.json(body,{status:code});
      }
      if(path.startsWith('/api/chat-jobs/')){
        recovered++;
        return Response.json({error:'synthetic stop'},{status:404});
      }
      throw Error('unexpected request');
    };
    const payloads = new Map();
    const payloadStore = {put:async (o,kind,body)=>{payloads.set(o,body);return 'pointer';},
      get:async o=>payloads.get(o)};
    const jobs=createDurableChatJobs({request,storage,payloadStore});
    jobs.setOwner(account);
    const original=message([image,{type:'text',text:'uma mensagem'}],'durable');
    const initial=await jobs.begin(original);
    await assert.rejects(jobs.stream(initial).next());
    assert.equal(jobs.pending()[0].attempted,false);
    assert.equal(submits,0);
    assert.deepEqual(blocks,[0]);
    assert.equal(jobs.pending()[0].wire_upload,true);
    assert.equal(jobs.pending()[0].payload,null);
    revoked=true;
    await assert.rejects(jobs.stream(jobs.pending()[0]).next(),/Retomada/);
    assert.equal(submits,0);
    revoked=false;
    await assert.rejects(jobs.stream(jobs.pending()[0]).next());
    assert.deepEqual(blocks,[0,1,2,3]);
    assert.equal(jobs.pending()[0].attempted,true);
    assert.equal(submits,1);
    await assert.rejects(jobs.stream(jobs.pending()[0]).next());
    assert.equal(submits,1);
    assert.equal(recovered,1);
    assert.equal(jobs.pending()[0].request_id,initial.request_id);
  });
}
try{
  await suite();
  console.log(JSON.stringify({passed,measurements,node:process.version}));
}catch(error){
  console.error('Passed before failure:',passed);
  console.error(error.name,String(error.message).slice(0,220));
  for (const line of String(error.stack).split('\n').filter(s=>s.includes('/test_client.mjs:')))
    console.error(line.slice(0,250));
  process.exitCode=1;
}finally{
  const exit=once(python,'exit');
  python.stdin.end();
  const [rc]=await exit;
  assert.equal(rc,0);
}
