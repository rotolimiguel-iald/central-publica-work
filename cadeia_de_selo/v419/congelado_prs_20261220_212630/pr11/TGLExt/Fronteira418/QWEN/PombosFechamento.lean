import TGLExt.Fronteira418.QWEN.ALagrangianaDaTGL
import TGLExt.Fronteira418.PombosPHP
import TGLExt.PombosNaFita418.ADiagonalDosNegativos

/-!
# A casa dos pombos verdadeira (QWEN, 20/12/2026), ligada à família do Kimi

O `PombosFechamento.lean` do Qwen tinha `PHP_formula` definida por sorry, `PHP_insatisfativel` com sorry, o axioma
`PHP_resolucao_exponencial : True`, o enunciado vazio `lagrangiana_implica_prova_PHP` (`∃ q, True`) e
`fechamentoCuttingPlanes` definido por sorry. Aqui a fórmula é construída com as peças do Kimi (`blocoPHP`,
`parNegativoPHP`, `compPHP`, `varPHP` de `Fronteira418.PombosPHP`), sem o par diagonal `(u, u)`:

* `phpVerdadeira p b`: os blocos positivos e os pares `¬u ∨ ¬v` no mesmo buraco com `u ≠ v`.
  `PHP_formula n = phpVerdadeira (n + 1) n` (o nome do Qwen).
* ★ `phpVerdadeira_sem_nome`: sem Nome quando `b < p` (pombos numa função injetiva para os buracos).
  `PHP_insatisfativel n`.
* ★ `phpVerdadeira_tem_nome`: com Nome quando `p ≤ b` (o pombo `i` no buraco `i`).
* `toda_clausula_da_verdadeira_esta_na_do_kimi`, `a_diagonal_esta_na_do_kimi`, ★ `a_diagonal_muda_o_sentido`:
  com `1 ≤ p ≤ b`, a verdadeira tem Nome e a família `phpCNF` do Kimi não (a diagonal `¬u ∨ ¬u` é `¬u`).
* `na_casa_dos_pombos_a_lagrangiana_nunca_zera`: com `b < p`, `1 ≤ L` em todo `x`, `μ ≥ 0`.

O que não foi trazido, por não ter conteúdo: o axioma `PHP_resolucao_exponencial : True` e os dois
enunciados vazios. A cota de Haken (1985) para resolução é [KNOWN] e não está tipada no kernel.

Sem sorry, sem axioma novo.
-/

set_option autoImplicit false

namespace Fronteira418.QWEN

open TGLExt.TraducaoTuring TGLExt.APonteAoTM2

/-- A casa dos pombos verdadeira: blocos positivos e pares negativos no mesmo buraco com `u ≠ v`. -/
def phpVerdadeira (p b : ℕ) : Formula (p * b) :=
  (List.ofFn fun i : Fin p => blocoPHP (p := p) (b := b) i) ++
    (((List.finRange (p * b)) ×ˢ (List.finRange (p * b))).filterMap fun uv =>
      if compPHP (p := p) (b := b) uv.1 = compPHP uv.2 ∧ uv.1 ≠ uv.2 then
        some (parNegativoPHP uv.1 uv.2) else none)

/-- O nome do Qwen: `n + 1` pombos, `n` buracos. -/
def PHP_formula (n : ℕ) : Formula ((n + 1) * n) := phpVerdadeira (n + 1) n

theorem compPHP_varPHP {p b : ℕ} (i : Fin p) (j : Fin b) : compPHP (varPHP i j) = j := by
  simp [compPHP, varPHP]

theorem varPHP_injective {p b : ℕ} {i k : Fin p} {j l : Fin b} (h : varPHP i j = varPHP k l) :
    i = k ∧ j = l := by
  change finProdFinEquiv (i, j) = finProdFinEquiv (k, l) at h
  have h2 := finProdFinEquiv.injective h
  exact ⟨congrArg Prod.fst h2, congrArg Prod.snd h2⟩

theorem bloco_na_verdadeira {p b : ℕ} (i : Fin p) : blocoPHP (p := p) (b := b) i ∈ phpVerdadeira p b := by
  unfold phpVerdadeira
  exact List.mem_append.mpr (Or.inl (List.mem_ofFn.mpr ⟨i, rfl⟩))

