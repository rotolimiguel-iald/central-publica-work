# -*- coding: utf-8 -*-
"""trocas_dos_novos_v419_r7.py -- (gerencia c1, 21/12/2026, 00h5x; by hand) the independent reading of 20/12 (six readers, read only,
each finding checked against the Lean type) confirmed that some sentences of the new modules said more than their types. The table makes
each sentence say what the type says, and adds one lemma that states in the kernel what a statement says as typed:
  ConexaoKMSGKLS  (code) `gapEspectralPolinomial_iff`: the statement is the positivity of the gap (`n` does not enter; `p` need not be a
                  polynomial); (header) the title without KMS/GKLS, which is a reading [ONTO], since no KMS state nor GKLS semigroup is
                  typed; the eigenvalues are 0 only if there is a Name and −β_TGL only if some word is not a Name; the gap is β_TGL by
                  definition; the selector has the same form as the kernel's, with no term linking the two; (docstrings) the same;
  MapaDeBloqueios (header, docstring) the mark `resolvivel` is set in the list, `contagemBloqueios` counts the marks, and what holds them
                  is `o_mapa_em_teorema`; the KMS/GKLS label is [ONTO]; (code) the string of the entry of the Hessian;
  ADagonalDosNegativos (header) the non convexity is the calculus step [KNOWN], outside the type;
  OTriploEspectralDoPar (header, docstrings) the faithful state is diagonal, h = diag(h0, h1), with no trace condition; the non diagonal
                  case is [KNOWN] and not typed;
  NCompleto       (header, docstring) everything is conditional on the round `M : DecisorCompleto`, which exists iff `AFronteira`;
  PombosPHP       (header, docstring) the typed family carries the diagonal and is not Haken's pigeonhole (`phpVerdadeira`);
  LoopBound       (docstring) the clock bound asks fuel of at most the length of the encoded input (`hn`);
  APrimitivaNaFita, AMorteNoPocoComoSinal (header, docstrings) the death zeroes the cost exactly where the minimum over the two faces
                  zeroes; reading it as Legendre is [ONTO].
Old texts of comments are counted in the clean forms (limpas\\, the output of the last assembly, after the rules and the older changes);
for a module whose header the table writes, the old text must not be in that header. Code changes must occur exactly once at the start of
a line of the frozen source, as the assembler asks. Old entries stay byte-identical. The table is backed up by bytes and written by a
temporary file, read back and compared. Importing this file writes nothing (testar_gap_iff_v419.py imports CODIGO).
usage: python -B -I -X utf8 trocas_dos_novos_v419_r7.py [--seco]"""
import datetime
import json
import os
import re
import sys

V = os.path.dirname(os.path.abspath(__file__))
TAB = os.path.join(V, "trocas_v419.json")
LIMPAS = os.path.join(V, "limpas")
CONGELADO = "congelado_prs_20261220_222517"
POR_QUE_GAP = ("o enunciado `gapEspectralPolinomial`, como tipado, e' a positividade do gap: `n` nao entra e `p` nao precisa ser "
               "polinomio; o lema diz isso no kernel, para que o nome nao diga mais que o tipo. Compilado a' parte contra a caixa antes "
               "da tabela (testar_gap_iff_v419.py)")
POR_QUE_MAPA = ("a cadeia de texto da entrada da Hessiana dizia que a nao convexidade esta' em teorema; o teorema e' a Hessiana nao "
                "semidefinida, e a nao convexidade e' o passo de calculo [KNOWN]. Nenhum teorema do modulo le a cadeia (contagemBloqueios "
                "so' le a marca `resolvivel`)")
