// Isolated controllers. Bind the two unchanged transport imports to the baseline.
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
// Adapted from review_client_r3.mjs. The previously reproduced block is now a failing assertion.
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
const root=path.dirname(fileURLToPath(import.meta.url));
const s=path.resolve(root,'../../rc3/stage'),a=process.env.IALD_STATIC_ROOT||'C:/IALD/projetos_pyhton/IALD';
const read=(p,n)=>fs.readFileSync(path.join(p,'app',n),'utf8');
const url=n=>pathToFileURL(path.join(a,'app',n)).href;
const source=fs.readFileSync(path.join(root,'iald.js'),'utf8');
const slice=(start,end)=>{
 const i=source.indexOf(start),j=source.indexOf(end,i);
 assert(i>=0&&j>i);
 return source.slice(i,j);
};
const owner='a'.repeat(64),other='b'.repeat(64),report={};
const reading=slice('const readingPilot = (','function guardar(chave');
const element=()=>({children:[],style:{removeProperty(){}},setAttribute(){},removeAttribute(){},toggleAttribute(){},addEventListener(){},removeEventListener(){},append(){},appendChild(){},remove(){},before(){},hidden:false});
const canvas=element();
const dom={documentElement:{hasAttribute:()=>false},getElementById:id=>id==='conversa-interna'?canvas:element(),addEventListener(){},removeEventListener(){}};
let grant=true,probes=0,who;
const ui=new Function('document','el','fetchIALD','backgroundOwner',
"const window={}, S={}, conversationScroll=null, artifactAccessUI=null, DEMO=false, tokenApp=()=>'', portaoNecessario=()=>false, backgroundHidden=()=>false, ownerPrivateActive=()=>false;"+
reading+";return {readingPilot,stableReadingPrefix}")(dom,element,async()=>{
 probes++;
 return Response.json(grant?{enabled:true,features:['client'],account:who}:{enabled:false,features:[]});
},other);
await ui.readingPilot.authorize();
report.grantWithoutServerAccount=ui.readingPilot.active();
assert(!ui.readingPilot.active());
who=owner;
await ui.readingPilot.authorize();
assert(!ui.readingPilot.active());
who=other;
await ui.readingPilot.authorize();
assert(ui.readingPilot.active());
report.identity={missingDenied:true,wrongDenied:true,matchingGranted:true};
grant=false;
await ui.readingPilot.authorize();
report.afterDisabledOnSamePage={active:ui.readingPilot.active(),probes};
assert(!ui.readingPilot.active());
ui.readingPilot.reset();
await ui.readingPilot.authorize();
assert(!ui.readingPilot.active());
report.singleParagraphVisible=ui.stableReadingPrefix('texto '.repeat(1000)).length;
assert.equal(ui.stableReadingPrefix("first\n\nsecond"),"first\n");
const codec=await import(url('chat_wire_codec.mjs'));
const transport=await import(url('iald_transport.mjs'));
const pilotRaw=read(s,'iald_pilot_wire.mjs').replace("'./chat_wire_codec.mjs'",JSON.stringify(url('chat_wire_codec.mjs')));
const pilotWire=await import("data:text/javascript;base64,"+Buffer.from(pilotRaw).toString('base64'));
// Inject a fixed timing profile into the real estimator for deterministic selection.
const deterministicWire={...pilotWire,preparePilot:(data,session,options)=>pilotWire.preparePilot(data,session,
  {...options,clock:()=>0,negotiationMs:0,link:{rttMs:5,bytesPerSecond:64000}})};
const factory=new Function('loadByteTransport','pilotWire',slice('const TERMINAL_JOB_STATUSES','// Account-scoped durable JSON')+
 slice('const THINK_MAX_TOKENS','// Called only after a complete stream').replace("import('./iald_pilot_wire.mjs')","Promise.resolve(pilotWire)")+
 ';return createDurableChatJobs')(async()=>transport,deterministicWire);
const session={account:owner,transport:{protocol:codec.PROTOCOL,codec:codec.CODEC,query:codec.QUERY,bases:false},
 wire:{protocol:pilotWire.PROTOCOL,profile:pilotWire.PROFILE,ttl:900,block_bytes:524288,bases:[]}};
