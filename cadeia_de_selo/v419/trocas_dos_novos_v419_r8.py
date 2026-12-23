# -*- coding: utf-8 -*-
"""trocas_dos_novos_v419_r8.py -- (gerencia c1, 21/12/2026, 02h4x; by hand) the second independent reading of 21/12 (seven readers and
seven adversarial checkers, read only; 96 findings kept, one refuted, ten new from the checkers) found sentences of the new modules that
still said more than their types. Where the sentence can be PROVED, the table proves it; where it cannot, the sentence says what the type
says. The CODE changes of this table:
  ConexaoKMSGKLS   three lemmas, so that the sentence on the eigenvalues of the generator is a theorem and not a comment:
                   `gerador_anula_so_os_nomes` (G w = 0 iff P w = w: the Names are exactly the kernel), `os_autovalores_do_gerador`
                   (an eigenvalue of a non zero vector is 0, and then there is a Name, or −β_TGL, and then some word is not a Name),
                   `a_base_e_autovetor` (each vector of the computational basis is an eigenvector: 0 on a Name, −β_TGL off it);
  MapaDeBloqueios  the string of the entry on the tape asks the machine that reads only the formula, in typographic quotes (the
                   angular quotes are for the operator's own words); the string of the pigeonhole entry: the exponential bound of
                   Haken for `PHP_formula` is [KNOWN] and is not typed in the kernel; the gap entry says «por definição»;
  AMorteNoPocoComoSinal  `o_custo_morto_e_o_minimo` -> `o_custo_morto_zera_onde_zera_o_minimo`: the type is “zero iff zero”, and the
                   values differ (φ = [[x0], [¬x0], [¬x0]], x0 = true: the dead cost is 2 and the minimum is 1), so the old name said
                   more than the type;
  APrimitivaNaFita the reading «transformada de Legendre» is derived where it is an equation: `legendreDaLetra f y`, the Legendre-Fenchel
                   conjugate of the cost of a letter on its two faces (true -> 1, false -> 0), and `o_minimo_e_menos_o_legendre_em_zero`
                   (min f(true) f(false) = −f*(0)); `a_morte_e_o_legendre_da_letra` becomes `a_morte_zera_onde_zera_o_legendre_em_zero`
                   (the dead cost is zero iff the conjugate at slope zero is zero), which is what the type can say.
Both names that change are new in v419 (not in the sealed kernel); nothing of the sealed kernel is renamed. Comment changes and the
headers of the table are read from entradas_r8_modulos.json (reviewed by the manager before this table runs), if present.
A code change applies to the frozen source after the EARLIER code changes of the same module, in order, as the assembler applies them:
its old text must occur exactly once at the start of a line of that text. Old entries stay byte-identical. The table is backed up by
bytes and written by a temporary file, read back and compared. Importing this file writes nothing (testar_lemas_r8_v419.py imports
CODIGO).
usage: python -B -I -X utf8 trocas_dos_novos_v419_r8.py [--seco]"""
import datetime
import json
import os
import re
import sys

V = os.path.dirname(os.path.abspath(__file__))
TAB = os.path.join(V, "trocas_v419.json")
LIMPAS = os.path.join(V, "limpas")
ENTRADAS = os.path.join(V, "entradas_r8_modulos.json")
CONGELADO = "congelado_prs_20261220_222517"
FONTE_PR = {"Fronteira418.QWEN.ConexaoKMSGKLS": "pr11", "Fronteira418.QWEN.MapaDeBloqueios": "pr11",
            "AMorteNoPocoComoSinal": "pr1", "APrimitivaNaFita": "pr1"}

POR_QUE_AUTOVALORES = ("a frase dos autovalores (0 so' se ha' Nome; −β_TGL so' se ha' palavra que nao e' Nome) estava so' em comentario; "
                       "os tres lemas a provam: o nucleo do gerador e' exatamente o dos Nomes, todo autovalor de vetor nao nulo e' 0 "
                       "(com Nome) ou −β_TGL (com palavra que nao e' Nome), e cada vetor da base e' autovetor. Compilados a' parte contra "
                       "a caixa antes da tabela (testar_lemas_r8_v419.py)")
