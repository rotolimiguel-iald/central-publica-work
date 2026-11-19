"""Deposita a edição verificada no túnel. As versões anteriores permanecem no acervo."""
from pathlib import Path
import json,sys,shutil,hashlib,subprocess as sp
W=Path(__file__).parent
sys.path.insert(0,str(W.parent))
from bootstrap import cli,ACTOR,REF
P=Path('C:/IALD/Artigo/Haja_Luz/A Ponte e o Um/video_um/delivery_v411')
A=W/'auditoria'
D=Path('C:/IALD/Central de Patentes/Chatgpt/TUNEL/DO_CHATGPT/ORDEM_022/ADENDO_I/v411')
D.mkdir(parents=True,exist_ok=True)
def j(p): return json.loads(p.read_bytes())
def pin(p):
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(path=str(p),bytes=p.stat().st_size,sha256=h)
def copy(src,dst):
    dst.parent.mkdir(parents=True,exist_ok=True)
    if dst.exists():
        assert pin(src)['sha256']==pin(dst)['sha256'],dst
    else:
        temp=dst.with_name(dst.name+'.partial')
        shutil.copyfile(src,temp)
        assert pin(src)['sha256']==pin(temp)['sha256']
        temp.replace(dst)
def write(p,data):
    b=(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode()
    if p.exists():
        assert p.read_bytes()==b,p
    else:p.write_bytes(b)
def command(receipt,args):
    if receipt.is_file():return
    r=sp.run([sys.executable,'-B','-X','utf8',*map(str,args)],capture_output=True,text=True,encoding='utf8')
    if r.returncode:raise RuntimeError(r.stdout+r.stderr)
    write(receipt,json.loads(r.stdout))
def run():
    m=P/'PUBLIC_DELIVERY_V7.json'; manifest=j(m)
    q=j(A/'QA_V411.json')
    bridge=A/'staging_integracao/final'
    if not bridge.exists():raise ValueError('staging final')
    stage_snapshot=D/'STAGING.json' if (D/'STAGING.json').exists() else bridge/'CONFERENCIA.json'
    staged=j(stage_snapshot)
    assert staged['status']=='FINAL_CONFERIDO' and staged['manifesto_standalone_sha256']==pin(m)['sha256']
    assert q['status']=='APROVADO' and not q['issues'] and (W/'MUX_FORMULA_R2.ok').is_file()
    player=P.parent/'Chatgpt/player_v411_validation/STATUS_PLAYER.json'
    assert j(player)['estado']=='PLAYER_LABORATORIO_FINAL_PASS'
    dest=D/'delivery_v411'
    assets=manifest['public_files']
    for row in assets:
        src=P/row['path']
        assert pin(src)['sha256']==row['sha256']
        copy(src,dest/row['path'])
    copy(m,dest/m.name)
    pointer=bridge/'entrada'/m.name
    copy(pointer,D/m.name)
    copy(A/'MUDANCAS_GERENCIA.md',D/'MUDANCAS_GERENCIA.md')
    copy(A/'QA_V411.json',D/'QA_V411.json')
    copy(player,D/'PLAYER_OFFLINE.json')
    copy(W/'som/FORMULA_R2.json',D/'FORMULA_R2.json')
    sys.path.insert(0,str(W/'som'))
    import edit
    captions=json.loads((P/'captions.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))
    scenes=json.loads((P/'scenes.js').read_text(encoding='utf8').split('=',1)[1].strip().rstrip(';'))
    cuts={}
    for f in (1,2):
        for lang in ('en','pt-BR'):
            cues=captions[str(f)][lang]
            table=[]
            for scene,keys in zip(scenes[str(f)],edit.CUT[f]+[edit.EPILOGUE],strict=True):
                entries=[c for c in cues if scene['start']<=c['start']<scene['end']]
                assert len(entries)==len(keys),(f,scene['key'],len(entries),len(keys))
                for c,k in zip(entries,keys):
                    table.append({'chapter':scene['key'],'start':c['start'],'end':c['end'],'text':c['translations'][lang],
                                  'audio_source':('V7, fala '+str(k+1)+' do capítulo') if isinstance(k,int) else ('WinRT local, '+k),
                                  'video':'Nova montagem v411; epílogo novo.' if scene['key']=='hubble' else 'Reenquadramento V7 com novo painel, gráfico e tempo dobrado.'})
            cuts[f'filme{f}_{lang}']=table
    write(D/'DECISOES_DE_MONTAGEM.json',cuts)
    copy(stage_snapshot,D/'STAGING.json')
    if (A/'ASR_CLIPS.json').exists():copy(A/'ASR_CLIPS.json',D/'ASR_CLIPS.json')
    receipt=D/'RESULTADO.json'
    result=dict(status='ENTREGUE_PARA_GERENCIA',source='v411',version='v411',source_seal_timestamp=manifest['source_seal_timestamp'],source_sha256=manifest['source_sha256'],delivery=pin(D/m.name),manifest=pin(dest/m.name),public_files=len(assets),public_bytes=sum(x['bytes'] for x in assets),anchors=staged['anchors'],anchors_all_ok=True,published=False,films=[dict(number=i,seconds=d,chapters=c) for i,d,c in [(1,500,10),(2,772,11)]],actors={'reused':{'en':'Andrew','pt-BR':'Antonio'},'new':{'en':'David','pt-BR':'Daniel'}},notes='Timbres distintos nos trechos novos e reaproveitados. Os 720p usam H.264. Versões WebM 1080p nas duas línguas. Arte de campo reaproveitada, quadros e montagem novos. Aprovação da integração pertence à gerência.')
    result['authorized_counts']={'proof_ladder_clean':staged['escada'],'proof_ladder_total':staged['escada']}
    if receipt.exists() and 'authorized_counts' not in j(receipt):
        first=j(receipt)
        assert first=={k:v for k,v in result.items() if k!='authorized_counts'}
        copy(receipt,D/'RESULTADO_R1_SEM_CAMPO_ESCADA.json')
        revision=D/'RESULTADO_R2.tmp'
        write(revision,result)
        revision.replace(receipt)
    else: write(receipt,result)
    # Passa também o recibo autêntico à leitura do integrador, sobre a cópia de staging.
    if not (D/'INTEGRACAO_COM_RECIBO.json').exists():
        sp.run([sys.executable,'-Bu','-X','utf8',A/'ponte_v411.py','--resultado',receipt],check=True)
    assert j(bridge/'CONFERENCIA.json')['resultado_gerencia_sha256']==pin(receipt)['sha256']
    copy(bridge/'CONFERENCIA.json',D/'INTEGRACAO_COM_RECIBO.json')
    copy(bridge/'PLANO_INTEGRACAO.json',D/'PLANO_INTEGRACAO.json')
    rel=str(receipt);proof=pin(receipt)['sha256']
    route={'tipo':'RESULTADO','rota_id':'site.filmes.v7.ordem022.v411','dominio':'SITE_E_PUBLICACAO','titulo':'Dois filmes da v411 renderizados em dois idiomas','resultado':f'{len(assets)} arquivos públicos com hash; filmes de 500 e 772 s. Player e replay offline.','veredito':'ENTREGUE_PARA_GERENCIA','estatuto':'REAL','status':'EXAMINADA','olhou_dados':False,'defeito':'Timbres locais nos trechos novos; disponibilidade pública depende da gerência.','nao_refazer':'Reutilizar bytes e hashes do pacote.','proximo_passo':'Aceite e publicação pela gerência.','onde':str(D),'artefatos':[rel,str(dest/m.name)],'refs':['site.filmes.v7.ordem022']}
    route['rota_id']='site.filmes.v7.ordem022'
    write(W/'ROTA_V411_R2.json',route)
    command(W/'BOARD_V411.json',[Path('C:/IALD/PROGRAMA_IALD/iald.py'),'avancar','F0.FILMES_V7_20261024','--quem',ACTOR['id'],'--status','ENTREGUE','--evidencia',rel,'--nota','Montagem v411 entregue no túnel para revisão e publicação da gerência.'])
    command(W/'MAPA_V411.json',[Path('C:/IALD/MAPA_DE_ROTAS/rotas.py'),'registrar',W/'ROTA_V411_R2.json','--quem',ACTOR['id']])
    mem='C:/IALD/MEMORIA_IALD/session_memory.py'
    if not (W/'ACOM_V411.json').exists():
        state=cli(mem,{'operation':'get','reference':str(REF)})['result']
        update=cli(mem,{'operation':'transition','reference':str(REF),'actor':ACTOR,'expected_revision':state['revision'],'event_id':'filmes-v411-render-entregue-R1','changes':{'records':[{'id':'filmes_v411_edicao','kind':'fact','statute':'REAL','text':'Dois filmes v411 entregues ao túnel, versões narradas PT e EN com quatro legendas e laboratório offline. Durações 500 s e 772 s. Publicação pela gerência.','sources':[{'kind':'artifact','ref':rel,'sha256':proof}]}],'flow':{'phase':'filmes_v411_entregues','next_action':'Gerência revisa o pacote por hash e decide a publicação.'}}})
        write(W/'ACOM_V411.json',update)
    print(receipt,proof)
if __name__=='__main__':run()