report.codec=await codec.codecAvailable();
const payload={iald_conv:'conv',iald_mode:'think',stream:true,messages:[{role:'user',content:[{type:'image_url',image_url:{url:'data:image/png;base64,'+Buffer.alloc(200000,11).toString('base64')}}]}]};
const bytes=Buffer.alloc(200000);
let seed=555;
for(let i=0;i<bytes.length;i++){ seed=(Math.imul(seed,1664525)+1013904223)>>>0;bytes[i]=seed>>>24; }
payload.messages[0].content[0].image_url.url='data:image/png;base64,'+bytes.toString('base64');
async function run(mode){
 let plan=0,blocks=0,posts=0,lookups=0,newBlocked=false,acks=0;
 const db=new Map();
 const storage={getItem:k=>db.get(k)??null,setItem:(k,v)=>db.set(k,v)};
 const mock=async(route,opts)=>{
  if(route==='/api/chat-jobs/session')return Response.json(session);
  if(route==='/api/iald/pilot')return Response.json({account:owner,enabled:true,features:['wire']});
  if(route.endsWith('/plan')){
    plan++;
    if(mode==='lostPlan')throw new Error('synthetic loss');
    const input=JSON.parse(new TextDecoder().decode(opts.body));
    return Response.json({...input,slots:input.items.map(item=>({...item,ref:'X'.repeat(32),ttl_ms:900000,have:[],complete:false}))});
  }
  if(route.endsWith('/block')){
    blocks++;
    if(mode==='lostBlock'||mode==='cancelBlock')throw new Error('synthetic loss');
    if(mode==='block')return Response.json({error:'wire_denied',no_dispatch_this_submission:true,automatic_retry:false},{status:403});
    const buffer=Buffer.from(opts.body),header=JSON.parse(buffer.subarray(4,4+buffer.readUInt32BE(0)));
    return Response.json({...header,complete:true});
  }
  if(route==='/api/chat-jobs' && opts.method==='POST'){
   posts++;
   if(mode==='lostPost')throw new Error('synthetic loss');
   const wire=JSON.parse(new TextDecoder().decode(opts.body));
   assert.equal(wire.iald_transport.protocol,session.wire.protocol);
   return Response.json({code:'reference_unavailable',no_dispatch_this_submission:true,automatic_retry:false},{status:410});
  }
  if(route==='/api/chat-jobs')return Response.json({account:owner,jobs:[]});
  if(route.endsWith('/ack')){acks++;return Response.json({ok:true});}
  if(route.startsWith('/api/chat-jobs/')){lookups++;return Response.json({error:'absent'},{status:404});}
  throw Error('Unexpected mock path');
 };
 let jobs=factory({request:mock,storage});jobs.setOwner(owner);
 let job=await jobs.begin(payload);
 const failures=[];
 let saved=0,skipped=0;
 async function submit(_,job){
  try{await jobs.stream(job).next();}catch(e){
    failures.push({http:e.httpStatus,pending:e.pending,terminal:!!e.terminal,noRetry:!!e.noRetry});
    if(e.terminal)await jobs.delivered(job,async()=>{saved++;});
    if(mode==='cancelBlock')await jobs.cancel(job);
  }
 }
 await submit(null,job);
 jobs=factory({request:mock,storage});jobs.setOwner(owner);
 const notices=[];
 const recover=new Function('backgroundJobs','backgroundOwner','transmitir','avisarBackground',
  "const S={ativaId:'conv',conversas:[{id:'conv',background_owner:backgroundOwner}]}, DEMO=false,backgroundHidden=()=>false,portaoNecessario=()=>false,backgroundEpoch=1,identificarContaBackground=async()=>{},conversaDoJob=()=>S.conversas[0],agendarRecuperacaoBackground=()=>{};let backgroundRecovery=false,backgroundRecoveryAgain=false;"+
  slice('async function recuperarRespostasBackground()', 'function respostaPendenteBackground()')+
  ';return recuperarRespostasBackground')(jobs,owner,submit,msg=>notices.push(msg));
 await recover();
 skipped=notices.filter(msg=>msg.includes('bloco')).length;
 assert.equal(skipped,notices.length);
 const remaining=jobs.pending()[0];
 try{await jobs.begin(payload);}catch(e){newBlocked=!!e.pending;}
 return {plan,blocks,posts,lookups,acks,newBlocked,saved,skipped,originalPending:Number(!!remaining),attempted:remaining?.attempted,wire_pending:remaining?.wire_pending,lookup_only:remaining?.lookup_only,local_cancel:remaining?.local_cancel,failures};
}
report.refusal=await run('final');
report.block=await run('block');

report.lostPlan=await run('lostPlan');
report.lostBlock=await run('lostBlock');
report.lostPost=await run('lostPost');
report.cancelBlock=await run('cancelBlock');
assert.equal(report.refusal.originalPending,0);
assert.equal(report.block.originalPending,0);
assert.equal(report.refusal.saved,1);
assert.equal(report.block.saved,1);
assert.equal(report.lostPost.posts,1);
assert.equal(report.lostBlock.blocks,1);
for(const state of [report.lostBlock,report.lostPlan,report.cancelBlock]){
 assert.equal(state.skipped,0);
 assert.equal(state.posts,0);
 assert.equal(state.saved,1);
 assert.equal(state.acks,0);
 assert.equal(state.lookups,0);
 assert.equal(state.originalPending,0);
 assert.equal(state.newBlocked,false);
 assert.equal(state.plan,1);
 assert.equal(state.failures[0].terminal,true);
}
assert.equal(report.lostPost.lookups,1);
assert.equal(report.lostPost.newBlocked,true);
assert.equal(report.lostPost.lookup_only,true);
assert.equal(report.lostPost.saved,0);
assert.equal(report.lostPost.acks,0);
assert.equal(report.lostPlan.blocks,0);
assert.equal(report.cancelBlock.blocks,1);
const docPart=new Function("const bytes=s=>new TextEncoder().encode(s);"+
  pilotRaw.slice(pilotRaw.indexOf('function documentPart'),pilotRaw.indexOf('function imagePart'))+
  ';return documentPart')();
const doc=name=>'\n\n[ARQUIVO: '+name+']\n'+'x'.repeat(5000)+'\n[FIM]\n';
const simple=doc('sample1'),combo=simple+doc('sample2');
assert.equal(docPart(simple+'\nquestion').tail,'\nquestion');
assert.equal(docPart(combo+'\nquestion').tail,'\nquestion');
assert.equal(docPart(simple+'\nquestion\n[FIM]\nextra'),undefined);
assert.equal(docPart('words'),undefined);
report.documents={single:true,adjacent:true,ambiguousFooterRejected:true,plainIgnored:true};
report.sha256=createHash('sha256').update(source).digest('hex');
report.result='PASS';
fs.writeFileSync(path.join(root,'reference-'+process.env.RUN_ID+'.json'),JSON.stringify(report,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(report));
