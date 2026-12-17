// R02, R04. Same extraction boundaries and wire negotiation as review_client_rc2.mjs.
// All storage, responses and caller identities are synthetic. No network access.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createHash } from 'node:crypto';
import assert from 'node:assert/strict';
const folder=path.dirname(fileURLToPath(import.meta.url));
const current=path.join(folder,'iald.js');
const baseline=path.resolve(folder,'../../rc2/stage/app');
const app=path.join(process.env.IALD_STATIC_ROOT || 'C:/IALD/projetos_pyhton/IALD','app');
const url=name=>pathToFileURL(path.join(app,name)).href;
const source=fs.readFileSync(current,'utf8');
const hash=value=>createHash('sha256').update(value).digest('hex');
const piece=(start,end)=>{
  const i=source.indexOf(start),j=source.indexOf(end,i);
  assert(i>=0&&j>i);return source.slice(i,j);
};
const codec=await import(url('chat_wire_codec.mjs'));
const transport=await import(url('iald_transport.mjs'));
const rawWire=fs.readFileSync(path.join(baseline,'iald_pilot_wire.mjs'),'utf8');
const pilotWire=await import('data:text/javascript;base64,'+Buffer.from(rawWire.replace("'./chat_wire_codec.mjs'",JSON.stringify(url('chat_wire_codec.mjs')))).toString('base64'));
const factory=new Function('loadByteTransport','pilotWire',
  piece('const TERMINAL_JOB_STATUSES','// Account-scoped durable JSON')+
  piece('const THINK_MAX_TOKENS','// Called only after a complete stream').replace("import('./iald_pilot_wire.mjs')","Promise.resolve(pilotWire)")+
  piece('// Called only after a complete stream','const NativePushSidecar')+
  piece('function failedJobNotice','function backgroundFailureText')+
  ';return {createDurableChatJobs,applyChatJobDelivery,failedJobNotice,TerminalChatJobError}')(async()=>transport,pilotWire);
const owner='a'.repeat(64),other='b'.repeat(64);
const session={account:owner,transport:{protocol:codec.PROTOCOL,codec:codec.CODEC,query:codec.QUERY,bases:false},
  wire:{protocol:pilotWire.PROTOCOL,profile:pilotWire.PROFILE,ttl:900,block_bytes:524288,bases:[]}};