POR_QUE_FITA = ("a cadeia da entrada da fita pede a maquina que le so' a formula (o enunciado de AFronteira) e passa as aspas angulares, "
                "que sao da fala do operador, a aspas tipograficas. Nenhum teorema le a cadeia")
POR_QUE_HAKEN = ("a cota exponencial de Haken (1985) e' da literatura [KNOWN] e vale para PHP_formula; a cadeia antiga punha [KNOWN] em "
                 "'nao esta' tipada'. Nenhum teorema le a cadeia")
POR_QUE_GAP = "o gap e' β_TGL por definicao (gapEspectral); nenhum teorema le a cadeia"
POR_QUE_CUSTO = ("nenhum termo de custo diz que o custo esta' em escrever o projetor: e' leitura [ONTO], como no cabecalho do modulo "
                 "(linha 7 do mapa) e na pagina; nenhum teorema le a cadeia (revisao da gerencia, 21/12, do que o redator dos modulos deixou "
                 "para a tabela de codigo)")
POR_QUE_MORTO = ("o tipo e' 'zero se e so' se zero', e os valores diferem (φ = [[x0], [¬x0], [¬x0]], x0 = true: custo morto 2, minimo 1); "
                 "o nome novo diz o que o tipo diz. O teorema e' novo na v419; nada do kernel selado muda de nome")
POR_QUE_LEGENDRE_DEF = ("deriva a leitura 'transformada de Legendre' onde ela e' equacao: o conjugado de Legendre-Fenchel do custo da letra "
                        "nas duas faces e, na inclinacao zero, menos o minimo das faces")
POR_QUE_LEGENDRE_TEO = ("o nome antigo dizia que a morte E' o Legendre da letra; o tipo dizia 'zero se e so' se zero' com o minimo. O "
                        "teorema passa a dizer, com o nome do que diz, que o custo morto zera onde zera o conjugado na inclinacao zero. "
                        "Novo na v419; nada do kernel selado muda de nome")

