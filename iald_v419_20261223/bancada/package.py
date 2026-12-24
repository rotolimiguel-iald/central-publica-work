from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from benchlib import *

from verify_handoff import inventory
import copy
mission=project()
live=context()
current=board()
ev,=[e for line in Path('C:/IALD/PROGRAMA_IALD/eventos.jsonl').read_text(encoding='utf8').splitlines() if (e:=json.loads(line))['seq']==1973]
check(ev['tipo']=='PEDIDO_RECUPERACAO_BANCADA_V419' and ev['dados']['versao']=='v419' and ev['dados']['para']=='claude-c1','request')
check(not current['sync'] and not any(x['found'] for x in bn().values()),'reconcile')
rr=module('r37_doc',Path(tools()['esboco_R3_7']['path']))
old=F/'CADEIA_V415_V418.json'
series=read(F/'CADEIA_V415_V419.json')
series['elos'].pop()
series['elos'][-1].pop('substituido_na_instalacao_por')
if not old.exists():write(old,series)
check(read(old)==series,'old chain')
chain=rr.carregar_cadeia_de_selos(old,sha(old))
rr.conferir_cadeia_com_a_bancada(chain,dict(version=live['canonical']['version'],um_py_pinado=live['canonical']['script']['sha256'],seal_sha_pinado=live['canonical']['seal']['sha256'],_man=live))
rr.conferir_cadeia_com_o_fim(chain,'v418',sha(base/'um.py'),sha(base/'um_absoluto_selo.json'),sha(base/'tgl_kernel_proof_manifest.json'),'v418')
R=F/'retrospectiva_v418'
retro=read(R/'EVIDENCIA.json')
data=read(R/'comparacao.json')
verify(retro['resultado_driver'])
verify(data['um_py_medido'])
check(data['veredito']=='PASSA' and retro['registro_pos_selo']=='NAO_EXECUTADO' and retro['recibo_historico_pre_selo'] is False,'retrospective scope')
sources=read(R/'START.json')['files']
for pp in sources:verify(pp)
matches=[]
for key,index,file in [('T12_optical_r3',4,'numerical/RESULTADOS_NUMERICOS_R3.json'),('T13_adendo1_r1',8,'ADENDO1/numerical/RESULTADOS_ADENDO1_R1.json'),('T14_controle_afim',10,'review/ADENDO_CONTROLE_AFIM_R1.json')]:
    row=data['runs'][key]
    arch=Path(sources[index]['path'])
    rep=R/'copias'/file
    check(row['passa'] and row['exit']==row['max_abs_diff']==row['n_mismatch']==0,key)
    check(row['result_new_sha256']==sha(rep) and row['result_archived_sha256']==sha(arch) and row['log_sha256']==sha(row['log']),key)
    if index==8:
        a6=dict(driver_summary=row['A6'],archive=read(arch)['A6']['verdict'],copy=read(rep)['A6']['verdict'])
        check(a6['archive']==a6['copy']=='FALHA' and a6['driver_summary'] is None,'A6')
    matches.append(dict(id=key,archive=pin(arch),copy=pin(rep),log=pin(row['log']),mismatches=row['n_mismatch'],max_abs_diff=row['max_abs_diff']))
