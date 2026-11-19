# -*- coding: utf-8 -*-
"""Rodada A das respostas do operador de 13/11/2026 (verbatim sha16 2772005945b946c1, em
OPERADOR_13nov_concordo_com_o_meio_o_campo_e_dual_sim_a_nota_a_calculadora_e_o_zenodo_verbatim.txt): as duas que não dependem de assinatura.

  item 2 («sim»)  a nota ao lado no bloco da custódia da v411 do ESTADO_ATUAL: a linha da tabela e a nota de estatuto de 12/11 ficam como
                  estão, e uma nota datada diz que o estatuto de hoje está no topo da página (gerar_estado_atual.py do espelho, CRLF);
  item 3 («concordo com sua recomendação»)  na seção do teste, «a pocket calculator gives 5.76σ from ratio 1 and −0.90σ from the law» passa a
                  «5.8σ … −0.9σ»: com os números como impressos na página a conta dá 5,75 e −0,89, e com os valores sem arredondar, 5,76 e
                  −0,90; a uma casa as duas dão o mesmo. O montador ganha a emenda (com a fonte pinada) e a lista dita da G1, os dois números.
O ½ do box do site (item 1) é a rodada B: depende da errata ao lado do Artigo A, que o autor assina.
Backup de bytes; trocas contadas; idempotente pelas marcas. Uso: python -X utf8 <este>"""
import hashlib, json, sys, time
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
W = CEN / "work" / "vitrine_postura_13nov"
TB = Path(r"C:\IALD\Artigo\the_boundary")
TS = time.strftime("%Y%m%d_%H%M%S")
RESP = W / "OPERADOR_13nov_concordo_com_o_meio_o_campo_e_dual_sim_a_nota_a_calculadora_e_o_zenodo_verbatim.txt"
assert hashlib.sha256(RESP.read_bytes()).hexdigest().startswith("2772005945b946c1")
NOTA = "> \u26a0 **Beside (13/11/2026):** the row and the status note above keep the wording of 12/11/2026; the status now is at the top of this page."


def gravar(p, b, n):
    bak = p.with_name(p.name + ".bak_%s_rodada_a" % TS)
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = p.with_name(p.name + ".tmp_ra")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n
    tmp.replace(p)
    print("%-36s %d -> %d B | depois sha16 %s" % (p.name, len(b), len(n), hashlib.sha256(n).hexdigest()[:16]))


# ---------------------------------------------------------------- 1. o montador: a emenda da frase da calculadora, a fonte e o registro
p = W / "montar_vitrine_ratificada_v411.py"
b = p.read_bytes()
s = b.decode("utf-8")
MARCA = "(13/11/2026, rodada A"
if MARCA in s:
    print("%-36s já aplicado" % p.name)