LEMAS_GERADOR = (
    "/-- ★ Os Nomes são exatamente o núcleo do gerador: `G w = 0` se e só se `P w = w`. -/\n"
    "theorem gerador_anula_so_os_nomes (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (w : espacoHilbert n) :\n"
    "    geradorTGL c φ w = 0 ↔ projetorNomes φ w = w := by\n"
    "  have hβ : (β_TGL c : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (β_TGL_pos c).ne'\n"
    "  constructor\n"
    "  · intro h\n"
    "    funext x\n"
    "    have hx := congrFun h x\n"
    "    simp only [geradorTGL, Pi.zero_apply] at hx\n"
    "    exact sub_eq_zero.mp ((mul_eq_zero.mp hx).resolve_left hβ)\n"
    "  · intro h\n"
    "    funext x\n"
    "    simp only [geradorTGL, Pi.zero_apply]\n"
    "    rw [h, sub_self, mul_zero]\n"
    "\n"
    "/-- ★ Os autovalores do gerador: se `G w = μ w` com `w ≠ 0`, então `μ = 0` e há Nome, ou `μ = −β_TGL` e há\n"
    "palavra que não é Nome. -/\n"
    "theorem os_autovalores_do_gerador (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (w : espacoHilbert n)\n"
    "    (μ : ℂ) (hw : w ≠ 0) (h : geradorTGL c φ w = μ • w) :\n"
    "    (μ = 0 ∧ ∃ x, lagrangiana φ x (fun _ => 0) = 0) ∨\n"
    "      (μ = -(β_TGL c : ℂ) ∧ ∃ x, lagrangiana φ x (fun _ => 0) ≠ 0) := by\n"
    "  obtain ⟨x, hx0⟩ := Function.ne_iff.mp hw\n"
    "  have hx : w x ≠ 0 := hx0\n"
    "  have hxe := congrFun h x\n"
    "  simp only [geradorTGL, projetorNomes, Pi.smul_apply, smul_eq_mul] at hxe\n"
    "  by_cases hn : lagrangiana φ x (fun _ => 0) = 0\n"
    "  · rw [if_pos hn, sub_self, mul_zero] at hxe\n"
    "    exact Or.inl ⟨(mul_eq_zero.mp hxe.symm).resolve_right hx, x, hn⟩\n"
    "  · rw [if_neg hn, zero_sub] at hxe\n"
    "    refine Or.inr ⟨?_, x, hn⟩\n"
    "    have h2 : (μ + (β_TGL c : ℂ)) * w x = 0 := by linear_combination -hxe\n"
    "    exact eq_neg_of_add_eq_zero_left ((mul_eq_zero.mp h2).resolve_right hx)\n"
    "\n"
    "open Classical in\n"
    "/-- ★ Cada vetor da base computacional é autovetor do gerador: autovalor `0` na palavra que é Nome, `−β_TGL`\n"
    "na que não é. -/\n"
    "theorem a_base_e_autovetor (c : TGLExt.TGLCoupling) {n : ℕ} (φ : Formula n) (x : Fin n → Bool) :\n"
    "    geradorTGL c φ (baseComputacional x) =\n"
    "      (if lagrangiana φ x (fun _ => 0) = 0 then (0 : ℂ) else -(β_TGL c : ℂ)) • baseComputacional x := by\n"
    "  funext y\n"
    "  simp only [geradorTGL, projetorNomes, baseComputacional, Pi.smul_apply, smul_eq_mul]\n"
    "  by_cases hxy : x = y\n"
    "  · subst hxy\n"
    "    by_cases hn : lagrangiana φ x (fun _ => 0) = 0\n"
    "    · simp [hn]\n"
    "    · simp [hn]\n"
    "  · simp [hxy]\n"
    "\n"
    "/-- O gap espectral do gerador da TGL")

LEGENDRE_DEF = (
    "/-- O conjugado de Legendre–Fenchel do custo de uma letra nas suas duas faces (`true ↦ 1`, `false ↦ 0`):\n"
    "`f*(y) = max (y·1 − f(true)) (y·0 − f(false))`. -/\n"
    "noncomputable def legendreDaLetra (f : Bool → ℝ) (y : ℝ) : ℝ := max (y * 1 - f true) (y * 0 - f false)\n"
    "\n"
    "/-- ★ O mínimo nas duas faces é menos o conjugado de Legendre–Fenchel da letra na inclinação zero:\n"
    "`min f(true) f(false) = −f*(0)`. -/\n"
    "theorem o_minimo_e_menos_o_legendre_em_zero (f : Bool → ℝ) :\n"
    "    min (f true) (f false) = -legendreDaLetra f 0 := by\n"
    "  simp only [legendreDaLetra, zero_mul, zero_sub, max_neg_neg, neg_neg]\n"
    "\n"
    "/-- ★ A primitiva aplicada à letra é a morte")

LEGENDRE_TEO_DE = ("theorem a_morte_e_o_legendre_da_letra (i : Fin n) (φ : CNF n) (x : Assignment n) :\n"
                   "    custoCNF (morte i φ) x = 0 ↔\n"
                   "      min (custoCNF φ (Function.update x i true)) (custoCNF φ (Function.update x i false)) = 0 :=\n"
                   "  o_custo_morto_e_o_minimo i φ x\n")
