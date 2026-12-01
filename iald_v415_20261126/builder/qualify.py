"""Bind the sealed status and exact H0DN conditions before measuring any requests."""
from build import WORK, custody, package, out, read, vault, immutable, evidence, digest, js, dump
import os
import re

def replace(path, raw):
    temp = path.with_suffix(path.suffix + '.building')
    immutable(temp, raw)
    os.replace(temp, path)

def main():
    assert not (package/'native').exists()
    release = read(package/'release.json')
    units = read(package/'units.json')
    docs = {row['id']:row for row in read(out/'source/source_manifest.json')['entries']}
    by_id = {u['id']:u for u in units}
    by_label = {u['label']:u for u in units if 'label' in u}
    core = read(vault/'um_absoluto.json')['core']
    seal = read(vault/'um_absoluto_selo.json')
    final = core['final_proof_v415']
    gate = seal['qg_closure_verdict']
    four = seal['qg_closure_verdict_four_degrees']
    assert (gate, four) == (final['gate_verdict'], final['verdict_four_degrees'])
    assert final['nature']['outcome'] == 'NOT_FALSIFIED' and final['computation']['bare_machine']['status'] == 'OPEN'
    state = 'estado_atual_publico_integral'
    sec, = [u for u in units if u['document_id']==state and 'ressalvas_secao8' in u['text'][:900] and u['text'].startswith('## ')]
    t = sec['text']
    conditions = core['h0dn_bg1_v411']
    assert re.findall(r'(?m)^[1-7]\. ([^\r\n]+)', t) == conditions['ressalvas_secao8']
    assert re.findall(r'(?m)^- ([^\r\n]+)', t.split('**O que o teste não decide')[1]) == conditions['o_que_o_teste_nao_decide']
    assert len(conditions['ressalvas_secao8']) == 7 and len(conditions['o_que_o_teste_nao_decide']) == 5
    ref = {'document_id':state,'unit_id':sec['id'],'url':docs[state]['url'],'sha256':sec['sha256'],'document_sha256':docs[state]['public_sha256'],'line_start':sec['line_start'],'line_end':sec['line_end'],'required_for':'ANY_H0DN_USE'}
    bound=[]
    for u in units:
        text=u['text']
        if re.search(r'(?<!\d)6[.,]11(?!\d)',text):
            assert re.search(r'(?<!\d)4[.,]38(?!\d)',text), u['id']
        if 'h0dn' in text.casefold() or re.search(r'(?<!\d)6[.,]11(?!\d)',text):
            u['related_sources'] = [ref.copy()]
            bound.append(u['id'])
    panel = by_id['readme_publico_integral_section_0']['text']
    assert all(v in panel for v in [gate, 'four degrees unchanged, beside (row 10)', '13/11/2026','descoberta autoevidente em dados públicos, carente de creditação acadêmica', 'a self-evident discovery in public data, lacking academic accreditation'])
    for doc_id in (state, 'readme_publico_integral','indice_publico_dos_conceitos_integral'):
        lines = open(docs[doc_id]['path'],encoding='utf8').read().splitlines()
        for line in lines:
            if re.search(r'(?<!\d)6[.,]11(?!\d)',line):
                assert re.search(r'(?<!\d)4[.,]38(?!\d)',line), (doc_id, line[:100])
    state_text = open(docs[state]['path'],encoding='utf8').read()
    assert 'Beside item 3 of the errata' in state_text and 'B22-v415-20261126-R1' in state_text
    pn, = [u for u in units if u['document_id']=='readme_publico_integral' and u['text'].startswith('## P = nP in the classes')]
    arc, = [line for line in pn['text'].splitlines() if 'O arco:**' in line]
    assert all(value in arc for value in ('AlvoDaMaquinaComLeitor','a_maquina_com_o_leitor_decide_SAT','AlvoFechamentoComputacional','[OPEN]'))
    entries=read(custody/'textos_blocos_novos.json')
    assert set(entries)==set(read(custody/'medicao_v415_contra_v413.json')['blocos_novos_desde_v413']['nomes']) and len(entries)==7
    paths='\n'.join(key+' → fetch_tgl '+by_label[key]['id'] for key in sorted(entries))
    appendix=('\nORIENTAÇÃO DO HOST — v415. O estatuto desta versão vem do selo e dos registros integrais abaixo. Para H0DN, ler as duas linhas no mesmo item e as sete ressalvas e cinco limites, em qualquer consulta ou síntese.\n'+docs[state]['url']+'\n'+sec['id']+'\n'+panel+'\n'+t+'\nqg_closure_verdict_four_degrees = '+four+'\n'+arc+'\nRegistros integrais da v414 e v415, acessíveis por unidade:\n'+paths+'\n').encode()
    alias='jev_control_v415.json'
    assert not (package/alias).exists()
    for name in ('prefix.md','native_prefix.md'):
        path=package/name
        raw=path.read_bytes()+appendix
        assert len(raw)<=release['limits']['fixed_prefix_bytes']
        replace(path,raw)
    replace(package/'units.json',js(units))
    immutable(package/alias,(package/'jev.json').read_bytes())
    release['jev_file']=alias
    release['artifacts'].append({'path':alias})
    for row in release['artifacts']:
        raw=(package/row['path']).read_bytes()
        if row['path'] not in ('prefix.md','native_prefix.md','units.json',alias):
            assert digest(raw)==row['sha256'] and len(raw)==row['bytes']
        row.update(sha256=digest(raw),bytes=len(raw))
    replace(package/'release.json', js(release))
    immutable(WORK/'QUALIFIERS.json',dump({'gate':gate,'four_degrees':four,'source':evidence(vault/'um_absoluto_selo.json'),'section':ref,'reservations':7,'limits':5,'bound_units':bound,'current_panel':'readme_publico_integral_section_0','computation':arc,'new_unit_addresses':paths.splitlines(),'erratum_and_B22_in_document':evidence(docs[state]['path']),'prefixes':[evidence(package/n) for n in ('prefix.md','native_prefix.md')]}))
    print('QUALIFIED',len(bound), flush=True)

if __name__=='__main__':
    main()
