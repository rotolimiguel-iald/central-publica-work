# -*- coding: utf-8 -*-
"""trocas_dos_novos_v419.py -- (gerencia c1, 20/12/2026, night) adds to trocas_v419.json the entries of the 31 modules that entered with the
second freeze (PR 11 at 70ef7f94, the Kimi and Qwen rounds of 20-21/12; PR 14 at 45d74bc2, the spectral triple of the pair).
Written by reading every paragraph the gate of montar_prs_v419.py refused (PARAGRAFOS_REPROVADOS_v419_r2.txt). Only comments change.
  * cabecalhos: the first /-! block of 8 modules, computed HERE from the frozen source by explicit replacements, each one counted (exactly once);
    what goes is the process (who wrote which version, dates, the thread, what an earlier version had), what stays is the mathematics,
    the statutes, the limits and the names of the declarations; the author's words become «Leitura [ONTO]:», his definition «definição»;
  * trocas: four comments outside the headers (the same kind of change);
  * isentos: in 7 modules of the loop of the sense, «rodada» is a mathematical object (one pass of the machine between two restarts),
    exactly as the isencoes of AMaquinaDasMortesNaFita and NegativosComparacao already in the table.
The table is written by a temporary file, read back and compared; the previous entries must stay byte-identical as JSON values.
usage: python -B -I -X utf8 trocas_dos_novos_v419.py [--seco]"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
V = os.path.dirname(os.path.abspath(__file__))
TAB = os.path.join(V, "trocas_v419.json")
CONG = sorted(d for d in os.listdir(V) if d.startswith("congelado_prs_") and os.path.isfile(os.path.join(V, d, "MANIFESTO_PRS.json")))[-1]
assert CONG == "congelado_prs_20261220_212630", ("the table below was written by reading this snapshot", CONG)
FONTE = {
    "OTriploEspectralDoPar": ("pr14", "TGLExt/OTriploEspectralDoPar.lean"),
    "Fronteira418.QWEN.ConstantesTGL": ("pr11", "TGLExt/Fronteira418/QWEN/ConstantesTGL.lean"),
    "Fronteira418.QWEN.TiposBase": ("pr11", "TGLExt/Fronteira418/QWEN/TiposBase.lean"),
    "Fronteira418.QWEN.ALagrangianaDaTGL": ("pr11", "TGLExt/Fronteira418/QWEN/ALagrangianaDaTGL.lean"),
    "Fronteira418.QWEN.ADagonalDosNegativos": ("pr11", "TGLExt/Fronteira418/QWEN/ADagonalDosNegativos.lean"),
    "Fronteira418.QWEN.ConexaoKMSGKLS": ("pr11", "TGLExt/Fronteira418/QWEN/ConexaoKMSGKLS.lean"),
    "Fronteira418.QWEN.PombosFechamento": ("pr11", "TGLExt/Fronteira418/QWEN/PombosFechamento.lean"),
    "Fronteira418.QWEN.MapaDeBloqueios": ("pr11", "TGLExt/Fronteira418/QWEN/MapaDeBloqueios.lean"),
}

# module -> [(old, new)]; white space in `old` matches any white space; each must occur exactly once in the header
CAB = {
    "OTriploEspectralDoPar": [
        ("[TGLExt — CANDIDATO de 20/12/2026, thread «Tipar o triplo espectral da TGL»; só Mathlib; fora do selo até o operador selar.]",
         "[TGLExt; só Mathlib.]"),
        ("O operador (20/12/2026): «Matemática = módulo do dígito», lida como as três leituras ao mesmo tempo — |1| = 1 (o invariante), "
         "«1 gera o módulo» (o dígito como gerador), «o módulo como operação» — e «é a leitura dos três ao mesmo tempo: o triplo espectral». "
         "A pergunta que voltou de fora: «Qual é o H?», qual a KO-dimensão, e se o módulo força o √e de betatgl = α·√e. "
         "Pergunta dele no mesmo fio: «Betatgl seria a identidade dos números imaginários? No acoplamento da lagrangiana ele é a "
         "inversão do sinal que gera a projeção».",
         "Leitura [ONTO]: Matemática = módulo do dígito, lida como as três leituras ao mesmo tempo — |1| = 1 (o invariante),\n"
         "1 gera o módulo (o dígito como gerador), o módulo como operação — e é a leitura dos três ao mesmo tempo: o triplo\n"
         "espectral. As perguntas: qual é o H, qual a KO-dimensão, se o módulo força o √e de betatgl = α·√e, e se betatgl é a\n"
         "identidade dos números imaginários, a inversão do sinal que, no acoplamento da Lagrangiana, gera a projeção."),
        ("O kernel já tinha os NOMES do triplo (v403, 27/10/2026, palavras dele: «é o triplo espectral do contorno verdadeiro»):",
         "O kernel tem os NOMES do triplo (Leitura [ONTO]: é o triplo espectral do contorno verdadeiro):"),
        ("Nenhum dos três é um triplo de Connes: o kernel não tinha o tipo (`MontagemDasGamas` diz «O kernel nao tem o tipo tripla espectral»).",
         "Nenhum dos três é um triplo de Connes, e `MontagemDasGamas` não tem o tipo do triplo espectral."),
        ("(o «meio-nat» do operador, ln √e = ½,", "(o meio-nat, ln √e = ½,"),
        ("Validade no kernel não é creditação; o gate não se move.", "Validade no kernel não é creditação; este módulo não muda o gate."),
    ],
    "Fronteira418.QWEN.ConstantesTGL": [
        ("# Constantes da TGL (QWEN, 20/12/2026), ligadas ao kernel", "# Constantes da TGL, ligadas ao kernel"),
        ("No original do Qwen, `β_TGL` era `sorry ≈ 0.012031` com dois axiomas (`β_TGL_pos`, `β_TGL_lt_one`). Aqui o acoplamento é o do kernel: "
         "`betatgl` lido do `TGLCoupling` em runtime (nada hardcoded), e `β_TGL` é o mesmo número com o nome do Qwen. Os dois axiomas viram "
         "teoremas (`beta_pos`, `beta_lt_one` do acoplamento), e no",
         "O acoplamento é o do kernel: `betatgl` lido do `TGLCoupling` em runtime (nada hardcoded), e `β_TGL` é o mesmo\n"
         "número com outro nome. As cotas `β_TGL_pos` e `β_TGL_lt_one` são teoremas (`beta_pos`, `beta_lt_one` do acoplamento), e no"),
        ("A `ConjecturaCotaPolinomial` do original tinha um `sorry` no lugar da condição de otimalidade; ela está escrita com as condições KKT",
         "A `ConjecturaCotaPolinomial` está escrita com as condições KKT"),
    ],
    "Fronteira418.QWEN.TiposBase": [
        ("# Tipos base da Lagrangiana (QWEN, 20/12/2026), ligados ao kernel", "# Tipos base da Lagrangiana, ligados ao kernel"),
        ("O `TiposBase.lean` do Qwen chegou vazio; este módulo o reconstrói pelo README dele, com a integração no kernel: o literal,",
         "Os tipos base, integrados no kernel: o literal,"),
    ],
    "Fronteira418.QWEN.ALagrangianaDaTGL": [
        ("# A Lagrangiana da TGL para SAT (QWEN, 20/12/2026), ligada à fórmula e à fita", "# A Lagrangiana da TGL para SAT, ligada à fórmula e à fita"),
        ("Reescrita do `ALagrangianaDaTGL.lean` do Qwen com a integração no kernel. Correções de base: "
         "* no original, a fórmula `φ` e as cláusulas `clauses : Fin m → Clause n` eram variáveis independentes, e então nenhum enunciado "
         "ligava a Lagrangiana a `decideSAT φ`; aqui as cláusulas são as de `φ` (`φ.get j`, `m = φ.length`); "
         "* `λ` é palavra reservada do Lean 4: os multiplicadores chamam-se `μ`; "
         "* `β_TGL` é o `betatgl` do acoplamento (`ConstantesTGL`), não um `sorry` com axiomas.",
         "A Lagrangiana integrada no kernel:\n\n"
         "* as cláusulas são as de `φ` (`φ.get j`, `m = φ.length`), e assim todo enunciado sobre a Lagrangiana fala\n"
         "  de `decideSAT φ`;\n"
         "* os multiplicadores chamam-se `μ` (`λ` é palavra reservada do Lean 4);\n"
         "* `β_TGL` é o `betatgl` do acoplamento (`ConstantesTGL`)."),
        ("* `convergenciaDoDual c φ` [o enunciado do Qwen, provado]:", "* `convergenciaDoDual c φ`:"),
        ("`ponteComDecideSAT_enunciado_original_falha`: o enunciado do Qwen (cota polinomial de `Σ μ` nos pares KKT ↔ Nome) é falso",
         "`ponteComDecideSAT_enunciado_original_falha`: o enunciado «cota polinomial de `Σ μ` nos pares\n  KKT ↔ Nome» é falso"),
        ("## A Lagrangiana como escrita (definição do operador, 20/12) "
         "O operador: «Lagrangiana = processo de escrita; porque conjuga o verbo lendo o nome da palavra», «a escrita em prazo polinomial "
         "na fita», «não existe máquina sem leitor».",
         "## A Lagrangiana como escrita (definição)\n\n"
         "Leitura [ONTO]: Lagrangiana = processo de escrita; porque conjuga o verbo lendo o nome da palavra; a escrita\n"
         "em prazo polinomial na fita; não existe máquina sem leitor."),
    ],
    "Fronteira418.QWEN.ADagonalDosNegativos": [
        ("# A Hessiana nos negativos (QWEN, 20/12/2026)", "# A Hessiana nos negativos"),
        ("No original do Qwen, `HessianaNegativa` definida por sorry e `diagonalNegativos_naoNegativa` com sorry; o módulo importava só os "
         "tipos e não podia falar da Lagrangiana. Aqui a Hessiana é a da extensão multilinear da",
         "A Hessiana é a da extensão multilinear da"),
        ("`diagonalNegativos_naoNegativa`, o enunciado do Qwen, provado;", "`diagonalNegativos_naoNegativa`;"),
        ("O nome do arquivo é o do Qwen (`ADagonal`); o par diagonal `(u, u)` dos negativos do Kimi está em "
         "`PombosNaFita418.ADiagonalDosNegativos` e em `QWEN.PombosFechamento`.",
         "O par diagonal `(u, u)` dos negativos está em `PombosNaFita418.ADiagonalDosNegativos` e em\n`QWEN.PombosFechamento`."),
    ],
    "Fronteira418.QWEN.ConexaoKMSGKLS": [
        ("# Conexão KMS/GKLS (QWEN, 20/12/2026): o gerador da TGL na fórmula", "# Conexão KMS/GKLS: o gerador da TGL na fórmula"),
        ("Reescrita do `ConexaoKMSGKLS.lean` do Qwen. Correções de tipo: o espaço de Hilbert é o das funções das `2ⁿ` atribuições em `ℂ` "
         "(no original, `Fin (2^n) → ℂ` com `x = y` entre tipos diferentes), e o hamiltoniano é diagonal, com energia `Σⱼ cⱼ(x)`. "
         "O `gapEspectral` do original, definido por sorry, é aqui o gap do gerador da TGL na fórmula,",
         "O espaço de Hilbert é o das funções das `2ⁿ` atribuições em `ℂ`, e o hamiltoniano é diagonal, com energia\n"
         "`Σⱼ cⱼ(x)`. O `gapEspectral` é o gap do gerador da TGL na fórmula,"),
        ("* `gapEspectralPolinomial_vale`: o enunciado do Qwen (`gap ≥ 1/p(n)`) vale, com `p` constante.",
         "* `gapEspectralPolinomial_vale`: o enunciado `gap ≥ 1/p(n)` vale, com `p` constante."),
        ("## O sinal negativo do acoplamento (20/12, pergunta do operador) Na `lagrangiana` do Qwen o acoplamento não age:",
         "## O sinal negativo do acoplamento\n\nNa `lagrangiana` o acoplamento não age:"),
        ("O enunciado vazio `gapPolinomial_implica_P_NP : … → True` do original não foi trazido. Sem sorry, sem axioma novo.",
         "Sem sorry, sem axioma novo."),
    ],
    "Fronteira418.QWEN.PombosFechamento": [
        ("# A casa dos pombos verdadeira (QWEN, 20/12/2026), ligada à família do Kimi", "# A casa dos pombos verdadeira, ligada à família `phpCNF`"),
        ("O `PombosFechamento.lean` do Qwen tinha `PHP_formula` definida por sorry, `PHP_insatisfativel` com sorry, o axioma "
         "`PHP_resolucao_exponencial : True`, o enunciado vazio `lagrangiana_implica_prova_PHP` (`∃ q, True`) e `fechamentoCuttingPlanes` "
         "definido por sorry. Aqui a fórmula é construída com as peças do Kimi (`blocoPHP`, `parNegativoPHP`, `compPHP`, `varPHP` de "
         "`Fronteira418.PombosPHP`), sem o par diagonal `(u, u)`:",
         "A fórmula é construída com as peças de `Fronteira418.PombosPHP` (`blocoPHP`, `parNegativoPHP`, `compPHP`,\n"
         "`varPHP`), sem o par diagonal `(u, u)`:"),
        ("`PHP_formula n = phpVerdadeira (n + 1) n` (o nome do Qwen).", "`PHP_formula n = phpVerdadeira (n + 1) n`."),
        ("a verdadeira tem Nome e a família `phpCNF` do Kimi não", "a verdadeira tem Nome e a família `phpCNF` não"),
        ("O que não foi trazido, por não ter conteúdo: o axioma `PHP_resolucao_exponencial : True` e os dois enunciados vazios. A cota de Haken",
         "A cota de Haken"),
    ],
    "Fronteira418.QWEN.MapaDeBloqueios": [
        ("# Mapa de Bloqueios (QWEN, 20/12/2026), refeito com os teoremas", "# Mapa de Bloqueios, com os teoremas"),
        ("O `MapaDeBloqueios.lean` do Qwen listava seis bloqueios em texto, cinco «irresolvíveis». Depois da integração no kernel, cada "
         "bloqueio foi tipado: seis viraram teorema ou parede em teorema, e um ficou [OPEN], que é `AFronteira`. O mapa abaixo guarda os "
         "mesmos campos do original e acrescenta o nome do teorema que fecha a entrada; `o_mapa_em_teorema` junta os enunciados num termo "
         "só, para que o mapa não seja só texto.",
         "Cada bloqueio está tipado: seis são teorema ou parede em teorema, e um fica [OPEN], que é `AFronteira`.\n"
         "O mapa abaixo dá, para cada entrada, o nome do teorema que a fecha; `o_mapa_em_teorema` junta os\n"
         "enunciados num termo só, para que o mapa não seja só texto."),
        ("| # | Bloqueio do Qwen | Estado | Teorema |", "| # | Bloqueio | Estado | Teorema |"),
    ],
}
TROCAS_NOVAS = {
    "OTriploEspectralDoPar": [["Operador autoadjunto no produto de H4.", "Um operador autoadjunto no produto de H4.", 1]],
    "Fronteira418.QWEN.ALagrangianaDaTGL": [["A Lagrangiana como escrita (definição do operador):", "A Lagrangiana como escrita (definição):", 1]],
    "Fronteira418.QWEN.PombosFechamento": [["na família `phpCNF` do Kimi", "na família `phpCNF`", 2],
                                          ["a família do Kimi não tem", "a família `phpCNF` não tem", 1]],
}
ISENTOS_NOVOS = {
    "Fronteira418.RodadaDoSentido": "a rodada do laço do sentido (uma passada da máquina entre dois reinícios)",
    "Fronteira418.ColetaDoSentido": "a rodada do laço do sentido (a consulta seguida da coleta condicional)",
    "Fronteira418.ColetaOnTape": "a rodada concreta do laço, na fita",
    "Fronteira418.LoopEmbed": "a rodada imersa no controlador do laço",
    "Fronteira418.LoopMachine": "a rodada do controlador do laço (carga, execução e recarga)",
    "Fronteira418.LoopRun": "a rodada do laço (a primeira e os reinícios)",
    "Fronteira418.LoopBound": "a rodada do laço (cada uma acrescenta no máximo um bit)",
}


def flex(s):
    return re.compile(r"\s+".join(re.escape(w) for w in s.split()))


def primeiro_bloco(src):
    i = src.index("/-!")
    prof, j = 1, i + 3
    while prof:
        a, b = src.find("/-", j), src.find("-/", j)
        assert b >= 0, "unclosed header"
        if 0 <= a < b:
            prof, j = prof + 1, a + 2
        else:
            prof, j = prof - 1, b + 2
    return src[i:j]


tab_bytes = open(TAB, "rb").read()
T = json.loads(tab_bytes)
antes = json.dumps(T, ensure_ascii=False, sort_keys=True)
for chave in ("trocas", "cabecalhos", "isentos"):
    T.setdefault(chave, {})
novos_cab = {}
for mod, lst in CAB.items():
    pr, rel = FONTE[mod]
    src = open(os.path.join(V, CONG, pr, *rel.split("/")), "rb").read().decode("utf-8")
    cab = primeiro_bloco(src)
    for de, para in lst:
        cab, c = flex(de).subn(lambda m, para=para: para, cab)
        assert c == 1, ("header replacement must apply exactly once", mod, de[:80], c)
    assert mod not in T["cabecalhos"], ("already has a header", mod)
    novos_cab[mod] = cab
    print("%-42s cabecalho %5d -> %5d caracteres, %d trocas" % (mod, len(primeiro_bloco(src)), len(cab), len(lst)))
for mod, lst in TROCAS_NOVAS.items():
    assert mod not in T["trocas"], ("already has table changes", mod)
for mod in ISENTOS_NOVOS:
    assert mod not in T["isentos"], ("already exempt", mod)
T["cabecalhos"].update(novos_cab)
T["trocas"].update(TROCAS_NOVAS)
T["isentos"].update({m: {"palavras": ["rodada"], "porque": p} for m, p in ISENTOS_NOVOS.items()})
T["nota_ao_lado_2"] = ("20/12/2026, noite, gerencia c1: entradas dos 31 modulos do segundo congelamento (PR 11 em 70ef7f94, as rodadas do Kimi e do "
                       "Qwen de 20-21/12; PR 14 em 45d74bc2, o triplo espectral do par), lendo cada paragrafo reprovado (PARAGRAFOS_REPROVADOS_v419_r2.txt). "
                       "Oito cabecalhos calculados do original por trocas explicitas (trocas_dos_novos_v419.py): sai o processo (quem escreveu qual versao, "
                       "datas, a thread, o que uma versao anterior tinha, inclusive um literal de beta), fica a matematica, os estatutos, os limites e os "
                       "nomes das declaracoes; as palavras do autor viram Leitura [ONTO]. Quatro trocas fora dos cabecalhos. Sete isencoes de «rodada», "
                       "a passada do laco do sentido, no molde das de AMaquinaDasMortesNaFita e NegativosComparacao. O codigo nao muda: os nomes "
                       "`toda_clausula_da_verdadeira_esta_na_do_kimi`, `a_diagonal_esta_na_do_kimi` e a cadeia de texto do campo `equivalencia` do "
                       "mapa ficam como os autores os escreveram.")
for velho in json.loads(antes):
    assert json.dumps(T[velho] if velho not in ("trocas", "cabecalhos", "isentos") else {k: v for k, v in T[velho].items() if k in json.loads(antes)[velho]},
                      ensure_ascii=False, sort_keys=True) == json.dumps(json.loads(antes)[velho], ensure_ascii=False, sort_keys=True), ("an old entry changed", velho)
out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
print("tabela: %d -> %d bytes | cabecalhos +%d trocas +%d isentos +%d" % (len(tab_bytes), len(out), len(novos_cab), len(TROCAS_NOVAS), len(ISENTOS_NOVOS)))
if "--seco" in sys.argv:
    for mod, cab in novos_cab.items():
        print("\n===== %s\n%s" % (mod, cab))
    sys.exit(0)
tmp = TAB + ".tmp"
open(tmp, "wb").write(out)
assert json.loads(open(tmp, "rb").read()) == T and len(out) > len(tab_bytes)
os.replace(tmp, TAB)
print("gravado", TAB)