else:
    pares = [
        ('    "handoff_v411": (NOS / "HANDOFF_v411_CUSTODIA.md", None),\n',
         '    "handoff_v411": (NOS / "HANDOFF_v411_CUSTODIA.md", None),\n'
         '    "as_respostas_de_13nov": (W / "OPERADOR_13nov_concordo_com_o_meio_o_campo_e_dual_sim_a_nota_a_calculadora_e_o_zenodo_verbatim.txt", "2772005945b946c1"),\n'),
        ('        "README_FASE9_V2": M["README_FASE9_V2"], "ESTADO_SECAO_DO_TESTE_EN": B["ESTADO_SECAO_DO_TESTE_EN"], "X_TEXTO_EN": B["X_TEXTO_EN"], "X_TEXTO_PT": B["X_TEXTO_PT"]}\n',
         '        "README_FASE9_V2": M["README_FASE9_V2"], "ESTADO_SECAO_DO_TESTE_EN": SECAO_EMENDADA, "X_TEXTO_EN": B["X_TEXTO_EN"], "X_TEXTO_PT": B["X_TEXTO_PT"]}\n'),
        ('VERB = {"README_PAINEL_H0DN": B["README_PAINEL_EN"] + "\\n" + B["README_PAINEL_PT"],',
         '# ' + MARCA + '; resposta do operador, item 3): a frase da calculadora a UMA casa. Com os números como impressos na página\n'
         '# (73.50 ± 0.81; 68.53 ± 0.30; 74.27) a conta dá 5,75 e −0,89; com os valores sem arredondar, 5,76 e −0,90; a uma casa as duas dão 5,8 e −0,9.\n'
         '_CALC_V3 = "With them a pocket calculator gives 5.76σ from ratio 1 and −0.90σ from the law"\n'
         '_CALC_EMENDA = "With them a pocket calculator gives 5.8σ from ratio 1 and −0.9σ from the law"\n'
         'assert B["ESTADO_SECAO_DO_TESTE_EN"].count(_CALC_V3) == 1\n'
         'SECAO_EMENDADA = B["ESTADO_SECAO_DO_TESTE_EN"].replace(_CALC_V3, _CALC_EMENDA)\n'
         'VERB = {"README_PAINEL_H0DN": B["README_PAINEL_EN"] + "\\n" + B["README_PAINEL_PT"],'),
        ('               "ESTADO_SECAO_DO_TESTE_EN": "v3: ESTADO_SECAO_DO_TESTE_EN, inteiro (entra no ESTADO_ATUAL, antes da seção das ressalvas)",\n',
         '               "ESTADO_SECAO_DO_TESTE_EN": "v3: ESTADO_SECAO_DO_TESTE_EN, inteiro (entra no ESTADO_ATUAL, antes da seção das ressalvas), com UMA emenda ratificada pelo operador em 13/11 (fonte as_respostas_de_13nov, item 3): «5.76σ … −0.90σ» da frase da calculadora passa a «5.8σ … −0.9σ»",\n'),
        ('    {"onde": "README.md, a linha «Where each number comes from»",',
         '    {"onde": "ESTADO_ATUAL.md, bloco da custódia da v411, nota ao lado depois da nota de estatuto de 12/11 (o operador disse sim em 13/11; fonte as_respostas_de_13nov, item 2)", "frases": [\n'
         '        "> ⚠ **Beside (13/11/2026):** the row and the status note above keep the wording of 12/11/2026; the status now is at the top of this page."]},\n'
         '    {"onde": "README.md, a linha «Where each number comes from»",'),
    ]
    for velho, novo in pares:
        assert s.count(velho) == 1, (s.count(velho), velho[:80])
        s = s.replace(velho, novo)
    compile(s, str(p), "exec")
    gravar(p, b, s.encode("utf-8"))

# ---------------------------------------------------------------- 2. a lista dita dos números (G1)
p = CEN / "tools" / "custodia_g1" / "h0dn_trechos_estatuto.json"
b = p.read_bytes()
d = json.loads(b.decode("utf-8"))
if "5.8" in d["numeros_ditos"]:
    print("%-36s já com 5.8 e 0.9" % p.name)
else:
    d["numeros_ditos"]["5.8"] = "a soma com os números de capa, contra a razão 1, a uma casa (5,76 no pré-registro, linha 85; 5,75 com os números como impressos); emenda ratificada pelo operador em 13/11/2026"
    d["numeros_ditos"]["0.9"] = "a mesma soma, contra a lei, a uma casa (0,90 no pré-registro; 0,89 com os números como impressos); idem"
    gravar(p, b, (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))

# ---------------------------------------------------------------- 3. o gerar_estado_atual.py do espelho (CRLF): a nota ao lado no bloco da v411
p = TB / "tools" / "gerar_estado_atual.py"
b = p.read_bytes()
assert b.count(b"\r\n") == b.count(b"\n"), "o gerar_estado_atual.py deixou de ser CRLF - PARAR"
s = b.decode("utf-8")
if "keep the wording of 12/11/2026" in s:
    print("%-36s já com a nota" % p.name)
else:
    anc = "    L.append('> **Errata beside (13/11/2026, the custody of v411;"
    assert s.count(anc) == 1, s.count(anc)
    i = s.index(anc)
    antes = s[:i]
    assert antes.endswith("    L.append(\"\")\r\n") and "*Status that goes with v411 (not to be cut):" in antes[-6000:], "o que vem antes da errata da v411 não é a nota de estatuto - PARAR"
    novo = ("    # AO LADO (13/11/2026, claude-site-custodia; o operador disse sim em 13/11): a linha da tabela e a nota de estatuto da v411 ficam como\r\n"
            "    # foram escritas em 12/11; a nota datada diz onde esta o estatuto de hoje\r\n"
            "    L.append(%r)\r\n"
            "    L.append(\"\")\r\n" % NOTA)
    s2 = antes + novo + s[i:]
    compile(s2, str(p), "exec")
    gravar(p, b, s2.encode("utf-8"))
