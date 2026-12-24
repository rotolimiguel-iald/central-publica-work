# -*- coding: utf-8 -*-
r"""A frase da v420 na parte p_igual_np.md do README (claude-site-custodia, 24/12/2026), pela proposta R1 da gerência c1
(work\cadeia_de_selo\v420\PROPOSTA_README_v420_R1_A_FRONTEIRA_COMO_O_CUSTO_EXISTENCIAL_DO_FEIXE.md, sha16 conferido contra o handoff).

O texto vem da proposta por script, nunca redigitado. No inglês, a frase entra depois de “The frontier in the classical language,
`AFronteira`, stays [OPEN].”. No português, depois de “A fronteira na língua clássica, `AFronteira`, segue [OPEN].”, dentro do parágrafo
que já é itálico e já começa por “PT —”: a marca “PT —” e os asteriscos da proposta não se repetem (só forma; as palavras são as da c1).

Uso:
    python parte_p_igual_np_v420.py preparar [--minima]   # grava a parte nova na pasta de espera, o manifesto e o diff (não toca o espelho)
    python parte_p_igual_np_v420.py repor --fazer         # depois do E03: backup de bytes da parte do espelho, e a parte nova por temporário
    python parte_p_igual_np_v420.py ver                   # só mostra o estado
--minima: a forma mínima da proposta (seção 4), para o caso de o README não caber no teto."""
import difflib
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CEN = Path(r"C:\IALD\Central de Patentes")
NOS = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós")
TB = Path(r"C:\IALD\Artigo\the_boundary")
REL = "tools/readme_pinado/readme_partes/p_igual_np.md"
PARTE = TB / REL
W = CEN / "work" / "custodia_v420_24dez"
ESPERA = W / "fontes_readme_em_espera"
NOVA = ESPERA / REL.replace("/", "__")
MANIFESTO = ESPERA / "MANIFESTO.json"
PROPOSTA = CEN / "work" / "cadeia_de_selo" / "v420" / "PROPOSTA_README_v420_R1_A_FRONTEIRA_COMO_O_CUSTO_EXISTENCIAL_DO_FEIXE.md"
HANDOFF = NOS / "HANDOFF_v420_CUSTODIA.md"
ANC_EN = "The frontier in the classical language, `AFronteira`, stays [OPEN]."
ANC_PT = "A fronteira na língua clássica, `AFronteira`, segue [OPEN]."


def sha(b):
    return hashlib.sha256(b).hexdigest()


def gravar(p, b):
    tmp = p.with_name(p.name + ".tmp_gravacao")
    tmp.write_bytes(b)
    if tmp.stat().st_size != len(b):
        raise SystemExit("PARAR: o temporário de %s não tem o tamanho esperado" % p.name)
    os.replace(tmp, p)


def textos_da_proposta(minima):
    b = PROPOSTA.read_bytes()
    h = HANDOFF.read_text(encoding="utf-8")
    m = re.search(r"PROPOSTA_README_v420_R1_A_FRONTEIRA_COMO_O_CUSTO_EXISTENCIAL_DO_FEIXE\.md`? \(sha16 `([0-9a-f]{16})`\)", h)
    if not m or m.group(1) != sha(b)[:16]:
        raise SystemExit("PARAR: a proposta não é a que o handoff pina (handoff %s, arquivo %s)" % (m and m.group(1), sha(b)[:16]))
    t = b.decode("utf-8")
    en = [l[2:] for l in t.splitlines() if l.startswith("> In v420 the kernel says")]
    pt = [l[2:] for l in t.splitlines() if l.startswith("> *PT — Na v420 o kernel diz")]
    if len(en) != 1 or len(pt) != 1:
        raise SystemExit("PARAR: a proposta não traz uma frase única em cada língua (%d, %d)" % (len(en), len(pt)))
    en, pt = en[0], pt[0]
    if not (pt.startswith("*PT — ") and pt.endswith("*")):
        raise SystemExit("PARAR: a forma do bloco português da proposta mudou")
    pt = pt[len("*PT — "):-1]
    if minima:
        # seção 4 da proposta: a oração do meio, de “`AFronteira` holds if and only if” até o primeiro [REAL], com “there” trocado por
        # “on the tape machine that receives only the formula”, seguida da última frase; em português, o mesmo, com “ali” trocado
        i, j = en.index("`AFronteira` holds if and only if"), en.index("[REAL]") + len("[REAL]")
        meio = en[i:j]
        if meio.count(" there ") != 1:
            raise SystemExit("PARAR: a forma mínima (EN) não acha “there” uma vez")
        fim_en = "The existence is in the kernel; the polynomial clock is not [OPEN]."
        if not en.endswith(fim_en):
            raise SystemExit("PARAR: a última frase (EN) mudou")
        en = meio.replace(" there ", " on the tape machine that receives only the formula ") + ". " + fim_en
        i, j = pt.index("`AFronteira` vale se e somente se"), pt.index("[REAL]") + len("[REAL]")
        meio = pt[i:j]
        if meio.count(" ali ") != 1:
            raise SystemExit("PARAR: a forma mínima (PT) não acha “ali” uma vez")
        fim_pt = "A existência está no kernel; o relógio polinomial, não [OPEN]."
        if not pt.endswith(fim_pt):
            raise SystemExit("PARAR: a última frase (PT) mudou")
        pt = meio.replace(" ali ", " na máquina de fita que recebe só a fórmula ") + ". " + fim_pt
    return en, pt, sha(b)