LEGENDRE_TEO_PARA = (
    "theorem a_morte_zera_onde_zera_o_legendre_em_zero (i : Fin n) (φ : CNF n) (x : Assignment n) :\n"
    "    custoCNF (morte i φ) x = 0 ↔\n"
    "      legendreDaLetra (fun b => (custoCNF φ (Function.update x i b) : ℝ)) 0 = 0 := by\n"
    "  have h : legendreDaLetra (fun b => (custoCNF φ (Function.update x i b) : ℝ)) 0 =\n"
    "      -((min (custoCNF φ (Function.update x i true)) (custoCNF φ (Function.update x i false)) : ℕ) : ℝ) := by\n"
    "    simp only [legendreDaLetra, zero_mul, zero_sub, max_neg_neg, Nat.cast_min]\n"
    "  rw [h, neg_eq_zero, Nat.cast_eq_zero]\n"
    "  exact o_custo_morto_zera_onde_zera_o_minimo i φ x\n")

CODIGO = {
    "Fronteira418.QWEN.ConexaoKMSGKLS": [
        ["/-- O gap espectral do gerador da TGL", LEMAS_GERADOR, POR_QUE_AUTOVALORES],
    ],
    "Fronteira418.QWEN.MapaDeBloqueios": [
        ['    oQueFalta := "TM2 polinomial que escreva o bit «a Lagrangiana tem zero»",',
         '    oQueFalta := "TM2 polinomial que, lendo só a fórmula, escreva o bit “a Lagrangiana tem zero”",',
         POR_QUE_FITA],
        ['    oQueFalta := "a cota de Haken (1985) não está tipada no kernel [KNOWN]",',
         '    oQueFalta := "a cota exponencial de Haken (1985) para PHP_formula é [KNOWN] e não está tipada no kernel",',
         POR_QUE_HAKEN],
        ['    equivalencia := "gap = betatgl em todo n",',
         '    equivalencia := "gap = betatgl em todo n, por definição",',
         POR_QUE_GAP],
        ['    oQueFalta := "nada no gap; o custo é escrever o projetor, que lê o Nome",',
         '    oQueFalta := "nada no gap; que o custo esteja em escrever o projetor, que lê o Nome, é leitura [ONTO]",',
         POR_QUE_CUSTO],
    ],
    "AMorteNoPocoComoSinal": [
        ["theorem o_custo_morto_e_o_minimo (i : Fin n) (φ : CNF n) (x : Assignment n) :",
         "theorem o_custo_morto_zera_onde_zera_o_minimo (i : Fin n) (φ : CNF n) (x : Assignment n) :",
         POR_QUE_MORTO],
    ],
    "APrimitivaNaFita": [
        ["/-- ★ A primitiva aplicada à letra é a morte", LEGENDRE_DEF, POR_QUE_LEGENDRE_DEF],
        [LEGENDRE_TEO_DE, LEGENDRE_TEO_PARA, POR_QUE_LEGENDRE_TEO],
    ],
}
NOTA = ("21/12/2026, 02h4x, gerencia c1 (trocas_dos_novos_v419_r8.py): a segunda leitura independente de 21/12 (sete leitores e sete "
        "conferidores) manteve 96 achados; onde a frase podia ser provada, a tabela a prova (os autovalores do gerador; o minimo das faces "
        "como menos o conjugado de Legendre-Fenchel na inclinacao zero); onde nao, a frase diz o que o tipo diz; dois nomes novos da v419, "
        "maiores que os tipos, mudam antes do selo.")


def flex(s):
    return re.compile(r"\s+".join(re.escape(w) for w in s.split()))


def fonte_congelada(mod):
    return open(os.path.join(V, CONGELADO, FONTE_PR[mod], "TGLExt", *mod.split(".")) + ".lean", "rb").read().decode("utf-8")