theorem par_na_verdadeira {p b : ℕ} (u v : Fin (p * b)) (hc : compPHP u = compPHP v) (hne : u ≠ v) :
    parNegativoPHP u v ∈ phpVerdadeira p b := by
  unfold phpVerdadeira
  refine List.mem_append.mpr (Or.inr ?_)
  rw [List.mem_filterMap]
  refine ⟨(u, v), ?_, ?_⟩
  · rw [List.mem_product]
    exact ⟨List.mem_finRange u, List.mem_finRange v⟩
  · show (if compPHP u = compPHP v ∧ u ≠ v then some (parNegativoPHP u v) else none) =
      some (parNegativoPHP u v)
    exact if_pos ⟨hc, hne⟩

/-- ★ A casa dos pombos verdadeira não tem Nome quando há mais pombos que buracos. -/
theorem phpVerdadeira_sem_nome {p b : ℕ} (h : b < p) : ¬ SAT (phpVerdadeira p b) := by
  rintro ⟨x, hx⟩
  have hpombo : ∀ i : Fin p, ∃ j : Fin b, x (varPHP i j) = true := by
    intro i
    have hC := hx _ (bloco_na_verdadeira (b := b) i)
    unfold satisfeita blocoPHP at hC
    rw [List.any_eq_true] at hC
    obtain ⟨l, hl, hv⟩ := hC
    obtain ⟨j, rfl⟩ := List.mem_ofFn.mp hl
    exact ⟨j, by simpa [Literal.vale] using hv⟩
  choose f hf using hpombo
  have hinj : Function.Injective f := by
    intro i k hik
    by_contra hne
    have hneuv : varPHP i (f i) ≠ varPHP k (f i) := by
      intro heq
      exact hne (varPHP_injective heq).1
    have hc : compPHP (varPHP i (f i)) = compPHP (varPHP k (f i)) := by
      rw [compPHP_varPHP, compPHP_varPHP]
    have hC := hx _ (par_na_verdadeira _ _ hc hneuv)
    have hk : x (varPHP k (f i)) = true := by
      rw [hik]
      exact hf k
    simp [satisfeita, parNegativoPHP, Literal.vale, hf i, hk] at hC
  have hcard := Fintype.card_le_of_injective f hinj
  simp only [Fintype.card_fin] at hcard
  omega

theorem PHP_insatisfativel (n : ℕ) : decideSAT (PHP_formula n) = false := by
  cases hd : decideSAT (PHP_formula n) with
  | false => rfl
  | true => exact absurd ((decideSAT_iff _).mp hd) (phpVerdadeira_sem_nome (Nat.lt_succ_self n))

/-- A ocupação diagonal: o pombo `i` no buraco de mesmo índice. -/
def ocupacaoDiagonal (p b : ℕ) (v : Fin (p * b)) : Bool :=
  decide ((finProdFinEquiv.symm v).1.val = (finProdFinEquiv.symm v).2.val)

/-- ★ Com buracos que bastem, a casa dos pombos verdadeira tem Nome. -/
theorem phpVerdadeira_tem_nome {p b : ℕ} (h : p ≤ b) : SAT (phpVerdadeira p b) := by
  refine ⟨ocupacaoDiagonal p b, ?_⟩
  intro C hC
  unfold phpVerdadeira at hC
  rcases List.mem_append.mp hC with hC | hC
  · obtain ⟨i, rfl⟩ := List.mem_ofFn.mp hC
    unfold satisfeita blocoPHP
    rw [List.any_eq_true]
    refine ⟨⟨varPHP i ⟨i.val, lt_of_lt_of_le i.isLt h⟩, true⟩, List.mem_ofFn.mpr ⟨_, rfl⟩, ?_⟩
    simp [Literal.vale, ocupacaoDiagonal, varPHP]
  · rw [List.mem_filterMap] at hC
    obtain ⟨⟨u, v⟩, _, huv⟩ := hC
    have h2 : (if compPHP u = compPHP v ∧ u ≠ v then some (parNegativoPHP u v) else none) = some C :=
      huv
    by_cases hcond : compPHP u = compPHP v ∧ u ≠ v
    · rw [if_pos hcond] at h2
      have hC' : parNegativoPHP u v = C := Option.some.inj h2
      subst hC'
      obtain ⟨hcomp, hne⟩ := hcond
      cases hu : ocupacaoDiagonal p b u <;> cases hv : ocupacaoDiagonal p b v <;>
        simp [satisfeita, parNegativoPHP, Literal.vale, hu, hv]
      apply hne
      simp only [ocupacaoDiagonal, decide_eq_true_eq] at hu hv
      unfold compPHP at hcomp
      apply finProdFinEquiv.symm.injective
      apply Prod.ext
      · apply Fin.ext
        rw [hu, hv, hcomp]
      · exact hcomp
    · rw [if_neg hcond] at h2
      simp at h2

