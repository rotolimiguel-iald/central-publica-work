import TGLExt.OLeitorAosParesEOPsibit
import TGLExt.OGravitonEAParidade


/-!
# A fórmula e a paridade do par

Leitura [ONTO]: Não existe fórmula sem operação de paridade.

Cada literal de uma fórmula põe lado a lado dois sinais: o que a palavra dá à letra (`x l.var`) e o que a
fórmula pede (`l.pos`). Esse par é um par do PsiBit, e ler o literal é ler a paridade do par.

* `★ o_literal_vale_sse_o_leitor_volta_ao_pronto`: o literal vale se e só se o leitor aos pares, lendo a
  letra dada e o sinal pedido, volta ao pronto.
* `★ o_literal_vale_sse_o_par_tem_paridade_menos_um`: o literal vale se e só se o ket do par é autovetor
  da paridade do PsiBit com autovalor `−1` (a convenção do kernel: `par = −1` quando os dois sinais
  concordam).
* `★ o_literal_vale_sse_o_igual_le_o_par`: o literal vale se e só se o «=» de `OGravitonEAParidade`
  (`igual = ½ (1 − Π)`) lê `1` na diagonal do par.
* `★ a_clausula_violada_e_o_produto_das_projecoes`: a cláusula está violada exatamente quando o produto
  das projeções de paridade dos seus pares, `∏ (1 + par)/2`, vale `1`; satisfeita, o produto é `0`.
* `★ o_custo_e_a_soma_dos_produtos`: `custoCNF φ x = Σ_C ∏_{l ∈ C} (1 + par (x l.var, l.pos))/2`.
* `★ a_clausula_em_paridades`: o produto aberto é a soma das `2^|C|` paridades dos conjuntos de pares da
  cláusula, que se cancelam exatamente quando a cláusula está satisfeita.
* `os_opostos_tem_paridades_opostas`: dois literais da mesma letra com sinais pedidos opostos têm, em toda
  palavra, paridades opostas.
* `★ sem_oposto_a_formula_e_lida_de_graca`: a fórmula sem cláusula vazia em que nenhuma letra é pedida com
  os dois sinais tem leitura: a palavra feita dos sinais pedidos.
* `★ a_contradicao_pede_o_par_de_opostos`: a fórmula sem leitura tem uma cláusula vazia ou uma letra
  pedida com os dois sinais.

A leitura da letra pela igualdade ao posto, com a regra anterior à fórmula, está em `OPsiBitDaFormula`
(`a_leitura_da_letra_e_a_igualdade`, `a_regra_e_unica_e_anterior`); aqui a mesma leitura fica ligada ao
leitor aos pares e à paridade do PsiBit. A regra da letra sem oposto para a primeira letra está em
`ONomeProprio`; aqui ela vale para todas as letras de uma vez, na língua de `TraducaoTuring`.

Ao lado: em `H4`, a paridade sozinha não lê o par, que pede a paridade e o espelho
(`OGravitonEAParidade.a_paridade_sozinha_nao_le_o_par`, `o_par_e_o_igual_mais_o_espelho`). Na fórmula, um só
sinal por letra não faz contradição: ela pede os dois sinais na mesma letra.

O que NÃO está aqui: custo de fita. Ler uma palavra pelos pares custa um par por literal; o custo de todas
as palavras percorre as `2ⁿ`. Na fórmula em que as letras aparecem com os dois sinais a regra da letra sem
oposto não decide. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AFormulaEAParidadeDoPar

open TGLExt.TraducaoTuring TGLExt.OPsibitEmH4 TGLExt.AParidadeDoPsibitEmH4
open TGLExt.OLeitorAosParesEOPsibit IALD.CorrelacoesDistintas

variable {n : ℕ}

/-! ## O literal é um par lido -/

/-- O literal vale se e só se a letra dada e o sinal pedido concordam. -/
theorem o_literal_vale_sse_o_par_concorda (l : Literal n) (x : Fin n → Bool) :
    l.vale x = true ↔ x l.var = l.pos := by
  simp [Literal.vale]

/-- ★ O literal vale se e só se o leitor aos pares, lendo a letra dada e o sinal pedido, volta ao pronto. -/
theorem o_literal_vale_sse_o_leitor_volta_ao_pronto (l : Literal n) (x : Fin n → Bool) :
    l.vale x = true ↔ tick (tick .ready (x l.var)) l.pos = .ready := by
  rw [o_leitor_le_a_concordancia, o_literal_vale_sse_o_par_concorda]

/-- ★ O literal vale se e só se o ket do par é autovetor da paridade do PsiBit com autovalor `−1`. -/
theorem o_literal_vale_sse_o_par_tem_paridade_menos_um (l : Literal n) (x : Fin n → Bool) :
    l.vale x = true ↔ paridade (ket (x l.var, l.pos)) = -ket (x l.var, l.pos) := by
  rw [← o_leitor_le_a_paridade_do_par]
  exact o_literal_vale_sse_o_leitor_volta_ao_pronto l x

