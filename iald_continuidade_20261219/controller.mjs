import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {randomUUID} from 'node:crypto'
const {createPrivateChatController} = await import('data:text/javascript;base64,'+readFileSync('C:/IALD/projetos_pyhton/IALD/app/owner_office.js').toString('base64'))
const replies=JSON.parse(readFileSync(0,'utf8'))
let steps=[],handle=null
const api={
  preflight: async req=>{
    const ans=replies.shift(); steps.push(ans.route)
    assert.equal(req.messages.at(-1).role,'user')
    if(handle && ans.route==='private') assert.equal(req.private_handle,handle)
    handle=ans.private_handle
    return ans
  },
  start:async req=>{
    assert.ok(handle && req.private_handle===handle)
    steps.push('start')
    return {job_id:req.request_id,private_conversation_id:handle,status:'running'}
  },
  get:async req=>({status:'completed',job_id:req.job_id,answer:'fixture'})
}
const create=()=>createPrivateChatController({api,uuid:randomUUID,getConversationId:()=>'sample'})
const chat=create()
for(const m of ['Qual a situação do processo de execução?', 'Aprofunde.']){
  const permit=await chat.submit({message:m})
  assert.equal(permit.route,'private')
  assert.equal(chat.isCurrentPublicPermit(permit),false)
  await chat.poll()
  assert.equal(chat.snapshot().busy,false)
}
assert.equal(chat.snapshot().messages.length,4)
chat.destroy()
const locked=create()
assert.equal((await locked.submit({message:'Escritório'})).route,'blocked')
locked.destroy()
const clean=create()
const ok=await clean.submit({message:'Veja no caso de erro como repetir o cálculo.'})
assert.ok(clean.isCurrentPublicPermit(ok))
assert.deepEqual(steps,['private','start','private','start','reauthenticate','public'])
clean.destroy()
console.log(JSON.stringify({steps,follow_up:true,tests:'synthetic private controller and server preflight'}))