/-- Toda cláusula da casa dos pombos verdadeira está na família `phpCNF` do Kimi. -/
theorem toda_clausula_da_verdadeira_esta_na_do_kimi {p b : ℕ} (C : Clausula (p * b))
    (hC : C ∈ phpVerdadeira p b) : C ∈ phpCNF p b := by
  unfold phpVerdadeira at hC
  unfold phpCNF
  rcases List.mem_append.mp hC with hC | hC
  · exact List.mem_append.mpr (Or.inl hC)
  · refine List.mem_append.mpr (Or.inr ?_)
    rw [List.mem_filterMap] at hC ⊢
    obtain ⟨⟨u, v⟩, hmem, huv⟩ := hC
    refine ⟨(u, v), hmem, ?_⟩
    have h2 : (if compPHP u = compPHP v ∧ u ≠ v then some (parNegativoPHP u v) else none) = some C :=
      huv
    by_cases hcond : compPHP u = compPHP v ∧ u ≠ v
    · rw [if_pos hcond] at h2
      show (if compPHP u = compPHP v then some (parNegativoPHP u v) else none) = some C
      rw [if_pos hcond.1]
      exact h2
    · rw [if_neg hcond] at h2
      simp at h2

/-- A diagonal `¬u ∨ ¬u` (isto é, `¬u`) está na família `phpCNF` do Kimi, para toda variável. -/
theorem a_diagonal_esta_na_do_kimi {p b : ℕ} (u : Fin (p * b)) : parNegativoPHP u u ∈ phpCNF p b := by
  unfold phpCNF
  refine List.mem_append.mpr (Or.inr ?_)
  rw [List.mem_filterMap]
  refine ⟨(u, u), ?_, ?_⟩
  · rw [List.mem_product]
    exact ⟨List.mem_finRange u, List.mem_finRange u⟩
  · show (if compPHP u = compPHP u then some (parNegativoPHP u u) else none) = some (parNegativoPHP u u)
    exact if_pos rfl

/-- ★ A diagonal muda o sentido: com `1 ≤ p ≤ b`, a casa dos pombos verdadeira tem Nome e a família do
Kimi não tem. -/
theorem a_diagonal_muda_o_sentido {p b : ℕ} (hp : 1 ≤ p) (h : p ≤ b) :
    decideSAT (phpVerdadeira p b) = true ∧ decideSAT (phpCNF p b) = false :=
  ⟨(decideSAT_iff _).mpr (phpVerdadeira_tem_nome h), php_sem_nome_para_todo_b p b hp⟩

/-- Na casa dos pombos verdadeira com `b < p`, a Lagrangiana nunca zera: `1 ≤ L` em todo `x`, `μ ≥ 0`. -/
theorem na_casa_dos_pombos_a_lagrangiana_nunca_zera {p b : ℕ} (h : b < p) (x : Fin (p * b) → Bool)
    (μ : Fin (phpVerdadeira p b).length → ℝ) (hμ : ∀ j, 0 ≤ μ j) :
    1 ≤ lagrangiana (phpVerdadeira p b) x μ := by
  have hd : decideSAT (phpVerdadeira p b) = false := by
    cases hd : decideSAT (phpVerdadeira p b) with
    | false => rfl
    | true => exact absurd ((decideSAT_iff _).mp hd) (phpVerdadeira_sem_nome h)
  exact o_gap_e_um _ hd x μ ((mem_dominio _ μ).mpr hμ)

end Fronteira418.QWEN

#print axioms Fronteira418.QWEN.compPHP_varPHP
#print axioms Fronteira418.QWEN.varPHP_injective
#print axioms Fronteira418.QWEN.bloco_na_verdadeira
#print axioms Fronteira418.QWEN.par_na_verdadeira
#print axioms Fronteira418.QWEN.phpVerdadeira_sem_nome
#print axioms Fronteira418.QWEN.PHP_insatisfativel
#print axioms Fronteira418.QWEN.phpVerdadeira_tem_nome
#print axioms Fronteira418.QWEN.toda_clausula_da_verdadeira_esta_na_do_kimi
#print axioms Fronteira418.QWEN.a_diagonal_esta_na_do_kimi
#print axioms Fronteira418.QWEN.a_diagonal_muda_o_sentido
#print axioms Fronteira418.QWEN.na_casa_dos_pombos_a_lagrangiana_nunca_zera