snap=Y.parent/'snap_producao_v415.py'
verify(read(P/'PINOS_BN_v418.json')['inventario'])
if not (F/'chaves_depois.json').exists(): run('depois',PY+[snap,'depois',F])
post=inventory('depois')
check(post==inventory('antes')==inventory('final'),'inventory mismatch')
handoff=read(V/'RECIBO_HANDOFF_v419.json')
dec=work/'custodia_G1/decisoes/BN_DISPENSADO_v419.json'
order=C/read(dec)['ordem']
check(sha(order)==read(dec)['ordem_sha256'],'publication order')
request=work/'custodia_v419_23dez/app/PEDIDO_APP_v419.json'
pub=read(W/'PUBLICACAO_CONFERIDA.json')
check(pub['remote_main']==read(request)['commit_espelho'] and pub['release']=='v419','publication')
names=dict(program='um.py',seal='um_absoluto_selo.json',result='um_absoluto.json',proof_manifest='tgl_kernel_proof_manifest.json')
check({s['role'] for s in pub['sources']}==set(names),'public inputs')
for row in pub['sources']:verify(dict(row,path=str(N/names[row['role']])))
check(sha(N/'um.py')==read(request)['pin']==read(W/'CUSTODIA_CONFERIDA.json')['pin'],'published pin')
check(sha(read(request)['texto'])==read(request)['texto_sha256'],'app request')
policy=V.parent/'v417/bancada/DELIBERACAO_DA_GERENCIA_BANCADA_v417.md'
mp=read(Path('C:/IALD/MAPA_DE_ROTAS/MAPA_DE_ROTAS.json'))['rotas']
lookup=['bancada.b23_v417.deliberacao_da_gerencia_14dez','app.release.v418','custodia.v419']
check(any(e['sha256']==sha(policy) for e in mp[lookup[0]]['artefatos']),'policy pin')
g=read(F/'GET_CONTRATOS.json')
past=read(P.parent/'CICLO_C1/ADENDO_CICLO.json')
current_check=read(F/'CONFERENCIA.json')
decision=read(D/'PRE418/ACEITE.json')['dados']
cm=Path('C:/Users/rotol/.claude/projects/c--IALD-Central-de-Patentes/memory')
sources=[W/'ORIGINAL.txt',W/'UNIT.json',W/'CLAIM_update.json',W/'SESSION_REFERENCE.json',W/'PUBLICACAO_CONFERIDA.json',W/'CUSTODIA_CONFERIDA.json',request,Path(read(request)['texto']),V/'RECIBO_HANDOFF_v419.json',N/'HANDOFF_v419_CUSTODIA.md',V/'RELATO_DA_GERENCIA_AO_OPERADOR_SOBRE_O_BN_23dez.txt',dec,order,M,policy,work/'bancada_custodia_14dez/006_CUSTODIA.md',P/'PARA_C1.md',P/'PLANO_C1.json',P/'ENTREGA.json',P/'review/CONDICOES.md',P/'review/ADENDO_PLANO_C1.md',P/'review/REVISAO.json',P.parent/'CICLO_C1/ADENDO_CICLO.json',P/'verify_delta.py',P/'PINO_UM_PY_v418.json',P/'PINOS_BN_v418.json',P/'BATERIA_VINCULO_v418.json',V.parent/'v418/PINO_RECIBO_PRE_SELO_v418.json',D/'rehearse.py',D/'build_late.py',D/'sincronizar_bancada.py',D.parent/'ensaio_v417.py',D/'PRE418/ACEITE.json',Path(decision['fala']),C/'tools/custodia_g1/fatos.py',C/'tools/custodia_g1/caminhos.py',snap,work/'iald_v416_20261201/bancada/DIAGNOSTICO_TARDIO_T12_T14_BASE_V415/EVIDENCIA.json']
history=[pin(cm/name) for name in ['bancada-v417-recuperacao.md','licoes-custodia-v418-17dez.md','licoes-custodia-v419-23dez.md','handoff-v419-custodia.md']]
check(read(F/'END.json')['verdict']=='BATERIA_PASSA' and current_check['test_counts']=={'PASSA':13,'NAO_EXECUTADO':1},'component result')
plan=dict(scope='REVIEW_ONLY',unit=read(W/'UNIT.json')[0]['id'],target='v419',release_authorized=False,mode='OFFLINE_COMPONENTS_ONLY',request=dict(seq=ev['seq'],kind=ev['tipo'],sha256=ev['hash'],is_portaria=False),
    reader=tools()['esboco_R3_7'],reader_candidate=pin(D/'sincronizar_bancada.py'),management_rule=pin(policy),governance={'policy_section':3,'reader_lines':[[247,248],[262,263],[690,770],[2191,2193],[2911,2912],[3017,3027]],'candidate_lines':[[3124,3136],[3220,3226]]},
    base=pin(L/'canonical_contracts.json'),physical_copy=pin(F/'BASE_B22_BYTES.json'),base_deployment=live['deployment_id'],fields=sorted(live),extensions_present='extensions' in live,
    candidate_offline_only=read(F/'START.json')['candidate'],requires_official_qualified_rehearsal=True,official_rehearsal=None,prior_chain=pin(old),through_target=pin(F/'CADEIA_V415_V419.json'),history=pin(F/'HISTORICO.json'),prior_preseal_for_v418_only=read(F/'HISTORICO.json')['regular_pre_v418'],preseal_for_v419=None,
    regular_path=dict(status='BLOCKED_BY_READER_CONTRACT',derived_reason='RECIBO_PRE_SELO_AUSENTE',observed_apply_attempt=False,prior_eligible_for='v418',old_pin_cannot_be_reused=True),late_path=dict(status='UNSUPPORTED_FOR_V419',implemented_candidate_target='v417',production_allowed=False,needs_reviewed_contract=True),
    inputs=pin(F/'PINOS_BN_v419.json'),T17_input=pin(F/'T17_INPUT.json'),T17_scope='OFFLINE_ONLY',prepared_suite=pin(F/'BATERIA_VINCULO_v419.json'),executed_suite=pin(F/'sandbox/BATERIA_VINCULO_v419.json'),postseal_components=pin(F/'ensaio/RESULTADO.json'),
    retrospective=dict(evidence=pin(R/'EVIDENCIA.json'),basis='v418',historical_preseal=False,comparisons=matches,A6=a6),
    portaria_issued=False,event_requirements=dict(type=rr.EVENTO_TIPO,who=rr.EVENTO_AUTOR,allowed_keys=sorted(rr.CHAVES_EVENTO),version='v419',action='sincronizacao',bench=str(L),program_sha256=sha(N/'um.py'),seal_sha256=sha(N/'um_absoluto_selo.json'),strictly_after='official rehearsal end in UTC',identity_check_required=True),
    ram_check=dict(method='GET',path='/api/contratos',http=200,ok=True,science_ready=True,canonical_version='v419',new_pid_required=True,match_applied_manifest_and_receipts=past['ram_check']['match_applied_manifest_and_receipts']),
    required_receipts=['parada','aplicacao','religamento'],service_changed=False,gate_effect='NONE')
