# -*- coding: utf-8 -*-
r"""14/12/2026 (claude-site-custodia, custódia v417): a lista dos módulos novos nos textos da custódia ganha TETO, e a biblioteca de terceiros
embutida no kernel conta à parte. Medido: a v417 traz 850 módulos novos (161 da casa e 689 arquivos de TGLExt/CLRSLean/), e o assunto do commit
do espelho (70b6fb00) saiu com 28.314 bytes. Troca exata (cada padrão uma vez), respeitando o fim de linha do arquivo; sem --aplicar, só confere.
Os backups de bytes foram feitos antes (.bak_20261214_053743_lista_de_modulos_v417)."""
import ast
import os
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
G = Path(r"C:\IALD\Central de Patentes\tools\custodia_g1")
APLICAR = "--aplicar" in sys.argv

AJUDANTE = '''def sem_aspas_simples(t):
    return t.replace("'", "’")


# AO LADO (14/12/2026, claude-site-custodia, custódia v417): a lista dos módulos novos num texto para gente tem TETO, e a biblioteca de terceiros
# embutida no kernel conta à parte, pelo nome. Medido na v417: 850 módulos novos (161 da casa e 689 arquivos de TGLExt/CLRSLean/); o assunto do
# commit do espelho saiu com 28.314 bytes (70b6fb00). Sem terceiros e até o teto, o texto é o de antes, letra por letra.
TETO_DA_LISTA_DE_MODULOS = 12


def modulos_da_casa_e_de_terceiros(modulos):
    """(os da casa, {biblioteca: quantos arquivos}). A divisão é a do índice de leitura (leitura_ia.TERCEIROS: prefixo relativo ao kernel e rótulo)."""
    from . import leitura_ia
    casa, terc = [], {}
    for m in modulos:
        rot = next((r for p, r in leitura_ia.TERCEIROS if m.startswith(p)), None)
        if rot is None:
            casa.append(m)
        else:
            nome = rot.split(" (")[0]
            terc[nome] = terc.get(nome, 0) + 1
    return casa, terc


def lista_de_modulos(modulos, fmt="%s", sep=", ", base=True, lingua="pt"):
    """Os nomes dos módulos novos para um texto de gente (commit, diário, memória). Sem acento, para servir à mensagem de commit."""
    casa, terc = modulos_da_casa_e_de_terceiros(modulos)
    nomes = [fmt % (_base(m) if base else m) for m in casa]
    teto = TETO_DA_LISTA_DE_MODULOS
    if not terc and len(nomes) <= teto:
        return sep.join(nomes)
    pt = lingua == "pt"
    partes = []
    if nomes:
        cab = sep.join(nomes[:teto])
        if len(nomes) > teto:
            cab += (" e mais %d da casa (%d ao todo)" if pt else " and %d more of the house (%d in all)") % (len(nomes) - teto, len(nomes))
        partes.append(cab)
    for nome, n in sorted(terc.items()):
        partes.append(("%d arquivos da biblioteca de terceiros %s" if pt else "%d files of the third-party library %s") % (n, nome))
    return "; ".join(partes)
'''

TROCAS = [
    ("textos.py",
     'def sem_aspas_simples(t):\n    return t.replace("\'", "’")\n',
     AJUDANTE),
    ("textos.py",
     '"" if len(mods) == 1 else "s", " e ".join(mods) if mods else "nenhum", F["escada"]["texto"], v)',
     '"" if len(mods) == 1 else "s", (lista_de_modulos(F["kernel"]["modulos_novos"], sep=" e ") or "nenhum"), F["escada"]["texto"], v)   # 14/12/2026: era " e ".join(mods) if mods else "nenhum" (o teto)'),
    ("central.py",
     '    mods = [textos._base(m) for m in Fa["kernel"]["modulos_novos"]]\n    chave = ("camadas_%s" % v)\n',
     '    # AO LADO (14/12/2026, claude-site-custodia, custódia v417): era\n'
     '    #     mods = [textos._base(m) for m in Fa["kernel"]["modulos_novos"]]\n'
     '    # A medida «algum dispositivo cita as pedras novas» é das pedras DA CASA. Os 689 arquivos da biblioteca de terceiros (TGLExt/CLRSLean/) têm\n'
     '    # nomes genéricos (At, Core, Run, Basic…): `TGLExt\\.(…|At|…)`, lido sem caixa, casaria com `TGLExt.Atrator…` e contaria uso que não existe.\n'
     '    mods = [textos._base(m) for m in textos.modulos_da_casa_e_de_terceiros(Fa["kernel"]["modulos_novos"])[0]]\n    chave = ("camadas_%s" % v)\n'),
    ("central.py",
     '    mods = ", ".join(textos._base(x) for x in Fa["kernel"]["modulos_novos"]) or "nenhum"\n',
     '    mods = textos.lista_de_modulos(Fa["kernel"]["modulos_novos"]) or "nenhum"   # 14/12/2026: era ", ".join(textos._base(x) for x in …) (o teto; terceiros à parte)\n'),
    ("memorias.py",
     '    mods = ", ".join("`%s`" % x for x in Fa["kernel"]["modulos_novos"]) or "nenhum"\n',
     '    mods = textos.lista_de_modulos(Fa["kernel"]["modulos_novos"], fmt="`%s`", base=False) or "nenhum"   # 14/12/2026: era ", ".join("`%s`" % x for x in …) (o teto; terceiros à parte)\n'),
    ("memorias.py",
     'Fa["kernel"]["declaracoes"], ", ".join(Fa["kernel"]["modulos_novos"]) or "nenhum",',
     'Fa["kernel"]["declaracoes"], textos.lista_de_modulos(Fa["kernel"]["modulos_novos"], base=False) or "nenhum",   # 14/12/2026: o teto; terceiros à parte'),
]

textos, eols, falhas = {}, {}, []
for nome, velho, novo in TROCAS:
    p = G / nome
    if p not in textos:
        raw = p.read_bytes()
        eols[p] = "\r\n" if raw.count(b"\r\n") > raw.count(b"\n") // 2 else "\n"
        textos[p] = raw.decode("utf-8").replace("\r\n", "\n")
    t = textos[p]
    if novo in t:
        print("já aplicado: %s · %r" % (nome, velho.strip()[:60]))
        continue
    n = t.count(velho)
    if n != 1:
        falhas.append("%s: o padrão aparece %d vez(es): %r" % (nome, n, velho.strip()[:80]))
        continue
    textos[p] = t.replace(velho, novo)
    print("pode trocar: %s · %r" % (nome, velho.strip()[:60]))
for p, t in textos.items():
    try:
        ast.parse(t)
    except SyntaxError as e:
        falhas.append("%s: o resultado não é Python válido: %s" % (p.name, e))
if falhas:
    raise SystemExit("PARAR, nada foi escrito:\n  " + "\n  ".join(falhas))
if not APLICAR:
    print("MODO SECO: nada foi escrito (use --aplicar)")
    sys.exit(0)
for p, t in textos.items():
    b = t.replace("\n", eols[p]).encode("utf-8")
    if p.read_bytes() == b:
        continue
    tmp = p.with_name(p.name + ".tmp_remendo")
    tmp.write_bytes(b)
    assert tmp.stat().st_size == len(b)
    os.replace(tmp, p)
    print("escrito: %s (%d bytes, fim de linha %r)" % (p.name, len(b), eols[p]))
print("APLICADO")