def nova_parte(base, en, pt):
    t = base.decode("utf-8")
    if "\r" in t:
        raise SystemExit("PARAR: a parte do espelho tem CR; este script só sabe LF")
    if t.count(ANC_EN) != 1 or t.count(ANC_PT + "*") != 1:
        raise SystemExit("PARAR: as âncoras não aparecem exatamente uma vez (EN %d, PT %d)" % (t.count(ANC_EN), t.count(ANC_PT + "*")))
    if ("In v420 the kernel" in t) or ("`AFronteira` holds if and only if" in t):
        raise SystemExit("PARAR: a parte já traz a frase da v420")
    t = t.replace(ANC_EN, ANC_EN + " " + en, 1).replace(ANC_PT + "*", ANC_PT + " " + pt + "*", 1)
    return t.encode("utf-8")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "ver"
    if cmd == "preparar":
        minima = "--minima" in sys.argv
        en, pt, hp = textos_da_proposta(minima)
        base = PARTE.read_bytes()
        novo = nova_parte(base, en, pt)
        ESPERA.mkdir(exist_ok=True)
        forma = "minima" if minima else "inteira"
        if NOVA.exists() and NOVA.read_bytes() != novo:
            antiga = NOVA.with_name(NOVA.name + ".bak_%s" % time.strftime("%Y%m%d_%H%M%S"))
            antiga.write_bytes(NOVA.read_bytes())
            print("a parte em espera anterior foi guardada em", antiga.name)
        gravar(NOVA, novo)
        man = {"schema": "iald.custodia.fontes_readme_em_espera/v1", "versao": "v420", "quem": "claude-site-custodia",
               "por_que": ("a frase da v420 na parte p_igual_np.md (proposta R1 da gerência c1, sha256 %s), forma %s; entra no espelho depois do "
                           "E03 e antes do E08 (lição 1 da custódia v419)") % (hp, forma),
               "fontes": {REL: {"tipo": "rastreado", "base_sha256": sha(base), "base_tamanho": len(base),
                                "sha256": sha(novo), "tamanho": len(novo)}}}
        gravar(MANIFESTO, (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
        d = "".join(difflib.unified_diff(base.decode("utf-8").splitlines(True), novo.decode("utf-8").splitlines(True),
                                         "a/" + REL, "b/" + REL, n=0))
        dp = W / ("DIFF_PARTE_P_IGUAL_NP_v420_%s.diff" % forma)
        gravar(dp, d.encode("utf-8"))
        print(json.dumps({"forma": forma, "acrescimo_en_bytes": len((" " + en).encode("utf-8")), "acrescimo_pt_bytes": len((" " + pt).encode("utf-8")),
                          "base": [len(base), sha(base)[:16]], "nova": [len(novo), sha(novo)[:16]], "diff": [str(dp), sha(d.encode("utf-8"))[:16]]},
                         ensure_ascii=False, indent=1))
        return 0
    man = json.loads(MANIFESTO.read_text(encoding="utf-8"))
    f = man["fontes"][REL]
    atual = PARTE.read_bytes()
    nova = NOVA.read_bytes()
    if sha(nova) != f["sha256"]:
        raise SystemExit("PARAR: a parte em espera não confere com o manifesto")
    print("espelho: %d B sha16 %s | base do manifesto %s | em espera %d B sha16 %s" % (len(atual), sha(atual)[:16], f["base_sha256"][:16], len(nova), sha(nova)[:16]))
    if cmd == "ver":
        return 0
    if cmd == "repor":
        if sha(atual) == f["sha256"]:
            print("a parte do espelho já é a nova: nada a fazer")
            return 0
        if sha(atual) != f["base_sha256"]:
            raise SystemExit("PARAR: a parte do espelho não é a base do manifesto (mudou desde o preparo)")
        if "--fazer" not in sys.argv:
            print("MODO SECO: nada gravado (use --fazer)")
            return 0
        bak = PARTE.with_name(PARTE.name + ".bak_%s_readme_v420" % time.strftime("%Y%m%d_%H%M%S"))
        bak.write_bytes(atual)
        if sha(bak.read_bytes()) != sha(atual):
            raise SystemExit("PARAR: o backup não confere")
        gravar(PARTE, nova)
        print("reposta: %s (%d B, sha16 %s); backup %s" % (REL, len(nova), sha(PARTE.read_bytes())[:16], bak.name))
        return 0 if sha(PARTE.read_bytes()) == f["sha256"] else 1
    raise SystemExit("comando desconhecido: %s" % cmd)


if __name__ == "__main__":
    sys.exit(main())