/-- ★ O literal vale se e só se o «=» lê `1` na diagonal do par (letra dada, sinal pedido). -/
theorem o_literal_vale_sse_o_igual_le_o_par (l : Literal n) (x : Fin n → Bool) :
    l.vale x = true ↔
      TGLExt.OGravitonEAParidade.igual (x l.var, l.pos) (x l.var, l.pos) = 1 := by
  rw [o_literal_vale_sse_o_par_concorda]
  unfold TGLExt.OGravitonEAParidade.igual
  rw [Matrix.of_apply]
  constructor
  · intro h
    rw [if_pos ⟨rfl, h⟩]
  · intro h
    by_contra hne
    rw [if_neg (fun hh => hne hh.2)] at h
    exact zero_ne_one h

/-- A paridade do par pela igualdade dos dois sinais: `−1` quando concordam, `+1` quando discordam. -/
theorem a_paridade_do_par_pela_igualdade (a b : Bool) :
    par (a, b) = if a = b then -1 else 1 := by
  cases a <;> cases b <;> simp [par, sL, sV]

/-- A paridade do par de um literal: `−1` quando o literal vale, `+1` quando falha. -/
theorem a_paridade_do_par_do_literal (l : Literal n) (x : Fin n → Bool) :
    par (x l.var, l.pos) = if l.vale x then -1 else 1 := by
  rw [a_paridade_do_par_pela_igualdade]
  by_cases h : l.vale x = true
  · rw [if_pos h, if_pos ((o_literal_vale_sse_o_par_concorda l x).mp h)]
  · rw [if_neg h, if_neg (fun h' => h ((o_literal_vale_sse_o_par_concorda l x).mpr h'))]

/-! ## A cláusula e o custo pelas projeções de paridade -/

/-- A projeção de paridade do par de um literal: `1` quando o par discorda, `0` quando concorda. -/
theorem a_projecao_de_paridade_do_par (l : Literal n) (x : Fin n → Bool) :
    (1 + ((par (x l.var, l.pos) : ℤ) : ℝ)) / 2 = if l.vale x then 0 else 1 := by
  rw [a_paridade_do_par_do_literal]
  cases l.vale x <;> simp

/-- ★ A cláusula violada é o produto das projeções de paridade dos seus pares. -/
theorem a_clausula_violada_e_o_produto_das_projecoes (C : Clausula n) (x : Fin n → Bool) :
    (C.map fun l => (1 + ((par (x l.var, l.pos) : ℤ) : ℝ)) / 2).prod
      = if satisfeita C x then 0 else 1 := by
  induction C with
  | nil => simp [satisfeita]
  | cons l C ih =>
    have hs : satisfeita (l :: C) x = (l.vale x || satisfeita C x) := by
      simp [satisfeita]
    rw [List.map_cons, List.prod_cons, ih, a_projecao_de_paridade_do_par, hs]
    cases l.vale x <;> cases satisfeita C x <;> simp

/-- ★ O custo é a soma, sobre as cláusulas, do produto das projeções de paridade dos pares. -/
theorem o_custo_e_a_soma_dos_produtos (φ : CNF n) (x : Fin n → Bool) :
    (custoCNF φ x : ℝ)
      = (φ.map fun C => (C.map fun l => (1 + ((par (x l.var, l.pos) : ℤ) : ℝ)) / 2).prod).sum := by
  induction φ with
  | nil => simp [custoCNF]
  | cons C φ ih =>
    rw [List.map_cons, List.sum_cons, ← ih, custoCNF_cons, a_clausula_violada_e_o_produto_das_projecoes]
    push_cast
    ring

/-- ★ A cláusula em paridades: as `2^|C|` paridades dos conjuntos de pares da cláusula somam `2^|C|`
    quando a cláusula está violada e se cancelam quando está satisfeita. -/
theorem a_clausula_em_paridades (C : Clausula n) (x : Fin n → Bool) :
    (∑ T : Finset (Fin C.length), ∏ j ∈ T, par (x C[j].var, C[j].pos))
      = if satisfeita C x then 0 else 2 ^ C.length := by
  have h1 : (∑ T : Finset (Fin C.length), ∏ j ∈ T, par (x C[j].var, C[j].pos))
      = ∏ j : Fin C.length, (1 + par (x C[j].var, C[j].pos)) := by
    rw [Finset.prod_one_add, Finset.powerset_univ]
  have h2 : (∏ j : Fin C.length, (1 + par (x C[j].var, C[j].pos)))
      = (C.map fun l => 1 + par (x l.var, l.pos)).prod :=
    Fin.prod_univ_fun_getElem C (fun l => 1 + par (x l.var, l.pos))
  rw [h1, h2]
  clear h1 h2
  induction C with
  | nil => simp [satisfeita]
  | cons l C ih =>
    have hs : satisfeita (l :: C) x = (l.vale x || satisfeita C x) := by
      simp [satisfeita]
    rw [List.map_cons, List.prod_cons, ih, a_paridade_do_par_do_literal, hs, List.length_cons]
    cases l.vale x <;> cases satisfeita C x <;> simp [pow_succ, mul_comm]