CODIGO = {
    "Fronteira418.QWEN.ConexaoKMSGKLS": [
        ["    _ = β_TGL c := one_div_one_div _",
         "    _ = β_TGL c := one_div_one_div _\n"
         "\n"
         "/-- Como tipado, o enunciado `gapEspectralPolinomial` é só a positividade do gap: `n` não entra, e `p`\n"
         "não precisa ser polinômio. -/\n"
         "theorem gapEspectralPolinomial_iff (c : TGLExt.TGLCoupling) (n : ℕ) :\n"
         "    gapEspectralPolinomial c n ↔ 0 < gapEspectral c := by\n"
         "  constructor\n"
         "  · rintro ⟨p, hp, h⟩\n"
         "    exact lt_of_lt_of_le (one_div_pos.mpr (by exact_mod_cast hp)) h\n"
         "  · intro _\n"
         "    exact gapEspectralPolinomial_vale c n",
         POR_QUE_GAP],
    ],
    "Fronteira418.QWEN.MapaDeBloqueios": [
        ['    oQueFalta := "nada: a não convexidade está em teorema",',
         '    oQueFalta := "nada: a Hessiana não semidefinida está em teorema; a não convexidade é o passo de cálculo [KNOWN]",',
         POR_QUE_MAPA],
    ],
}
# comments: module -> [[old text (flexible whitespace), new text, how many times]]
TROCAS = {
    "Fronteira418.QWEN.ConexaoKMSGKLS": [
        ["O gap espectral do gerador da TGL: `β_TGL` (autovalores `0` e `−β_TGL`).",
         "O gap espectral do gerador da TGL, definido como `β_TGL` (os autovalores do gerador são `0`, só se há\nNome, e `−β_TGL`, só "
         "se há palavra que não é Nome).", 1],
        ["O enunciado: o gap é pelo menos `1/p(n)` para algum `p` com `p(n) > 0`; sem a positividade, `p = 0` daria `1/0 = 0` no Lean, e o "
         "enunciado não diria nada.",
         "O enunciado: o gap é pelo menos `1/p(n)` para algum `p` com `p(n) > 0`; sem a positividade, `p = 0` daria `1/0 = 0` no Lean, e o "
         "enunciado não diria nada. Como tipado, `n` não entra e `p` não precisa ser polinômio: o enunciado é a\npositividade do gap "
         "(`gapEspectralPolinomial_iff`).", 1],
        ["A seletora da fórmula: `A_C = −H`, o A_C do kernel na base computacional.",
         "A seletora da fórmula: `A_C = −H`, na mesma forma que o A_C do kernel, escrita na base\ncomputacional; nenhum termo liga as "
         "duas.", 1],
    ],
    "Fronteira418.QWEN.MapaDeBloqueios": [
        ["Contagem: seis bloqueios fechados em teorema, um [OPEN].",
         "Contagem das marcas: seis entradas marcadas como fechadas, uma [OPEN]. A marca `resolvivel` é posta\nna lista; o que a "
         "sustenta são os enunciados de `o_mapa_em_teorema`.", 1],
    ],
    "OTriploEspectralDoPar": [
        ["O dígito Ω = ρ^{1/2} do estado fiel ρ = e^{−h}.",
         "O dígito Ω = ρ^{1/2} do estado fiel diagonal ρ = e^{−h}, h = diag(h₀, h₁).", 1],
        ["Para todo estado fiel ρ = e^{−h}, com o dígito Ω = ρ^{1/2}:",
         "Para todo estado fiel diagonal ρ = e^{−h} (h = diag(h₀, h₁) real, sem exigir traço 1), com o\n    dígito Ω = ρ^{1/2}:", 1],
    ],
    "Fronteira418.NCompleto": [
        ["# O produtor polinomial completo da testemunha",
         "# O produtor polinomial da testemunha, dada a rodada", 1],
        ["a fórmula residual é descartada e os bits acumulados são invertidos.",
         "a fórmula residual é descartada e os bits acumulados são invertidos. Tudo aqui é condicional à\nmáquina da rodada, "
         "`M : DecisorCompleto`, que existe se e somente se vale `AFronteira`\n(`a_fronteira_equivale_a_rodada`): não há produtor "
         "incondicional, e `AFronteira` segue [OPEN].", 1],
        ["O laço inteiro já é uma máquina polinomial sobre o pacote da fórmula.",
         "Dada a rodada `M`, o laço inteiro é uma máquina polinomial sobre o pacote da fórmula.", 1],
    ],
    "Fronteira418.PombosPHP": [
        ["# A família PHP completa, pelo produto finito",
         "# A família tipada dos pombos, com a diagonal, pelo produto finito", 1],
        ["A fórmula contém um bloco positivo por pombo e os pares negativos ordenados dentro de cada buraco.",
         "A fórmula contém um bloco positivo por pombo e os pares negativos ordenados dentro de cada buraco,\ninclusive o par diagonal "
         "de cada variável consigo mesma: com a diagonal, a família não é a casa dos\npombos de Haken, que está tipada à parte "
         "(`phpVerdadeira`).", 1],
        ["A fórmula PHP: blocos positivos e todos os pares negativos dentro de cada buraco.",
         "A família tipada: blocos positivos e todos os pares negativos dentro de cada buraco,\ninclusive o par diagonal de cada "
         "variável consigo mesma; não é a casa dos pombos de Haken\n(`phpVerdadeira`).", 1],
    ],
    "Fronteira418.LoopBound": [
        ["O relógio do laço é limitado por um polinômio fixo na entrada inicial.",
         "Com combustível de no máximo o comprimento da entrada codificada (`hn`), o relógio do laço é limitado\npor um polinômio fixo "
         "na entrada inicial.", 1],
    ],
    "APrimitivaNaFita": [
        ["2. ★ `a_morte_e_o_legendre_da_letra` (do 68): aplicar a primitiva a uma letra é a morte, a eliminação pelo mínimo das duas "
         "faces.",
         "2. ★ `a_morte_e_o_legendre_da_letra` (do 68): a morte de uma letra zera o custo exatamente onde zera o\n   mínimo do custo "
         "nas duas faces da letra; ler essa eliminação pelo mínimo como Legendre é leitura [ONTO].", 1],
        ["★ A primitiva aplicada à letra é a morte: eliminação pelo mínimo das faces.",
         "★ A morte da letra zera o custo exatamente onde zera o mínimo do custo nas duas faces (a eliminação\npelo mínimo; ler isso "
         "como Legendre é leitura [ONTO]).", 1],
    ],
    "AMorteNoPocoComoSinal": [
        ["★ **O CUSTO MORTO É O MÍNIMO NA LETRA** (a eliminação da variável por mínimo, a operação da transformada de Legendre–Fenchel e "
         "do dual de Lagrange, aqui na versão booleana).",
         "★ **O CUSTO MORTO ZERA ONDE ZERA O MÍNIMO NA LETRA**: o custo depois da morte é zero se e só se o\nmínimo do custo nas duas "
         "faces da letra é zero (a eliminação da variável por mínimo; lê-la como a transformada\nde Legendre–Fenchel e o dual de "
         "Lagrange, aqui na versão booleana, é leitura [ONTO]).", 1],
    ],
}
# the headers the table writes: module -> [(old text, new text)], each old text exactly once in the header of the table
CABS = {
    "Fronteira418.QWEN.ConexaoKMSGKLS": [
        ("# Conexão KMS/GKLS: o gerador da TGL na fórmula",
         "# O gerador da TGL na fórmula (a leitura KMS/GKLS é [ONTO])"),
        ("(`G(v − Pv) = −β_TGL (v − Pv)`): os autovalores são `0` e `−β_TGL`. O gap é `β_TGL = betatgl`, o mesmo\n"
         "  em toda fórmula e em todo `n`: não é exponencialmente pequeno.",
         "(`G(v − Pv) = −β_TGL (v − Pv)`): os autovalores são `0`, só se há Nome, e `−β_TGL`, só se há palavra que\n"
         "  não é Nome. O gap `gapEspectral` é, por definição, `β_TGL = betatgl`, o mesmo em toda fórmula e em todo\n"
         "  `n`: não é exponencialmente pequeno."),
        ("* `gapEspectralPolinomial_vale`: o enunciado `gap ≥ 1/p(n)`, com `p(n) > 0`, vale, com `p` constante.",
         "* `gapEspectralPolinomial_vale`: o enunciado `gap ≥ 1/p(n)`, com `p(n) > 0`, vale, com `p` constante;\n"
         "  `gapEspectralPolinomial_iff`: como tipado, o enunciado é só a positividade do gap (`n` não entra, e `p`\n"
         "  não precisa ser polinômio)."),
        ("(`seletoraDaFormula`, o `MinimoFuncionalDeEnergia.seletora`\n  do kernel na base computacional)",
         "(`seletoraDaFormula`, na mesma forma que o `MinimoFuncionalDeEnergia.seletora`\n  do kernel, escrita na base computacional; "
         "nenhum termo liga as duas)"),
        ("Sem sorry, sem axioma novo.",
         "Nenhum estado KMS nem semigrupo GKLS está tipado neste módulo: ler `G` como gerador dessas dinâmicas, e o\n"
         "nome do módulo, é leitura [ONTO].\n\nSem sorry, sem axioma novo."),
    ],
    "Fronteira418.QWEN.MapaDeBloqueios": [
        ("Cada bloqueio está tipado: seis são teorema ou parede em teorema, e um fica [OPEN], que é `AFronteira`.",
         "Cada bloqueio está tipado: seis têm o seu enunciado em teorema (teorema ou parede), e um fica [OPEN],\n"
         "que é `AFronteira`. A marca `resolvivel` de cada entrada é posta na lista; `contagemBloqueios` conta as\n"
         "marcas, e o que as sustenta são os enunciados de `o_mapa_em_teorema`."),
        ("| 7 | Gap espectral (KMS/GKLS) | o gap é `betatgl`;",
         "| 7 | Gap espectral (a leitura KMS/GKLS é [ONTO]) | o gap é `betatgl`, por definição;"),
    ],
    "Fronteira418.QWEN.ADagonalDosNegativos": [
        ("quadrática em `(1, −1)` vale `−2`. A Lagrangiana não é convexa nos negativos.",
         "quadrática em `(1, −1)` vale `−2`. Que a extensão, por isso, não seja convexa nos negativos é o passo\n"
         "  de cálculo [KNOWN], fora do tipo."),
    ],
    "OTriploEspectralDoPar": [
        ("* AS TRÊS LEITURAS SÃO UMA (`as_tres_leituras_sao_uma`): para todo estado fiel ρ = e^{−h} (Ω = ρ^{1/2} = `digito h`):",
         "* AS TRÊS LEITURAS SÃO UMA (`as_tres_leituras_sao_uma`): para todo estado fiel diagonal ρ = e^{−h}, com\n"
         "  h = diag(h₀, h₁) real e sem exigir traço 1 (Ω = ρ^{1/2} = `digito h`; o caso não diagonal, por conjugação\n"
         "  unitária, é [KNOWN] e não está tipado):"),
    ],
}
NOTA = ("21/12/2026, 00h5x, gerencia c1 (trocas_dos_novos_v419_r7.py): a leitura independente de 20/12 confirmou frases dos modulos novos "
        "maiores que os tipos (o gap como polinomial, os autovalores, KMS/GKLS, a seletora, a contagem do mapa, a convexidade, o estado "
        "fiel diagonal, o produtor condicional a' rodada, a familia dos pombos com a diagonal, o combustivel do relogio, a morte e o "
        "minimo). Cada frase passa a dizer o que o tipo diz; o lema `gapEspectralPolinomial_iff` diz no kernel o que o enunciado diz, "
        "compilado a' parte contra a caixa antes da tabela.")


