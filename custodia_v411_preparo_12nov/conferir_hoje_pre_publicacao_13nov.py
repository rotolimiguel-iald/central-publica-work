# -*- coding: utf-8 -*-
"""Os três casos «de hoje» do testar_h0dn_marcadores.py (escritos para o espelho ANTES da custódia da v411) conferidos contra o que eram:
o espelho no commit pai do commit da custódia (lido por `git show`, sem tocar a árvore), e o REGISTRO_FASE9_V2.md de fato publicado.
13/11/2026, claude-site-custodia. Só leitura. Uso: python -X utf8 <este> <commit da custódia no espelho>"""
import hashlib, json, subprocess, sys
from pathlib import Path

CEN = Path(r"C:\IALD\Central de Patentes")
TB = Path(r"C:\IALD\Artigo\the_boundary")
sys.path.insert(0, str(CEN / "tools"))
from custodia_g1 import readme_pinado as RP  # noqa: E402

COMMIT = sys.argv[1]


def show(c, p):
    r = subprocess.run(["git", "-C", str(TB), "show", "%s:%s" % (c, p)], capture_output=True)
    assert r.returncode == 0, "git show %s:%s falhou: %s" % (c, p, r.stderr[-300:])
    return r.stdout


pai = subprocess.run(["git", "-C", str(TB), "rev-parse", COMMIT + "^"], capture_output=True, text=True).stdout.strip()
ok = fal = 0


def caso(n, c, d=""):
    global ok, fal
    ok, fal = (ok + 1, fal) if c else (ok, fal + 1)
    print("  %s %s %s" % ("ok  " if c else "FALHA", n, d))


pb = show(pai, "PRIMORDIAL.json")
P_velho = json.loads(pb.decode("utf-8"))
C_velho = RP.Ctx(P_velho, pb)
readme_pai = show(pai, "README.md").decode("utf-8")
print("espelho antes da custódia: commit %s (pai de %s); PRIMORDIAL sha16 %s; README %d B" % (pai[:8], COMMIT, hashlib.sha256(pb).hexdigest()[:16], len(readme_pai.encode("utf-8"))))
hub_velho = RP.b_primordial(C_velho)
hub_velho = hub_velho[hub_velho.index("> **Hubble-ratio test**"):]
hpt_velho = RP.b_hubble_pt(C_velho)
FALA_V = "> *«%s»* — the author, %s (verbatim, sha16 `%s`) `[INPUT: the author’s judgement, not a claim of the program]`\n" % (
    C_velho.v("operador.frase_4_44_sic"), C_velho.v("operador.data"), C_velho.f("operador_verbatim", "sha16"))
CIT_V = ("> *The author’s judgement of %s on this result is cited by date and sha256, not transcribed (verbatim file sha16 `%s`).* "
         "`[INPUT: the author’s judgement, not a claim of the program]`\n" % (C_velho.v("operador.data"), C_velho.f("operador_verbatim", "sha16")))
caso("b_hubble_pt INTACTA: a do README de ANTES da custódia, com a frase do autor no fim", hpt_velho in readme_pai and hpt_velho.endswith(FALA_V))
reg_pub = (TB / "REGISTRO_FASE9_V2.md").read_text(encoding="utf-8")
reg_git = show(COMMIT, "REGISTRO_FASE9_V2.md").decode("utf-8")
caso("o REGISTRO_FASE9_V2.md do disco é o do commit da custódia", reg_pub.replace("\r\n", "\n") == reg_git.replace("\r\n", "\n"))
reg_n = reg_pub.replace("\r\n", "\n")
caso("REGISTRO publicado: o painel EN de antes, e o PT igual exceto a frase do autor, trocada pela citação",
     hub_velho in readme_pai and hub_velho in reg_n and (hpt_velho[:-len(FALA_V)] + CIT_V) in reg_n and reg_n.endswith(CIT_V))
caso("REGISTRO publicado: a frase do autor não está transcrita", C_velho.v("operador.frase_4_44") not in reg_n and FALA_V not in reg_n and "«" not in reg_n)
it_pai = P_velho.get("itens", {})
caso("PRIMORDIAL de ANTES da custódia sem item h0dn.*", not any(k.startswith("h0dn.") for k in it_pai))
it_hoje = json.loads((TB / "PRIMORDIAL.json").read_text(encoding="utf-8")).get("itens", {})
caso("PRIMORDIAL publicado (v411, registro aberto) com h0dn.aberto = true", (it_hoje.get("h0dn.aberto") or {}).get("valor") is True)
caso("README de hoje sem o painel antigo da Fase 9 V2 (substituído pelo apontador)", "> **Hubble-ratio test**" not in (TB / "README.md").read_text(encoding="utf-8"))
print("RESULTADO: %d ok, %d falha" % (ok, fal))
sys.exit(1 if fal else 0)