write('PLANO_C1.json',plan)
files=[f for f in F.iterdir() if f.is_file() and f.name not in ('ENTREGA.json','PREPARACAO.json')]
files += [R/'EVIDENCIA.json',R/'comparacao.json',R/'START.json',R/'END.json',R/'execucao.log',F/'ensaio/RESULTADO.json',F/'sandbox/B22/canonical_contracts.json',F/'sandbox/BATERIA_VINCULO_v419.json',F/'sandbox/PINO_UM_PY_v419.json',F/'kernel/KERNEL_RECIBO_v419.json',F/'vinculo/CRITERIOS_v419.json']
for row in matches:files.extend(Path(row[k]['path']) for k in ('archive','copy','log'))
write('PREPARACAO.json',dict(project=mission,mode='delegated preparation',registry=current,map_routes=[dict(id=k,status=mp[k]['status'],verdict=mp[k]['veredito']) for k in lookup],memory_observations=history,source_pins=[pin(p) for p in sources],scope='no transition, dispatch, publication, live change or review',post_inventory=post))
write('ENTREGA.json',dict(status='OFFLINE_COMPONENTS_AND_RETROSPECTIVE_PASS__OFFICIAL_PATH_BLOCKED',created=now(),version='v419',unit=plan['unit'],program=pin(N/'um.py'),seal=pin(N/'um_absoluto_selo.json'),published_commit_from_receipt=pub['remote_main'],bn_complete=False,official_rehearsal=False,production_authorized=False,activated=False,gate_effect='NONE',production_action_attempted=False,official_preseal=None,verification=current_check,board_at_packaging=current,isolated_replay=plan['retrospective'],live_observation=g,plan=pin(F/'PLANO_C1.json'),evidence=[pin(p) for p in [*files,*sources,F/'PREPARACAO.json']]))
print(pin(F/'ENTREGA.json'), current['through'])