/-! ## Os dois sinais na mesma letra -/

/-- Dois literais da mesma letra com sinais pedidos opostos têm, em toda palavra, paridades opostas. -/
theorem os_opostos_tem_paridades_opostas (l m : Literal n) (x : Fin n → Bool)
    (hv : l.var = m.var) (hp : l.pos ≠ m.pos) :
    par (x l.var, l.pos) = -par (x m.var, m.pos) := by
  rw [hv]
  generalize x m.var = a
  revert hp
  generalize l.pos = b
  generalize m.pos = c
  intro hp
  cases a <;> cases b <;> cases c <;> simp_all [par, sL, sV]

/-- ★ Sem oposto, a fórmula é lida de graça: sem cláusula vazia e sem letra pedida com os dois sinais, a
    palavra feita dos sinais pedidos cumpre toda cláusula. -/
theorem sem_oposto_a_formula_e_lida_de_graca (φ : CNF n)
    (hne : ∀ C ∈ φ, C ≠ [])
    (hsem : ∀ C ∈ φ, ∀ D ∈ φ, ∀ l ∈ C, ∀ m ∈ D, l.var = m.var → l.pos = m.pos) :
    SAT φ := by
  classical
  refine ⟨fun i => decide (∃ C ∈ φ, ∃ l ∈ C, l.var = i ∧ l.pos = true), ?_⟩
  intro C hC
  obtain ⟨l, hl⟩ := List.exists_mem_of_ne_nil C (hne C hC)
  unfold satisfeita
  rw [List.any_eq_true]
  refine ⟨l, hl, ?_⟩
  rw [o_literal_vale_sse_o_par_concorda]
  cases hp : l.pos with
  | true =>
    rw [decide_eq_true_eq]
    exact ⟨C, hC, l, hl, rfl, hp⟩
  | false =>
    rw [decide_eq_false_iff_not]
    rintro ⟨D, hD, m, hm, hv, hmp⟩
    have h := hsem D hD C hC m hm l hl hv
    rw [hmp, hp] at h
    exact Bool.noConfusion h

/-- ★ A contradição pede o par de opostos: a fórmula sem leitura tem uma cláusula vazia ou uma letra
    pedida com os dois sinais. -/
theorem a_contradicao_pede_o_par_de_opostos (φ : CNF n) (hns : ¬ SAT φ) :
    (∃ C ∈ φ, C = []) ∨
      ∃ C ∈ φ, ∃ D ∈ φ, ∃ l ∈ C, ∃ m ∈ D, l.var = m.var ∧ l.pos ≠ m.pos := by
  by_contra h
  rw [not_or] at h
  obtain ⟨h1, h2⟩ := h
  refine hns (sem_oposto_a_formula_e_lida_de_graca φ ?_ ?_)
  · intro C hC hnil
    exact h1 ⟨C, hC, hnil⟩
  · intro C hC D hD l hl m hm hv
    by_contra hne
    exact h2 ⟨C, hC, D, hD, l, hl, m, hm, hv, hne⟩

end TGLExt.AFormulaEAParidadeDoPar
#print axioms TGLExt.AFormulaEAParidadeDoPar.o_literal_vale_sse_o_par_concorda
#print axioms TGLExt.AFormulaEAParidadeDoPar.o_literal_vale_sse_o_leitor_volta_ao_pronto
#print axioms TGLExt.AFormulaEAParidadeDoPar.o_literal_vale_sse_o_par_tem_paridade_menos_um
#print axioms TGLExt.AFormulaEAParidadeDoPar.o_literal_vale_sse_o_igual_le_o_par
#print axioms TGLExt.AFormulaEAParidadeDoPar.a_paridade_do_par_pela_igualdade
#print axioms TGLExt.AFormulaEAParidadeDoPar.a_paridade_do_par_do_literal
#print axioms TGLExt.AFormulaEAParidadeDoPar.a_projecao_de_paridade_do_par
#print axioms TGLExt.AFormulaEAParidadeDoPar.a_clausula_violada_e_o_produto_das_projecoes
#print axioms TGLExt.AFormulaEAParidadeDoPar.o_custo_e_a_soma_dos_produtos
#print axioms TGLExt.AFormulaEAParidadeDoPar.a_clausula_em_paridades
#print axioms TGLExt.AFormulaEAParidadeDoPar.os_opostos_tem_paridades_opostas
#print axioms TGLExt.AFormulaEAParidadeDoPar.sem_oposto_a_formula_e_lida_de_graca
#print axioms TGLExt.AFormulaEAParidadeDoPar.a_contradicao_pede_o_par_de_opostos