const results={hash:hash(source),wireHash:hash(rawWire),codec:await codec.codecAvailable(),checks:[],cases:{}};
const check=(title,condition)=>{assert.ok(condition,title);results.checks.push(title);};
const response=(value,status=200)=>Response.json(value,{status});
const message='Pergunta humana sintética, sem envio real.';
const image=Buffer.alloc(400000);
let seed=555;
for(let i=0;i<image.length;i++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;image[i]=seed>>>24;}
const user={role:'user',content:[{type:'image_url',image_url:{url:'data:image/png;base64,'+image.toString('base64')}},{type:'text',text:message}]};
const intent={iald_conv:'conv',iald_mode:'think',stream:true,messages:[user]};
const refused={error:'wire_denied',no_dispatch_this_submission:true,automatic_retry:false};
function fixture(mode){
  const db=new Map(),attachments=new Map();
  const storage={getItem:k=>db.get(k)??null,setItem:(k,v)=>db.set(k,v)};
  const payloadStore={
    async put(a,k,value){const ref={owner:a,kind:k,hash:hash(value)};attachments.set(ref.hash,value);return ref;},
    async get(a,k,ref){assert.equal(ref.owner,a);return attachments.get(ref.hash);},
    async remove(a,k,ref){assert.equal(ref.owner,a);attachments.delete(ref.hash);}
  };
  const rec={plans:0,blocks:0,posts:0,checks:0,acks:0};
  const cases=results.cases;cases[mode]=rec;
  let controller, rid;
  const api=async(route,opts)=>{
    if(route==='/api/chat-jobs/session')return response(session);
    if(route==='/api/iald/pilot')return response({account:mode==='switched'?other:owner,enabled:true,features:['wire']});
    if(route.endsWith('/plan')){
      rec.plans++;
      if(mode==='plan')return response(refused,409);
      const body=JSON.parse(new TextDecoder().decode(opts.body));
      return response({...body,slots:body.items.map(item=>({...item,ref:'X'.repeat(32),ttl_ms:900000,have:[],complete:false}))});
    }
    if(route.endsWith('/block')){
      rec.blocks++;
      if(mode==='block'||mode==='failedSave')return response(refused,403);
      if(mode==='block404')return response({error:'absent'},404);
      if(mode==='blockLost')throw new TypeError('offline');
      if(mode==='blockSwitch'){controller.setOwner(other);return response(refused,403);}
      const buf=Buffer.from(opts.body),head=JSON.parse(buf.subarray(4,4+buf.readUInt32BE(0)));
      return response({...head,complete:true});
    }
    if(route==='/api/chat-jobs'&&opts.method==='POST'){
      rec.posts++;
      const wire=JSON.parse(new TextDecoder().decode(opts.body));
      rec.protocol=wire.iald_transport?.protocol;rid=wire.request_id;
      if(mode==='final')return response({...refused,code:'reference_unavailable'},410);
      if(mode==='final404')return response({error:'absent'},404);
      if(mode==='flagString')return response({...refused,no_dispatch_this_submission:'true'},410);
      if(mode==='missingFlag')return response({no_dispatch_this_submission:true},410);
      if(mode==='finalSwitch'){controller.setOwner(other);return response(refused,410);}
      if(mode==='admitted')return response({id:rid,status:'running',conversation_id:'conv'});
      throw new TypeError('dropped response');
    }
    if(route==='/api/chat-jobs')return response({account:owner,jobs:[]});
    if(route.endsWith('/ack')){rec.acks++;return response({ok:true});}
    if(route.startsWith('/api/chat-jobs/')){
      rec.checks++;
      if(mode==='admitted')return response({id:rid,conversation_id:'conv',status:'completed',cursor:1,has_more:false,events:[{seq:1,data:'[DONE]'}]});
      return response(mode==='lookupFlags'?refused:{error:'absent'},404);
    }
    throw Error('unhandled test request');
  };
  const restart=()=>{controller=factory.createDurableChatJobs({request:api,storage,payloadStore});controller.setOwner(owner);return controller;};
  return {restart,rec,attachments};
}
async function fail(q,job){
  let failure;
  try{await q.stream(job).next();}catch(error){failure=error;}
  assert(failure);return failure;
}
async function rejection(mode){
  const {restart,rec,attachments}=fixture(mode);
  let q=restart(),job=await q.begin(intent),err=await fail(q,job);
  check(mode+' terminal classification',err instanceof factory.TerminalChatJobError&&err.status==='failed'&&err.terminal&&err.wireRefused&&err.noRetry);
  check(mode+' terminal message',err.message.includes('revise a mensagem')&&err.message.includes('envie outra vez'));
  check(mode+' persisted before cleanup',q.pending().length===1&&q.pending()[0].wire_refused&&q.pending()[0].conversation_id==='conv');
  const c={id:'conv',mensagens:[user]};
  if(mode==='failedSave'){
    await assert.rejects(q.delivered(job,async()=>{throw Error('history unavailable');}));
    check('failed history retained',q.pending().length===1&&attachments.size===1&&!rec.acks);
  }
  q=restart(); [job]=await q.discover(()=>true);err=await fail(q,job);
  check(mode+' refused after reload',err.wireRefused&&err.status==='failed');
  const notice=factory.failedJobNotice(err,null);
  const save=async()=>{factory.applyChatJobDelivery(c,job,{notice,status:err.status});};
  await q.delivered(job,save);
  await save();
  check(mode+' history correct and idempotent',c.mensagens.length===1&&c.mensagens[0].content[1].text===message&&
    c.chat_job_deliveries[job.request_id].status==='failed'&&c.chat_job_deliveries[job.request_id].notice.tipo==='envio_local_bloqueado');
  rec.remaining=q.pending().length;
  check(mode+' locally cleared',rec.remaining===0&&attachments.size===0&&rec.acks===0&&rec.checks===0);
  check(mode+' exactly one transport',rec.plans===1&&rec.blocks===(mode==='plan'?0:1)&&rec.posts===(mode==='final'?1:0));
  const next=await q.begin(intent);
  check(mode+' new intent admitted',job.request_id!==next.request_id);
}
async function uncertain(mode){
  const {restart,rec}=fixture(mode);
  let q=restart(),job=await q.begin(intent);
  const first=await fail(q,job);
  check(mode+' not terminal',first.pending&&!first.terminal);
  q=restart();[job]=await q.discover(()=>true);
  const second=await fail(q,job);
  const isBlock=mode.startsWith('block');
  check(mode+' never retransmit',!second.terminal&&q.pending().length===1&&rec.blocks===1&&rec.plans===1&&
    rec.posts===(isBlock?0:1)&&rec.checks===(isBlock?0:1)&&!rec.acks);
  check(mode+' preserved identity',!job.wire_refused&&(isBlock?job.wire_pending:job.lookup_only));
}
async function scoped(mode){
  const {restart,rec}=fixture(mode);const q=restart(),job=await q.begin(intent),err=await fail(q,job);
  check(mode+' old response inert',err.detached&&!err.terminal&&!rec.acks&&!q.pending().length);
  q.setOwner(owner);
  check(mode+' old record preserved',q.pending().length===1&&!q.pending()[0].wire_refused);
  if(mode==='switched')check('account mismatch before transport',!rec.plans&&!rec.posts&&!rec.blocks);
}
async function access(){
  const reading=piece('const readingPilot = (','function guardar(chave');
  const element=()=>({children:[],style:{removeProperty(){}},setAttribute(){},removeAttribute(){},toggleAttribute(){},addEventListener(){},removeEventListener(){},append(){},appendChild(){},remove(){},before(){},hidden:false});
  const canvas=element();
  const dom={documentElement:{hasAttribute:()=>false},getElementById:id=>id==='conversa-interna'?canvas:element(),addEventListener(){},removeEventListener(){}};
  let current={enabled:true,features:['client']},calls=0,privateMode=false;
  const ui=new Function('document','el','fetchIALD','ownerPrivateActive',
    "let backgroundOwner='a'.repeat(64); const window={}, S={}, conversationScroll=null, artifactAccessUI=null, DEMO=false, tokenApp=()=>'', portaoNecessario=()=>false, backgroundHidden=()=>false;"+
    reading+";return {p:readingPilot,account:value=>backgroundOwner=value}")(dom,element,async()=>{calls++;return typeof current==='function'?current():response(current);},()=>privateMode);
  const {p}=ui;
  await p.authorize();check('no account refused',!p.active());
  current={...current,account:owner};await p.authorize();check('matching account',p.active());
  current={...current,enabled:false};await p.authorize();check('same-page revocation',!p.active()&&calls===3);
  current={account:owner,enabled:true,features:['client']};await p.authorize();
  let release;
  current=()=>new Promise(resolve=>{release=resolve;});
  const late=p.authorize();ui.account(other);
  current={account:other,enabled:true,features:['client']};await p.authorize();
  release(response({account:owner,enabled:false,features:[]}));await late;
  check('delayed A cannot clear B',p.active());
  current={...current,account:owner};await p.authorize();check('A response rejected for B',!p.active());
  current={...current,account:other};await p.authorize();
  privateMode=true;p.privacyChanged();check('private scope',!p.active());
  privateMode=false;p.privacyChanged();check('restored same public identity',p.active());
  current=()=>{throw Error('offline');};await p.authorize();check('renewal failure',!p.active());
  current=()=>new Promise(resolve=>{release=resolve;});const delayed=p.authorize();
  p.reset();release(response({account:other,enabled:true,features:['client']}));await delayed;
  check('delayed approval after logout',!p.active());
}
try {
  assert(results.codec);
  await access();
  for(const mode of ['block','final','plan','failedSave'])await rejection(mode);
  for(const mode of ['final404','finalLost','lookupFlags','flagString','missingFlag','block404','blockLost'])await uncertain(mode);
  for(const mode of ['switched','blockSwitch','finalSwitch'])await scoped(mode);
  const {restart,rec}=fixture('admitted');const q=restart(),job=await q.begin(intent);
  const done=await q.stream(job).next();
  check('normal job finishes',done.value==='data: [DONE]'&&job.id&&rec.protocol===pilotWire.PROTOCOL);
  await q.delivered(job,async()=>{});
  check('normal ACK retained',rec.acks===1&&q.pending().length===0);
  results.result='PASS';
} catch(err){
  results.result='FAIL';results.error=String(err.stack).slice(0,1200);console.error(results.error);process.exitCode=1;
} finally {
  fs.writeFileSync(path.join(folder,'wire-'+process.env.RUN_ID+'.json'),JSON.stringify(results,null,2)+'\n',{flag:'wx'});
  console.log(results.result,results.checks.length,results.cases.block,results.cases.final);
}
