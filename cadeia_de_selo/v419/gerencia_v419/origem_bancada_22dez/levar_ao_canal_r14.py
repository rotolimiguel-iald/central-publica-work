# -*- coding: utf-8 -*-
"""levar_ao_canal_r14.py -- (gerencia c1, 22/12/2026; by hand) takes the four draft stones of the benches of 22/12 to the manager's
channel of the v419 (gerencia_v419\\TGLExt\\...). Each channel file is the draft with (i) the line ends in LF (the drafts are CRLF and
the channel refuses CR) and (ii) the comment changes listed below, each one an exact replacement that must occur exactly once. No code
line changes: the script checks that the text outside the comments is the same. Refuses to overwrite, except with --regravar, and then
only a channel file whose code is the same (a change of comments). Writes by temporary file, verifies, replaces. Prints, for each file,
the bytes, the sha256 and the number of theorems.
usage: python -I -B -X utf8 levar_ao_canal_r14.py [--so-conferir | --regravar]"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
BD = r"C:\IALD\Central de Patentes\work\bancada_de_derivacao"
G = r"C:\IALD\Central de Patentes\work\cadeia_de_selo\v419\gerencia_v419"
B1 = os.path.join(BD, "20261222_a_placa_de_video_e_a_proxima_palavra")
B2 = os.path.join(BD, "20261222_o_nome_proprio_o_substrato_2d_e_a_paridade")
SO_CONFERIR = "--so-conferir" in sys.argv
REGRAVAR = "--regravar" in sys.argv

PLANO = [
    (os.path.join(B1, "OFluxoEOLindblad.lean"), "TGLExt/Fronteira418/OFluxoEOLindblad.lean", []),
    (os.path.join(B2, "AFormulaEAParidadeDoPar.lean"), "TGLExt/AFormulaEAParidadeDoPar.lean", []),
    (os.path.join(B2, "ONomeProprioEAPlacaAjustada.lean"), "TGLExt/ONomeProprioEAPlacaAjustada.lean", [
        # the name of the sealed module written whole (the gate of the comments exempts the full kernel name)
        ("é um espectro de `ADescidaPinada`\n   (`a_tabela_e_um_espectro`)",
         "é um espectro de `TGLExt.ADescidaPinada`\n   (`a_tabela_e_um_espectro`)"),
        ("é a paridade do cubo de `ADescidaPinada`, posta em",
         "é a paridade do cubo de `TGLExt.ADescidaPinada`, posta em"),
        # the theorem gives the existence of the board by counting; it does not give the machine that builds it
        ("O que NÃO está aqui: a placa existe por contagem; nenhuma máquina a constrói, e ela é uma por tamanho, não\n"
         "uma só para todos os tamanhos. O item 11 lê na fita a tabela sozinha, não a fórmula com a tabela; a linha de\n"
         "paridade escreve-se como cláusulas, com letras auxiliares, em `OLeitorDoNomeProprio`. As contagens dos\n"
         "itens 8 e 9 correm sobre as `2ⁿ` palavras: ler na fita a paridade delas, ou o Nome que a tabela deixou, segue\n"
         "sem termo. `AFronteira` segue [OPEN].",
         "O que NÃO está aqui: a placa existe por contagem, e o teorema não dá a máquina que a constrói; ela é uma por\n"
         "tamanho, não uma só para todos os tamanhos. O item 11 lê na fita a tabela sozinha, não a fórmula com a\n"
         "tabela; a linha de paridade escreve-se como cláusulas, com letras auxiliares, em `OLeitorDoNomeProprio`. As\n"
         "contagens dos itens 8 e 9 correm sobre as `2ⁿ` palavras: ler na fita a paridade delas, ou o Nome que a\n"
         "tabela deixou, segue sem termo. `AFronteira` segue [OPEN]."),
    ]),
    (os.path.join(B2, "OLeitorDoNomeProprio.lean"), "TGLExt/OLeitorDoNomeProprio.lean", [
        ("a de Tseitin 1968.]\n",
         "a de Tseitin 1968.]\n"
         "\n"
         "A redução do caso geral ao de posto até um pelas folhas está em\n"
         "`OProjetorNosNomes.o_posto_e_a_soma_das_folhas`, com `2ⁿ` casos. Aqui ela se faz sem percorrer as folhas,\n"
         "com `(n + 3)·4·(log₂|Φ| + 1)` fórmulas com tabela, na forma da placa fixa.\n"),
        ("literais. A placa existe por contagem: nenhuma máquina a constrói, e ela é uma por tamanho e por família.\n"
         "`AFronteira` segue [OPEN].",
         "literais. A placa existe por contagem, e o teorema não dá a máquina que a constrói; ela é uma por tamanho e\n"
         "por família. O reconhecedor `R` é uma função sobre as fórmulas tipadas, com a promessa contada nas letras\n"
         "da própria fórmula; a máquina dele na fita não está tipada. `AFronteira` segue [OPEN]."),
    ]),
]


def sem_comentarios(src):
    """the code outside block comments and line comments (strings are not expected to hold comment marks in these files)"""
    out, i, n = [], 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            j, depth = i + 2, 1
            while j < n and depth:
                if src.startswith("/-", j):
                    depth += 1
                    j += 2
                elif src.startswith("-/", j):
                    depth -= 1
                    j += 2
                else:
                    j += 1
            assert depth == 0
            i = j
            continue
        if src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        out.append(src[i])
        i += 1
    return re.sub(r"\s+", "", "".join(out))


def main():
    for fonte, rel, trocas in PLANO:
        b = open(fonte, "rb").read()
        t0 = b.decode("utf-8")
        t = t0.replace("\r\n", "\n")
        assert "\r" not in t, fonte
        base = t
        for de, para in trocas:
            assert t.count(de) == 1, ("the passage does not occur exactly once", os.path.basename(fonte), de[:60], t.count(de))
            t = t.replace(de, para)
        assert sem_comentarios(t) == sem_comentarios(base), ("the code changed", rel)
        assert t.endswith("\n")
        out = t.encode("utf-8")
        dst = os.path.join(G, *rel.split("/"))
        thms = re.findall(r"(?m)^(?:@\[[^\]\n]*\][ \t]*)?(?:theorem|lemma)\s+(\S+)", t)
        ja = open(dst, "rb").read() if os.path.exists(dst) else None
        estado = "novo" if ja is None else ("igual ao do canal" if ja == out else "DIFERE do canal")
        print("%s | rascunho %d B sha16 %s | canal %d B sha16 %s | %d trocas de comentario | %d teoremas | maior linha %d | %s" % (
            rel, len(b), hashlib.sha256(b).hexdigest()[:16], len(out), hashlib.sha256(out).hexdigest()[:16], len(trocas), len(thms),
            max(len(ln) for ln in t.split("\n")), estado))
        if SO_CONFERIR or ja == out:
            continue
        if ja is not None:
            assert REGRAVAR, ("refuses to overwrite without --regravar", dst)
            assert sem_comentarios(ja.decode("utf-8")) == sem_comentarios(t), ("the code of the channel file is another", dst)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst + ".tmp", "wb") as fh:
            fh.write(out)
        assert open(dst + ".tmp", "rb").read() == out
        os.replace(dst + ".tmp", dst)
        print("    gravado")
    print("so conferiu" if SO_CONFERIR else "feito")


if __name__ == "__main__":
    main()
