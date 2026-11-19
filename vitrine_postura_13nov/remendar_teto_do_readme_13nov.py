# -*- coding: utf-8 -*-
"""O README de ensaio passou do teto (41.420 > 40.960 B). Quatro cortes mecânicos, nenhum de substância (13/11/2026, claude-site-custodia):
  1. a tabela dos ritos fica só com a linha nova do H0DN: a linha da Fase 9 V2 repetia o registro que, pela decisão 5, vem logo abaixo da tabela;
  2. no parágrafo do núcleo, o nome `TheReservedConfirmation.lean` fica sem o link (o mesmo link está no bloco dos três apoios, acima);
  3. a linha «Revised on 13/11/2026…» do núcleo sai (a seção seguinte do README, «The ledger», já diz onde o texto anterior mora, e a
     entrada do LEDGER de 13/11 guarda o bloco inteiro);
  4. com o H0DN aberto, sai do bloco «What changed» a frase «Latest published custody commit…», que nasce velha por construção (o commit da
     custódia ainda não existe quando o README é gerado).
Remenda o montador, o script do núcleo e o readme_pinado.py. Backup de bytes; trocas contadas. Uso: python -X utf8 <este>"""
import hashlib, sys, time
from pathlib import Path

W = Path(__file__).resolve().parent
G = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1")
TS = time.strftime("%Y%m%d_%H%M%S")
MARCA = "(13/11/2026, o teto do README)"


def aplicar(p, pares, cresce=None):
    b = p.read_bytes()
    s = b.decode("utf-8")
    if MARCA in s:
        print("%-44s já aplicado" % p.name)
        return
    for velho, novo in pares:
        assert s.count(velho) == 1, "%s: âncora %d vez(es): %r" % (p.name, s.count(velho), velho[:100])
        s = s.replace(velho, novo)
    assert MARCA in s
    n = s.encode("utf-8")
    compile(s, str(p), "exec")
    bak = p.with_name(p.name + ".bak_%s_teto" % TS)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = p.with_name(p.name + ".tmp_teto")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n
    tmp.replace(p)
    print("%-44s %d -> %d B | novo sha16 %s" % (p.name, len(b), len(n), hashlib.sha256(n).hexdigest()[:16]))


# 1 e 2: o montador
M1a = ('    "README_RITOS": ([c(B["README_RITOS_LINHA_H0DN"]), c("\\n"), o("L2")], "multilinha", "a tabela dos ritos do README: a linha nova do H0DN (v3, inteira) e a linha da Fase 9 V2 de 12/11"),\n')
M1n = ('    # ' + MARCA + ': a tabela dos ritos fica só com a linha nova (README_RITOS entra VERBATIM, abaixo); a linha da Fase 9 V2 repetia o registro\n'
       '    # que a decisão 5 põe logo abaixo da tabela\n')
M2a = ('    "N3": ("publicado:nucleo.md", "It does **not** mean `CONFIRMED` — that verdict is **forbidden to the machine by kernel theorem** ([`TheReservedConfirmation.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/TheReservedConfirmation.lean)), because confirmation belongs to the human observer. The kernel checks the **internal architecture**; external published theorems it composes are **[KNOWN]** and named."),\n')
M2n = ('    "N3a": ("publicado:nucleo.md", "It does **not** mean `CONFIRMED` — that verdict is **forbidden to the machine by kernel theorem** ("),\n'
       '    "N3b": ("publicado:nucleo.md", "`TheReservedConfirmation.lean`"),\n'
       '    "N3c": ("publicado:nucleo.md", "), because confirmation belongs to the human observer. The kernel checks the **internal architecture**; external published theorems it composes are **[KNOWN]** and named."),\n')
M3a = 'c(". "), o("N3"), c(" The global lift (Lemma 3): "), o("N4", "baixa")],'
M3n = 'c(". "), o("N3a"), o("N3b"), o("N3c"), c(" The global lift (Lemma 3): "), o("N4", "baixa")],'
M4a = '    "L2": ("12nov:README_RITOS", "| Hubble ratio, Phase 9 V2 | `NOT_FALSIFIED_POWERED` (`REGISTRO_FASE9_V2.md`) | β in nature at 5σ: not reached by that test |"),\n'
M4n = ''
M5a = '        "README_APOIOS_FECHO": B["README_APOIOS_FECHO"], "README_RITOS_LINHA_H0DN": B["README_RITOS_LINHA_H0DN"],\n'
M5n = '        "README_APOIOS_FECHO": B["README_APOIOS_FECHO"], "README_RITOS_LINHA_H0DN": B["README_RITOS_LINHA_H0DN"], "README_RITOS": B["README_RITOS_LINHA_H0DN"],\n'
M6a = '               "README_RITOS_LINHA_H0DN": "v3: README_RITOS_LINHA_H0DN, inteiro",\n'
M6n = ('               "README_RITOS_LINHA_H0DN": "v3: README_RITOS_LINHA_H0DN, inteiro",\n'
       '               "README_RITOS": "v3: README_RITOS_LINHA_H0DN, inteiro (a tabela dos ritos do README fica só com esta linha; o registro da Fase 9 V2 vem logo abaixo da tabela)",\n')
M7a = '"mas no parêntese do comando, que tem a barra vertical)"),\n'
aplicar(W / "montar_vitrine_ratificada_v411.py", [(M1a, M1n), (M2a, M2n), (M3a, M3n), (M4a, M4n), (M5a, M5n), (M6a, M6n)])
# 3: o script do núcleo
N1a = '    s2 = s2[:i] + GATE + "\\n\\n" + NOTA + "\\n\\n"\n'
N1n = '    s2 = s2[:i] + GATE + "\\n\\n"   # ' + MARCA + ': a linha «Revised on…» sai (a seção «The ledger», logo abaixo, e a entrada do LEDGER dizem onde o texto anterior mora)\n'
aplicar(W / "errata_nucleo_e_ledger_13nov.py", [(N1a, N1n)])
# 4: o readme_pinado.py
R1a = '    cm = v("custodia.commit_espelho")\n    if cm:\n'
R1n = ('    cm = v("custodia.commit_espelho")\n'
       '    # ' + MARCA + ': com o H0DN aberto a frase sai; ela nasce velha por construção (o commit da custódia ainda não existe quando o README é gerado)\n'
       '    if cm and not h0dn_aberto(C):\n')
aplicar(G / "readme_pinado.py", [(R1a, R1n)])
