# -*- coding: utf-8 -*-
r"""Gera a parte do README «a constante da luz e a assinatura de Lorentz» da v419, VERBATIM dos blocos públicos do handoff
(claude-site-custodia, 23/12/2026; a rever pela gerência c1 antes do push).

O pedido do operador é de 20/12/2026, por bytes (work\cunhagens_13out\OPERADOR_20dez_v419_o_fechamento_de_p_np_fronteira_igual_linguagem_incorporar_
tudo_e_a_constante_da_luz_no_readme_verbatim.txt, sha16 19203b3adc448d9a): a constante da luz e o estatuto da assinatura de Lorentz no README. O handoff
(item 5 da custódia; pendência 5 do operador) diz que o texto está nos blocos das seções 2 e 3 da página e que o texto do README é da custódia, com ele.

Entram, sem mudar uma letra: a seção 2 inteira (TEXTO_PUBLICO_README_{EN,PT}_CONSTANTE_DA_LUZ_CORTE_BETA_v419: a abertura e os seis itens) e, da seção 3
(TEXTO_PUBLICO_README_{EN,PT}_PAR_EM_H4_LORENTZ_TRIPLO_v419), a primeira frase da abertura e os itens 1, 2, 3 e 6 (a assinatura forçada, a assinatura e o
grupo das cunhas, a cinemática do atlas curvo, o reflexo do Nome é a métrica). Os títulos das subseções são os títulos dos blocos, sem o número da página;
o da seção 3 é da custódia, porque o bloco inteiro não vem. O resto da seção 3 e as outras quinze seções estão em TEXTO_PUBLICO_v419.md (E04).
Cada linha copiada é conferida como trecho do handoff (fail-closed). Escreve só onde --saida mandar; sem --saida, imprime o tamanho."""
import argparse
import hashlib
import os
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HANDOFF = Path(r"C:\IALD\Artigo\Haja_Luz\A Ponte e o Um\Nós\HANDOFF_v419_CUSTODIA.md")
V = "v419"
NOME = "luz_e_lorentz.md"
RX = re.compile(r"<!-- INICIO_(TEXTO_PUBLICO_README_[A-Z0-9_]+?)_(v\d{3,}) -->\n(.*?)\n<!-- FIM_\1_\2 -->", re.S)
ITENS_LORENTZ = (1, 2, 3, 6)
NOTA_EN = "Section numbers in the text are those of that file; in the last item, “the item above (`rigidity`)” is the first one, “The forced signature”."
NOTA_PT = "Os números de seção no texto são os desse arquivo; no último item, “o item anterior (`rigidity`)” é o primeiro, “A assinatura forçada”."


def parar(msg):
    sys.exit("PARAR: " + msg)


def partes_do_bloco(b):
    linhas = b.split("\n")
    if not linhas[0].startswith("## "):
        parar("bloco sem título: %r" % linhas[0][:60])
    titulo = re.sub(r"^## \d+\. ", "", linhas[0])
    intro = [l for l in linhas[1:] if l and not l.startswith("- ")]
    itens = [l for l in linhas if l.startswith("- ")]
    if len(intro) != 1:
        parar("a abertura do bloco não é um parágrafo só (%d)" % len(intro))
    return titulo, intro[0], itens


def primeira_frase(s):
    m = re.match(r"(.+?\.)(?:\s|$)", s)
    if not m:
        parar("abertura sem primeira frase")
    return m.group(1)


