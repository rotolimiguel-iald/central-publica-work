# -*- coding: utf-8 -*-
"""Aplica a NOTA DATADA do box da ação no disco do site (index.html e i18n.js; a fórmula do box NÃO muda). Só depois da palavra do operador.
Texto: NOTA_DO_BOX_RASCUNHO_13nov.md, variante N1 (completa) ou N1 sem a última frase (curta). A data da nota é a do dia em que ela é posta,
lida do relógio. Backup de bytes; cada âncora tem de aparecer exatamente uma vez; idempotente pela marca. Nada é publicado aqui.
Uso: python -X utf8 <este> --variante completa|curta [--gravar]"""
import hashlib, sys, time
from pathlib import Path

V = Path(r"C:\IALD\Site\tgl\v3.0")
GRAVAR = "--gravar" in sys.argv
var = sys.argv[sys.argv.index("--variante") + 1] if "--variante" in sys.argv else None
if var not in ("completa", "curta"):
    sys.exit("diga --variante completa|curta")
HOJE = time.strftime("%d/%m/%Y")
TS = time.strftime("%Y%m%d_%H%M%S")
EN1 = ("Note beside (%s): Article A does not write the kinetic term of Ψ, and the factor in front of ξR|Ψ|² depends on its normalisation: "
       "with a kinetic term at coefficient 1 the term is −ξR|Ψ|², the form written here; at coefficient ½ the same equation of motion comes from −½ξR|Ψ|².") % HOJE
EN2 = " How the scalar Ψ of the equation and the field strength Φ<sub>μν</sub> of ℒ<sub>field</sub> fit in one action is an open item of the programme [OPEN]."
PT1 = ("Nota ao lado (%s): o Artigo A não escreve o termo de movimento de Ψ, e o fator diante de ξR|Ψ|² depende da normalização dele: "
       "com termo de movimento de coeficiente 1 o termo é −ξR|Ψ|², a forma escrita aqui; com coeficiente ½ a mesma equação de movimento sai de −½ξR|Ψ|².") % HOJE
PT2 = " Como o Ψ escalar da equação e o tensor Φ<sub>μν</sub> de ℒ<sub>campo</sub> entram numa só ação é item aberto do programa [OPEN]."
EN = EN1 + (EN2 if var == "completa" else "")
PT = PT1 + (PT2 if var == "completa" else "")
ANC_EN = "the kernel holds the equation of motion as a named hypothesis [REAL]. Full part:"
ANC_PT = "o kernel guarda a equação de movimento como hipótese nomeada [REAL]. Parte completa:"
NOVO_EN = ANC_EN.replace(" Full part:", " " + EN + " Full part:")
NOVO_PT = ANC_PT.replace(" Parte completa:", " " + PT + " Parte completa:")
assert "'" not in EN and "'" not in PT, "aspa simples quebraria a string do i18n.js"
PLANO = {"index.html": [(ANC_EN, NOVO_EN, 1)], "i18n.js": [(ANC_EN, NOVO_EN, 1), (ANC_PT, NOVO_PT, 1)]}
for nome, trocas in PLANO.items():
    p = V / nome
    b = p.read_bytes()
    s = b.decode("utf-8")
    if "Note beside (" in s and "does not write the kinetic term" in s:
        print("%-11s já tem a nota (nada a fazer)" % nome)
        continue
    for velho, novo, n in trocas:
        assert s.count(velho) == n, (nome, s.count(velho), velho[:60])
        s = s.replace(velho, novo)
    n2 = s.encode("utf-8")
    print("%-11s %d -> %d B (+%d) | sha16 antes %s depois %s" % (nome, len(b), len(n2), len(n2) - len(b), hashlib.sha256(b).hexdigest()[:16], hashlib.sha256(n2).hexdigest()[:16]))
    if GRAVAR:
        bak = p.with_name(p.name + ".bak_%s_nota_do_box" % TS)
        bak.write_bytes(b)
        assert bak.read_bytes() == b
        tmp = p.with_name(p.name + ".tmp_nota")
        tmp.write_bytes(n2)
        assert tmp.read_bytes() == n2
        tmp.replace(p)
print("variante:", var, "| data da nota:", HOJE, "|", "GRAVADO no disco do site (não publicado)" if GRAVAR else "MODO SECO")
print("EN:", EN)
print("PT:", PT)
