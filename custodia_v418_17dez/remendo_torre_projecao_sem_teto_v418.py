# -*- coding: utf-8 -*-
"""Remendo estreito da Torre (17/12/2026, claude-site-custodia; revisão: gerência c1).

O que muda: a regra da Torre que diz se a projeção padrão do CLI da ACOM é adaptativa.
Ela reconhecia a projeção adaptativa só pela linha `AUTO_PROJECT_CAP =`. Em 16/12/2026 a gerência c1 tirou esse teto,
por ordem do operador (bytes: work\\cunhagens_13out\\OPERADOR_16dez_otimo_prossiga_com_tudo_atualizar_toda_a_memoria_e_o_readme_o_limite_do_acom_nao_tem_necessidade_verbatim.txt,
sha16 172bdbb043da3a85). O código continua adaptativo, agora sem teto próprio (AUTO_PROJECT_MARGIN + o modo auto_enlarged), e a Torre
passou a ler «FIXA», o que é falso: o C19 da custódia v418 parou nesse DEFASADO.

O remendo: adaptativa = a forma antiga (com AUTO_PROJECT_CAP) OU a forma de 16/12 (AUTO_PROJECT_MARGIN e o modo "auto_enlarged").
A forma de 13/10, sem nenhuma das duas, segue FIXA (DEFASADO). Nada mais muda.

Uso: python -X utf8 remendo_torre_projecao_sem_teto_v418.py            (seco: testa e mostra)
     python -X utf8 remendo_torre_projecao_sem_teto_v418.py --aplicar  (backup de bytes, temporário, conferência, troca)
"""
import hashlib
import os
import re
import sys
import time
from pathlib import Path

TORRE = Path(r"C:\IALD\TORRE_IALD\torre.py")
ACOM = Path(r"C:\IALD\MEMORIA_IALD")

VELHA = '        out["projecao_adaptativa"] = bool(re.search(r"^AUTO_PROJECT_CAP\\s*=", s, re.M))\n'
NOVA = (
    '        # AO LADO (17/12/2026, claude-site-custodia; revisão da gerência c1): em 16/12/2026 o teto próprio (AUTO_PROJECT_CAP) saiu,\n'
    '        # por ordem do operador (OPERADOR_16dez_..._o_limite_do_acom_nao_tem_necessidade_verbatim.txt, sha16 172bdbb043da3a85); a projeção\n'
    '        # segue adaptativa, sem teto (AUTO_PROJECT_MARGIN e o modo "auto_enlarged"). Adaptativa = a forma de 31/10 OU a de 16/12.\n'
    '        out["projecao_adaptativa"] = bool(re.search(r"^AUTO_PROJECT_CAP\\s*=", s, re.M)) or bool(\n'
    '            re.search(r"^AUTO_PROJECT_MARGIN\\s*=", s, re.M) and re.search(r"[\\x22\\x27]auto_enlarged[\\x22\\x27]", s))\n'
)


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


def regra_nova(s):
    return bool(re.search(r"^AUTO_PROJECT_CAP\s*=", s, re.M)) or bool(
        re.search(r"^AUTO_PROJECT_MARGIN\s*=", s, re.M) and re.search(r"[\x22\x27]auto_enlarged[\x22\x27]", s))


def regra_velha(s):
    return bool(re.search(r"^AUTO_PROJECT_CAP\s*=", s, re.M))


def main():
    aplicar = "--aplicar" in sys.argv
    b = TORRE.read_bytes()
    t = b.decode("utf-8")
    crlf = "\r\n" in t
    velha = VELHA.replace("\n", "\r\n") if crlf else VELHA
    nova = NOVA.replace("\n", "\r\n") if crlf else NOVA
    n = t.count(velha)
    print("torre.py %d B sha16 %s; CRLF=%s; ocorrências da linha velha: %d" % (len(b), sha16(b), crlf, n))
    if n != 1:
        print("PARAR: a linha velha não aparece exatamente uma vez")
        return 20

    # os três estados do CLI da ACOM: 13/10 (sem adaptativa), 31/10 (com teto), hoje (sem teto)
    casos = [
        (ACOM / "session_memory.py.bak_20261013_120157_691737", False),
        (ACOM / "session_memory.py.bak_20261216_164534", True),
        (ACOM / "session_memory.py", True),
    ]
    falhou = False
    for p, esperado in casos:
        s = p.read_text(encoding="utf-8")
        a, v = regra_nova(s), regra_velha(s)
        ok = a == esperado
        falhou |= not ok
        print("  %-48s velha=%-5s nova=%-5s esperado=%-5s %s" % (p.name, v, a, esperado, "OK" if ok else "FALHA"))
    if falhou:
        print("PARAR: a regra nova não separa os três estados")
        return 20

    # a regra embutida no texto NOVA tem de ser a mesma que testei: compilo o trecho e comparo nos três casos
    ns = {"re": re}
    corpo = "def f(s):\n    out = {}\n" + "".join("    " + ln.strip() + "\n" if ln.strip().startswith("#") else ln.replace("        ", "    ", 1) for ln in NOVA.splitlines(True)) + "    return out['projecao_adaptativa']\n"
    exec(compile(corpo, "<nova>", "exec"), ns)
    for p, esperado in casos:
        if ns["f"](p.read_text(encoding="utf-8")) != esperado:
            print("PARAR: o texto embutido diverge da regra testada em %s" % p.name)
            return 20
    print("  o texto embutido dá o mesmo nos três casos")

    t2 = t.replace(velha, nova)
    b2 = t2.encode("utf-8")
    compile(t2, str(TORRE), "exec")
    print("novo: %d B (+%d) sha16 %s; compila" % (len(b2), len(b2) - len(b), sha16(b2)))
    if not aplicar:
        print("MODO SECO: nada gravado (use --aplicar)")
        return 0
    bak = TORRE.with_name(TORRE.name + ".bak_%s_projecao_sem_teto" % time.strftime("%Y%m%d_%H%M%S"))
    bak.write_bytes(b)
    assert bak.read_bytes() == b
    tmp = TORRE.with_name(TORRE.name + ".tmp_remendo")
    tmp.write_bytes(b2)
    assert tmp.stat().st_size == len(b2) and tmp.read_bytes() == b2
    os.replace(tmp, TORRE)
    assert TORRE.read_bytes() == b2
    print("APLICADO: backup %s (sha16 %s); torre.py sha16 %s" % (bak.name, sha16(b), sha16(b2)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