def flex(s):
    return re.compile(r"\s+".join(re.escape(w) for w in s.split()))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    assert sorted(d for d in os.listdir(V) if d.startswith("congelado_prs_") and os.path.isfile(os.path.join(V, d, "MANIFESTO_PRS.json")))[-1] \
        == CONGELADO, "the code changes below were written by reading this snapshot"
    tab_bytes = open(TAB, "rb").read()
    T = json.loads(tab_bytes)
    antes = json.loads(tab_bytes)
    acresc = 0
    # (1) code: in the frozen source, exactly once at the start of a line
    for mod, lst in CODIGO.items():
        src = open(os.path.join(V, CONGELADO, "pr11", "TGLExt", *mod.split(".")) + ".lean", "rb").read().decode("utf-8")
        for de, para, porque in lst:
            c = len(re.findall(r"(?m)^" + re.escape(de), src))
            assert c == 1, ("a code change must apply exactly once at the start of a line", mod, de, c)
            atual = T["codigo"].setdefault(mod, [])
            if any(x[0] == de and x[1] == para for x in atual):
                print("ja na tabela (codigo):", mod, de.strip()[:50])
                continue
            assert all(x[0] != de for x in atual), ("the same code line with another replacement", de)
            atual.append([de, para, porque])
            acresc += 1
            print("%-38s + codigo: «%s» (%d linhas novas)" % (mod, de.strip()[:60], para.count("\n")))
    # (2) the headers the table writes
    for mod, lst in CABS.items():
        cab = T["cabecalhos"][mod]
        for de, para in lst:
            if para in cab and de not in cab:
                print("ja no cabecalho:", mod, de[:40])
                continue
            assert cab.count(de) == 1, ("the header must carry the old text once", mod, de[:60], cab.count(de))
            cab = cab.replace(de, para)
            acresc += 1
            print("%-38s cabecalho: «%s»" % (mod, de.replace("\n", " ")[:70]))
        T["cabecalhos"][mod] = cab
    # (3) comments: counted in the clean form; not inside a header the table writes
    for mod, lst in TROCAS.items():
        limpa = open(os.path.join(LIMPAS, "TGLExt", *mod.split(".")) + ".lean", "rb").read().decode("utf-8")
        for de, para, vezes in lst:
            c = len(flex(de).findall(limpa))
            assert c == vezes, ("old text must occur the stated number of times in the clean form", mod, de[:60], c)
            if mod in T["cabecalhos"]:
                assert not flex(de).search(T["cabecalhos"][mod]) and not flex(de).search(antes["cabecalhos"][mod]), \
                    ("the old text is inside the header the table writes", mod, de[:60])
            atual = T["trocas"].setdefault(mod, [])
            if [de, para, vezes] in atual:
                print("ja na tabela:", mod, de[:50])
                continue
            assert all(x[0] != de for x in atual), ("the same old text with another replacement", mod, de[:60])
            atual.append([de, para, vezes])
            acresc += 1
            print("%-38s + troca: «%s»" % (mod, de[:70]))
    T["nota_ao_lado_7"] = NOTA
    for velho, valor in antes.items():
        if velho in ("trocas", "codigo"):
            for m, v in valor.items():
                assert T[velho][m][:len(v)] == v, ("an old entry changed", velho, m)
        elif velho == "cabecalhos":
            for m, v in valor.items():
                assert m in CABS or T[velho][m] == v, ("an old header changed", m)
        else:
            assert json.dumps(T[velho], ensure_ascii=False, sort_keys=True) == json.dumps(valor, ensure_ascii=False, sort_keys=True), \
                ("an old entry changed", velho)
    txt_novo = json.dumps({"c": CODIGO, "t": TROCAS, "h": CABS}, ensure_ascii=False)
    assert not re.search(r"0[.,]0120313", txt_novo), "beta literal"
    assert not re.search(r"«|»", json.dumps({"t": TROCAS, "h": CABS}, ensure_ascii=False)), "guillemets are only for the operator's words"
    out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
    print("tabela: %d -> %d bytes | mudancas %d" % (len(tab_bytes), len(out), acresc))
    if "--seco" in sys.argv or not acresc:
        return 0
    bak = TAB + ".bak_%s_antes_das_trocas_r7" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    open(bak, "wb").write(tab_bytes)
    assert open(bak, "rb").read() == tab_bytes
    tmp = TAB + ".tmp"
    open(tmp, "wb").write(out)
    assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(tab_bytes)
    os.replace(tmp, TAB)
    print("gravado", TAB, "| backup", os.path.basename(bak))
    return 0


if __name__ == "__main__":
    sys.exit(main())