def aplicar_codigo(src, entradas, mod):
    """apply code changes in order, as the assembler does; each old text exactly once at the start of a line of the current text"""
    for de, para, _p in entradas:
        c = len(re.findall(r"(?m)^" + re.escape(de), src))
        assert c == 1, ("a code change must apply exactly once at the start of a line", mod, de[:70], c)
        src = re.sub(r"(?m)^" + re.escape(de), lambda m, para=para: para, src, count=1)
    return src


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    assert sorted(d for d in os.listdir(V) if d.startswith("congelado_prs_") and os.path.isfile(os.path.join(V, d, "MANIFESTO_PRS.json")))[-1] \
        == CONGELADO, "the code changes below were written by reading this snapshot"
    tab_bytes = open(TAB, "rb").read()
    T = json.loads(tab_bytes)
    antes = json.loads(tab_bytes)
    acresc = 0
    # (1) code: on the frozen source after the earlier code changes of the module, exactly once at the start of a line
    for mod, lst in CODIGO.items():
        src = aplicar_codigo(fonte_congelada(mod), T["codigo"].get(mod, []), mod)
        atual = T["codigo"].setdefault(mod, [])
        for de, para, porque in lst:
            if any(x[0] == de and x[1] == para for x in atual):
                print("ja na tabela (codigo):", mod, de.strip()[:50])
                continue
            assert all(x[0] != de for x in atual), ("the same code line with another replacement", de[:60])
            src = aplicar_codigo(src, [[de, para, porque]], mod)
            atual.append([de, para, porque])
            acresc += 1
            print("%-38s + codigo: «%s» (%d linhas novas)" % (mod, de.strip().splitlines()[0][:60], para.count("\n") - de.count("\n")))
        assert not re.search(r"(?m)^\s*(sorry|admit)\b|\baxiom\b|native_decide|\bunsafe\b", src), ("forbidden word in code", mod)
    # (2) headers and comments, from the reviewed entries
    E = json.loads(open(ENTRADAS, "rb").read()) if os.path.isfile(ENTRADAS) else {"cabecalhos": [], "trocas": []}
    if not E["cabecalhos"] and not E["trocas"]:
        print("sem entradas de comentario (%s ausente ou vazio): so' o codigo" % os.path.basename(ENTRADAS))
    for e in E["cabecalhos"]:
        mod, de, para = e["modulo"], e["de"], e["para"]
        cab = T["cabecalhos"][mod]
        if para in cab and de not in cab:
            print("ja no cabecalho:", mod, de[:40])
            continue
        assert cab.count(de) == 1, ("the header must carry the old text once", mod, de[:60], cab.count(de))
        T["cabecalhos"][mod] = cab.replace(de, para)
        acresc += 1
        print("%-38s cabecalho: «%s»" % (mod, de.replace("\n", " ")[:70]))
    for e in E["trocas"]:
        mod, de, para, vezes = e["modulo"], e["de"], e["para"], e["vezes"]
        limpa = open(os.path.join(LIMPAS, "TGLExt", *mod.split(".")) + ".lean", "rb").read().decode("utf-8")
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
    T["nota_ao_lado_8"] = NOTA
    for velho, valor in antes.items():
        if velho in ("trocas", "codigo"):
            for m, v in valor.items():
                assert T[velho][m][:len(v)] == v, ("an old entry changed", velho, m)
        elif velho == "cabecalhos":
            for m, v in valor.items():
                assert T[velho][m] == v or any(e["modulo"] == m for e in E["cabecalhos"]), ("an old header changed", m)
        else:
            assert json.dumps(T[velho], ensure_ascii=False, sort_keys=True) == json.dumps(valor, ensure_ascii=False, sort_keys=True), \
                ("an old entry changed", velho)
    txt_novo = json.dumps({"c": CODIGO, "e": E}, ensure_ascii=False)
    assert not re.search(r"0[.,]0120313", txt_novo), "beta literal"
    assert not re.search(r"«|»", json.dumps({"c": [[x[1] for x in v] for v in CODIGO.values()], "e": E}, ensure_ascii=False)), \
        "guillemets are only for the operator's words"
    out = json.dumps(T, ensure_ascii=False, indent=1).encode("utf-8")
    print("tabela: %d -> %d bytes | mudancas %d" % (len(tab_bytes), len(out), acresc))
    if "--seco" in sys.argv or not acresc:
        return 0
    bak = TAB + ".bak_%s_antes_das_trocas_r8" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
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