def montar():
    hb = HANDOFF.read_bytes()
    ht = hb.decode("utf-8")
    hs = hashlib.sha256(hb).hexdigest()
    bl = {m.group(1): m.group(3) for m in RX.finditer(ht) if m.group(2) == V}
    k = "TEXTO_PUBLICO_README_%s_%s"
    luz = {lg: partes_do_bloco(bl[k % (lg, "CONSTANTE_DA_LUZ_CORTE_BETA")]) for lg in ("EN", "PT")}
    par = {lg: partes_do_bloco(bl[k % (lg, "PAR_EM_H4_LORENTZ_TRIPLO")]) for lg in ("EN", "PT")}
    for lg in ("EN", "PT"):
        if len(luz[lg][2]) != 6 or len(par[lg][2]) != 16:
            parar("o número de itens mudou (%s: %d e %d)" % (lg, len(luz[lg][2]), len(par[lg][2])))
    L = ["## The constant of light and the Lorentz signature · a constante da luz e a assinatura de Lorentz `[v419 — verbatim from the public text of the version; status per item]`", ""]
    L += ["### %s · %s" % (luz["EN"][0], luz["PT"][0]), "", luz["EN"][1], ""] + luz["EN"][2] + ["", "*PT —* " + luz["PT"][1], ""] + luz["PT"][2] + [""]
    L += ["### The Lorentz signature, the group of the wedges and the curved atlas · a assinatura de Lorentz, o grupo das cunhas e o atlas curvo", "",
          primeira_frase(par["EN"][1]), ""] + [par["EN"][2][i - 1] for i in ITENS_LORENTZ]
    L += ["", "*PT —* " + primeira_frase(par["PT"][1]), ""] + [par["PT"][2][i - 1] for i in ITENS_LORENTZ] + [""]
    # AO LADO (23/12/2026, claude-site-custodia; ajuste (b) da revisão da gerência c1, REVISAO_C1_README_v419_23dez.txt, texto dela verbatim):
    # as duas remissões que o recorte expõe — os números de seção e «the item above (`rigidity`)», que é o primeiro item do recorte
    for lg, rem, tit in (("EN", "the item above (`rigidity`)", "The forced signature"), ("PT", "o item anterior (`rigidity`)", "A assinatura forçada")):
        if rem not in par[lg][2][ITENS_LORENTZ[-1] - 1] or not par[lg][2][ITENS_LORENTZ[0] - 1].startswith("- **%s**" % tit):
            parar("a nota das remissões não confere com o recorte (%s)" % lg)
    fmt = ("*Verbatim from the handoff of %s (`%s`, sha16 `%s`): section 2 of the public text of the version, whole, and, from section 3 (“%s”), the first "
           "sentence and items %s. The rest of section 3 and the other sections are in `TEXTO_PUBLICO_%s.md`, at the root of this repository. "
           + NOTA_EN + " "
           "PT — Verbatim do handoff da %s: a seção 2 do texto público, inteira, e, da seção 3 (“%s”), a primeira frase e os itens %s; o resto está em "
           "`TEXTO_PUBLICO_%s.md`. " + NOTA_PT + "*")
    L += [fmt % (V, HANDOFF.name, hs[:16], par["EN"][0], ", ".join(map(str, ITENS_LORENTZ[:-1])) + " and " + str(ITENS_LORENTZ[-1]), V,
                 V, par["PT"][0], ", ".join(map(str, ITENS_LORENTZ[:-1])) + " e " + str(ITENS_LORENTZ[-1]), V), "", ""]
    texto = "\n".join(L)
    # cada linha que veio do handoff é trecho dele, letra por letra
    copiadas = [luz[lg][1] for lg in ("EN", "PT")] + [x for lg in ("EN", "PT") for x in luz[lg][2]]
    copiadas += [primeira_frase(par[lg][1]) for lg in ("EN", "PT")] + [par[lg][2][i - 1] for lg in ("EN", "PT") for i in ITENS_LORENTZ]
    copiadas += [luz[lg][0] for lg in ("EN", "PT")]
    fora = [c[:60] for c in copiadas if c not in ht]
    if fora:
        parar("trecho que não está no handoff: %s" % fora)
    if "{{" in texto or "}}" in texto:
        parar("a parte não pode ter chaves duplas (o motor do template as leria)")
    return texto, hs, len(copiadas)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--saida", help="pasta readme_partes onde gravar %s" % NOME)
    a = ap.parse_args()
    texto, hs, n = montar()
    b = texto.encode("utf-8")
    print("parte %s: %d B, sha16 %s | %d trechos conferidos no handoff (sha16 %s)" % (NOME, len(b), hashlib.sha256(b).hexdigest()[:16], n, hs[:16]))
    if not a.saida:
        return 0
    alvo = Path(a.saida) / NOME
    if alvo.exists():
        if alvo.read_bytes() == b:
            print("inalterada:", alvo)
            return 0
        parar("já existe e é diferente: %s (nada se sobrescreve aqui)" % alvo)
    tmp = alvo.with_name(alvo.name + ".tmp")
    tmp.write_bytes(b)
    if tmp.stat().st_size != len(b):
        parar("o temporário não tem o tamanho esperado")
    os.replace(tmp, alvo)
    print("gravada:", alvo)
    return 0


if __name__ == "__main__":
    sys.exit(main())
