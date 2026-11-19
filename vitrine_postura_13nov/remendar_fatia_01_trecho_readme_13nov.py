# -*- coding: utf-8 -*-
"""secoes_fatias.json, parte 01, trecho 3 (13/11/2026, claude-site-custodia). O trecho era cortado do resumo em PORTUGUÊS do núcleo do README
(«O axioma único é `ω(I) = 1` **[POSTULATE]** … VERDADEIRO = HAJA_LUZ`.»), que saiu do README pela decisão 4 do operador (o texto antigo
está inteiro no LEDGER.md, entrada de 13/11). O trecho passa a ser cortado da TABELA do núcleo do README (linhas 1 a 4: o axioma, lido como
[POSTO]; a Meia-Nat derivada; β nunca literal; a identidade de Lagrange e o veredito binário). Os marcadores são conferidos no README
regenerado (uma vez; fim depois do início; até 4000 B). O «por quê» diz a mudança. A reaprovação por verificador distinto fica pedida.
Sem --gravar só confere. Backup de bytes; trocas contadas."""
import hashlib, json, sys, time
from pathlib import Path

P = Path(r"C:\IALD\Site\tgl\v3.0_bancada\tools\secoes_fatias.json")
README = Path(r"C:\IALD\Artigo\the_boundary\README.md")
INI_N = "| 1 | **The single axiom — the One:**"
FIM_N = "| **[REAL]** (measured, residual 0.0) |"
rb = README.read_bytes()
ini, fim = INI_N.encode("utf-8"), FIM_N.encode("utf-8")
assert rb.count(ini) == 1, "o marcador de início novo não está uma vez no README regenerado (%d)" % rb.count(ini)
s0 = rb.find(ini)
e0 = rb.find(fim, s0 + len(ini))
assert e0 > 0, "marcador de fim ausente depois do início"
tre = rb[s0:e0 + len(fim)]
assert len(tre) <= 4000, len(tre)
txt = tre.decode("utf-8")
assert "[POSTO]" in txt and "HAJA_LUZ" in txt and txt.count("\n") == 3, "o trecho novo não é as quatro primeiras linhas da tabela"
b = P.read_bytes()
s = b.decode("utf-8")
MARCA = "13/11/2026: o resumo em português saiu do README"
if MARCA in s:
    print("já aplicado")
    sys.exit(0)
pares = [
    ('"inicio": "O axioma único é `ω(I) = 1` **[POSTULATE]**",', '"inicio": %s,' % json.dumps(INI_N, ensure_ascii=False)),
    ('"fim": "`1 = q^2 + alpha^2 = VERDADEIRO = HAJA_LUZ`.",', '"fim": %s,' % json.dumps(FIM_N, ensure_ascii=False)),
    ('"motivo": "Resumo vigente do núcleo em PT: o axioma único, a Meia-Nat derivada, β nunca literal, a identidade de Lagrange e o veredito binário.",',
     '"motivo": "Resumo vigente do núcleo, nas quatro primeiras linhas da tabela do README: o axioma único (lido como [POSTO]), a Meia-Nat derivada, β nunca literal, '
     'a identidade de Lagrange e o veredito binário. (' + MARCA + ' por decisão do autor e está inteiro no LEDGER.md; o trecho passou a ser o da tabela.)",'),
    ('"estatuto": "[POSTULATE] axioma; [REAL/DERIVED] Meia-Nat; [DERIVED] β, com α [INPUT]"', '"estatuto": "[POSTO] axioma; [REAL/DERIVED] Meia-Nat; [DERIVED] β, com α [INPUT]"'),
]
i_ent = s.index('"inicio": "O axioma único é `ω(I) = 1` **[POSTULATE]**",')
j_ent = s.index("}", i_ent)
ent = s[i_ent:j_ent]
assert ent.count('"bytes_medidos": 556,') == 1, "o tamanho medido do trecho antigo não é o esperado"
novo_ent = ent.replace('"bytes_medidos": 556,', '"bytes_medidos": %d,' % len(tre))
for velho, novo in pares:
    assert novo_ent.count(velho) == 1 and s.count(velho) == 1, (velho[:60], novo_ent.count(velho), s.count(velho))
    novo_ent = novo_ent.replace(velho, novo)
s2 = s[:i_ent] + novo_ent + s[j_ent:]
d = json.loads(s2)
t3 = d[0]["trechos"][2]
assert d[0]["slug"].startswith("01-") and t3["arquivo"] == "README.md" and t3["inicio"] == INI_N and t3["fim"] == FIM_N
print("trecho novo (%d B):\n%s\n" % (len(tre), txt[:700] + " …"))
print("por quê:", t3["motivo"])
if "--gravar" in sys.argv:
    n = s2.encode("utf-8")
    bak = P.with_name(P.name + ".bak_%s_fatia01" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = P.with_name(P.name + ".tmp_f01")
    tmp.write_bytes(n)
    assert tmp.read_bytes() == n
    tmp.replace(P)
    print("gravado: %d -> %d B | depois sha16 %s" % (len(b), len(n), hashlib.sha256(n).hexdigest()[:16]))
else:
    print("(sem --gravar: nada foi escrito)")
