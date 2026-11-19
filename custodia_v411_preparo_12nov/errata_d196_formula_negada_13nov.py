# -*- coding: utf-8 -*-
"""Errata pós-auditoria da v411, D196 (13/11/2026, claude-site-custodia; decisão da gerência c1: «a forma negada entra na lista FORMULAS do
portão (textos.py), com controle negativo dos dois lados»).

O portão de textos da G1 (`textos.portao`) só aceita CONFIRMED dentro das fórmulas da régua. O «never CONFIRMED» do ESTADO_ATUAL (que NEGA
a palavra, como a régua manda) reprovava como falso positivo. A fórmula entra como « never CONFIRMED», COM o espaço antes: a lista é de
substrings, e sem o espaço «whenever CONFIRMED» passaria (o controle negativo confere). Entra por acréscimo FORA da tupla (nenhum
comentário dentro de expressão entre colchetes), com nota AO LADO. textos.py é CRLF: os bytes novos usam CRLF.
Backup de bytes; temporário; conferência. Idempotente. Uso: python -X utf8 <este>"""
import hashlib, os, time
from pathlib import Path

ALVO = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1\textos.py")
ANC = '            "PROVED is validity", "PROVADA = validade", "nunca é a palavra da creditação")\r\n'
ACRESC = ('# AO LADO (13/11/2026, claude-site-custodia; D196 da gerência c1, errata depois do auditar limpo da v411): a forma NEGADA\r\n'
          '# « never CONFIRMED» (ESTADO_ATUAL: «… more sensitive data can revise — never CONFIRMED», «… the operator’s act, never CONFIRMED»)\r\n'
          '# nega a palavra e reprovava como falso positivo. Entra COM o espaço antes, porque a lista é de substrings: sem ele, «whenever\r\n'
          '# CONFIRMED» passaria. No começo de linha ou depois de hífen segue reprovando (fica do lado fechado). Controles dos dois lados em\r\n'
          '# work\\custodia_v411_preparo_12nov\\testar_d196_formula_negada_13nov.py.\r\n'
          'FORMULAS = FORMULAS + (" never CONFIRMED",)\r\n')

b = ALVO.read_bytes()
t = b.decode("utf-8")
if ACRESC in t:
    print("já aplicada")
else:
    assert t.count(ANC) == 1, "a âncora (fim da tupla FORMULAS) não está exatamente uma vez - PARAR"
    assert 'FORMULAS = FORMULAS +' not in t, "já há acréscimo à FORMULAS - PARAR"
    bak = ALVO.with_name(ALVO.name + ".bak_%s_d196" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b); assert bak.read_bytes() == b
    n = t.replace(ANC, ANC + ACRESC, 1).encode("utf-8")
    assert n.count(b"\n") == n.count(b"\r\n"), "LF solto - PARAR"
    tmp = ALVO.with_name(ALVO.name + ".tmp_d196"); tmp.write_bytes(n); assert tmp.read_bytes() == n
    os.replace(tmp, ALVO); assert ALVO.read_bytes() == n and len(n) > len(b)
    print("aplicada: %d -> %d B | backup %s (sha16 %s)" % (len(b), len(n), bak.name, hashlib.sha256(b).hexdigest()[:16]))
print("textos.py sha16", hashlib.sha256(ALVO.read_bytes()).hexdigest()[:16])
