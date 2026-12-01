# -*- coding: utf-8 -*-
"""c1, 26/11/2026: the house generator of the proof tree (..\\arvore_da_prova.py) wrote, for v415, three things that the sealed gate makes
false or incomplete: the state table showed the gate without the four-degrees verdict beside it; the section of the gate described only
the four degrees; and the line of the stones of v415 ended with the mold sentence that the gate does not move. Now:
  (1) the state table has a row for the four-degrees verdict, read from the seal;
  (2) the section of the gate gains a paragraph for the degree of the final proof, read from the core (final_proof_v415), when it exists;
  (3) the line of v415 says what the core says about the final proof instead of a fixed sentence.
Anchored replacements (each old string occurs exactly once); byte backup beside; compile check before replacing.
usage: corrigir_arvore_da_prova_gate_26nov.py"""
import datetime
import hashlib
import os
import py_compile

TOOL = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\arvore_da_prova.py"
STAMP = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
b0 = open(TOOL, "rb").read()
nl = "\r\n" if b0.count(b"\r\n") > b0.count(b"\n") // 2 else "\n"
t = b0.decode("utf-8")
A_OLD = "L.append('| gate (`qg_closure_verdict`) | `%s` |' % gate_verdict)"
A_NEW = (A_OLD + nl +
         "L.append('| ao lado do gate: o veredito dos quatro degraus (`qg_closure_verdict_four_degrees`) | `%s` |' % (selo.get('qg_closure_verdict_four_degrees') or 'este selo não traz o campo'))   # 26/11/2026")
B_OLD = ("    L.append('Gate lido do resultado: `mathematical_model_constructed = %s`, `physical_quantum_gravity_constructed = %s`, `empirical_test_completed = %s`, `full_static_witness_exists = %s`.' % "
         "(gate.get('mathematical_model_constructed'), gate.get('physical_quantum_gravity_constructed'), gate.get('empirical_test_completed'), gate.get('full_static_witness_exists')))")
B_NEW = (B_OLD + nl +
         "    _fpA = ((res.get('core') or {}).get('final_proof_v415') or {}); _evA = _fpA.get('evaluation') or {}; _natA = _fpA.get('nature') or {}; _cmpA = _fpA.get('computation') or {}   # 26/11/2026: o degrau da prova final, lido do core" + nl +
         "    _zfA = (((res.get('core') or {}).get('h0dn_bg1_v411') or {}).get('linha_ao_lado_cefeidas_livres') or {}).get('z_null')" + nl +
         "    if _evA:" + nl +
         "        L.append('')" + nl +
         "        L.append('**Acima dos quatro degraus, o degrau da prova final** (registro `final_proof_v415`, lido do core): alcança-se só a partir do quarto degrau e por um de dois caminhos, cada um com a sua bandeira. "
         "Pela natureza: bandeira `%s` (lê o registro H0DN × BG1: o primário, sob o modelo de erros publicado, com n = %s e mínimo %s; ao lado, no mesmo item, as Cefeidas livres leem Z = %s; retrodição sem ajuste, teste não cego). "
         "Pela computação com o leitor: bandeira `%s` (alvo `%s`; a máquina sem o leitor: `%s`). Veredito do gate: `%s`; ao lado, sem mudança, o veredito dos quatro degraus: `%s`. Prova final é validade, não creditação.' "
         "% (_evA.get('by_nature'), _natA.get('n_sigma'), _natA.get('min_sigma'), (('%.2f' % _zfA).replace('.', ',') if isinstance(_zfA, (int, float)) else 'AUSENTE'), _evA.get('by_computation'), "
         "str(_cmpA.get('target') or 'AUSENTE').split('.')[-1], (_cmpA.get('bare_machine') or {}).get('status'), _evA.get('verdict'), _evA.get('verdict_four_degrees')))")
C_OLD = "lidos do core: %s. Validade no kernel não é creditação; o gate não se move.' % (str(_c415.get('sha256') or 'AUSENTE')[:16]"
C_NEW = "lidos do core: %s. %s' % (str(_c415.get('sha256') or 'AUSENTE')[:16]"
D_OLD = "_b415, _s415, _r415))   # v415"
D_NEW = "_b415, _s415, _r415, _g415))   # v415"
E_OLD = "L.append('- **AS PEDRAS DA v415** `%s`: a v414 inteira, com %s módulos novos no kernel (%s), e %s módulos novos da v415 (%s):"
E_NEW = ("_fp415 = ((_o415.get('final_proof_v415') or {}).get('evaluation') or {}); _cam415 = [n for n, f in (('o da natureza', _fp415.get('by_nature')), ('o da computação com o leitor', _fp415.get('by_computation'))) if f]   # 26/11/2026: o gate da v415, lido do core" + nl +
         "_g415 = ('Validade no kernel não é creditação. Nesta versão o gate alcançou o degrau da prova final %s: `%s`; ao lado, sem mudança, o veredito dos quatro degraus: `%s`.' % "
         "((('pelos dois caminhos que o programa calcula, ' if len(_cam415) == 2 else 'por um dos dois caminhos, ') + ' e '.join(_cam415)), _fp415.get('verdict'), _fp415.get('verdict_four_degrees'))) "
         "if (_fp415.get('final_proof') is True and _cam415) else 'Validade no kernel não é creditação; no core lido, o degrau da prova final não consta como alcançado, e vale o veredito dos quatro degraus.'" + nl +
         E_OLD)
for old, new in ((A_OLD, A_NEW), (B_OLD, B_NEW), (C_OLD, C_NEW), (D_OLD, D_NEW), (E_OLD, E_NEW)):
    assert t.count(old) == 1, "ancora: %r aparece %d vez(es)" % (old[:70], t.count(old))
    t = t.replace(old, new, 1)
b1 = t.encode("utf-8")
bak = TOOL + ".bak_" + STAMP
assert not os.path.exists(bak)
with open(bak, "wb") as fh:
    fh.write(b0)
with open(TOOL + ".tmp", "wb") as fh:
    fh.write(b1)
py_compile.compile(TOOL + ".tmp", doraise=True)
os.replace(TOOL + ".tmp", TOOL)
print("arvore_da_prova.py: 5 trocas ancoradas; %d -> %d B; compila; sha16 %s -> %s; backup %s" % (len(b0), len(b1), hashlib.sha256(b0).hexdigest()[:16], hashlib.sha256(b1).hexdigest()[:16], os.path.basename(bak)))
