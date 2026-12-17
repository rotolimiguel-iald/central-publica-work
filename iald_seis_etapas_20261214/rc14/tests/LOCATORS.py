from pathlib import Path
import json, sys, collections, time, re, statistics
stage=Path(__file__).resolve().parents[1]/'stage'
sys.path.insert(0,str(stage))
import iald_pilot as m, iald_pilot_catalog as cat
root=Path('C:/IALD/projetos_pyhton/IALD')
cfg=json.loads((stage/'.iald_runtime/pilot/owner.json').read_bytes())['catalog']
old=m.ROOT;m.ROOT=root;snap=m._snapshot();m.ROOT=old
m._snapshot=lambda:snap
data=cat.load(stage,cfg,snap)
assert data['pr']['head']==cfg['pr']['head']
expected={'ONomeProprio':'PR_CANDIDATE','o_nome_que_so_diz_nome_sai':'PR_CANDIDATE',
          'a_letra_sem_oposto_e_lida_de_graca':'PR_CANDIDATE','em_oito_nenhuma_das_duas_regras_fala':'PR_CANDIDATE',
          'p_igual_np_nas_classes_do_dicionario':'SEALED_RELEASE','_v415_pnp_md':'RELEASE_DOCUMENT','_v409_sat':'RELEASE_DOCUMENT'}
expected.update({'o_chao_e_zero_sse_tem_nome':'PR_CANDIDATE','meio_nat_por_letra_nao_fecha':'PR_CANDIDATE'})
extra14={'a_abertura_nitida_le_o_sentido': 75, 'o_ocupante_do_posto_e_unico': 95, 'a_recusa_nao_se_confere': 138, 'o_relogio_da_janela': 72, 'o_relogio_cabe_na_largura': 470}
expected.update({x:'PR_CANDIDATE'for x in extra14})
probes={}
for token,layer in expected.items():
    q='Explique '+token
    assert m.is_pinned(q),token
    note=cat.prepare(stage,cfg,snap,q)
    out=note['sources'][0]
    assert out['layer']==layer and (out.get('symbol')==token or Path(out['unit']).stem==token),out
    assert out['sha256'] in {v['sha256'] for v in data['pins'].values()}
    assert note['pr_status']=='UNRATIFIED' and 'sim' not in note
    probes[token]=out
assert probes['o_chao_e_zero_sse_tem_nome']['line']==106 and probes['meio_nat_por_letra_nao_fecha']['line']==56
assert len(data['pins'])==3160
assert all(probes[n]["line"]==t for n,t in extra14.items())
wrong=[]
for q in ['Como renomear a branch `main` no GitHub?', 'Configure `run` no GitHub Actions','Explique `__init__` em Python no GitHub', 'Revisar o PR de Python: `config` e `state`']:
    assert not m.is_pinned(q),q
for q in ['PR: `main`, ONomeProprio.lean', 'GitHub: `run`, `machine`, `tick`, `cfg`, ONomeProprio.lean','Localize ONomeProprio.lean e o teorema o_nome_que_so_diz_nome_sai']:
    assert m.is_pinned(q)
    first=cat.prepare(stage,cfg,snap,q)['sources'][0]
    assert first['unit']=='ONomeProprio.lean',first
    if 'teorema' in q:assert first['line']==36,first
common=['Resuma as notas de viagem do arquivo roteiro.txt', 'Crie um README.md para meu projeto','Revise main.py no GitHub','Configure a variável `MEU_APP_PORT` no GitHub']
for q in common:assert not m.is_pinned(q),q
for q in ['No Lean, compare `run` com ONomeProprio.lean','Localize o teorema o_nome_que_so_diz_nome_sai entre `main` e `run`', 'Lean: `run` `machine` `tick` `cfg` ONomeProprio.lean']:
    hits=cat.prepare(stage,cfg,snap,q)['sources']
    assert hits[0]['unit']=='ONomeProprio.lean' and len(hits)<=5,hits
    if 'teorema' in q:assert hits[0]['line']==36
keep=cat.load
try:
    def denied(*a,**k):raise ValueError('unavailable')
    cat.load=denied
    for q in common+['Como usar o GitHub?']:assert not m.is_pinned(q)
    for q in ['Localize ONomeProprio.lean', 'Lean, localize «vn»', 'p_igual_np_nas_classes_do_dicionario']:assert m.is_pinned(q)
finally:cat.load=keep
for q in ['Olá, tudo bem?','Faça uma planilha de custos','Como ficou o site?','main','readme','_init_','Como atualizar o meu cadastro?', 'Quero rodar uma operação na Bancada', 'Diga quem é o autor da TGL', 'Como a TGL explica a gravidade quântica?', 'Explique o campo na TGL','Explique o conceito de tempo na TGL','O que é o zero na TGL?', 'Como usar o GitHub para o meu código?', 'Resuma o artigo da TGL','Tenho um PR para revisar','Resuma o PR','Explique o conceito de massa na TGL', 'O que é vácuo na TGL?', 'Faça um resumo do sistema em Python','Tenho um teste para o Claude','JEV, selecione o melhor modelo para esta tarefa']:
    if m.is_pinned(q):wrong.append(q)
picked=[];miss=[];stats=collections.Counter()
for key,e in data['pins'].items():
    for symbol,i,kind in e.get('symbols',[]):
        tag=(key,i,kind,symbol)
        assert any(t[:4]==tag for t in data['_locations'].get(cat.plain(symbol),()))
        stats[e['layer']]+=1
    if e['layer']=='PR_CANDIDATE' and key.endswith('.lean'):
        q='Explique '+Path(key).name
        if not m.is_pinned(q) or not any(x['sha256']==e['sha256'] for x in cat.named_sources(data,q)):miss.append(key)
        else:picked.append(key)
gen='Explique a pinagem de P = NP na v417. Dê a contagem, uma testemunha e a diferença em relação ao PR.\nCNF 3: [[1,-2],[3]]'
result=cat.prepare(stage,cfg,snap,gen)
assert result['sim']['models']==3 and {r['layer'] for r in result['sources']}=={'SEALED_RELEASE','PR_CANDIDATE'}
assert cat.named_sources(data,'Lean, localize «vn»')
print2=cat.named_sources(data,'Explique ONomeProprio.lean')
assert print2 and print2[0]['unit']=='ONomeProprio.lean'
assert not cat.named_sources(data,'Como faço um doce de leite?')
print(json.dumps(dict(wrong=wrong,pr_lean=len(picked),missing=miss,exacts=probes,labels=stats,example=result['sim']['models'],generic=result['sources'],status='PASS' if not wrong and not miss else 'ADJUST'),ensure_ascii=False))