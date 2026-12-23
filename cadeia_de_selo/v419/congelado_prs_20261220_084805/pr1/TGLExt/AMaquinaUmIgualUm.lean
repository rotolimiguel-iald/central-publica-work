import Mathlib
import TGLExt.AFormulaPrimitiva

/-!
# A máquina 1=1: o percurso integral das dobras

Candidato da v418, fora do selo. Operador (17/12/2026): «a máquina 1 igual a 1, cujo prazo polinomial é
justamente o percurso integral de todas as dobras. Quando todas as dobras se completam, 1 é igual a 1 e houve
leitura da fronteira». Regra dele: derivar antes de supor.

A dobra na letra `i` reparte a fórmula nas duas faces `[⟨i, 1⟩] :: ψ` e `[⟨i, 0⟩] :: ψ` (é a dobra de
`OPrecoDoReconhecimento.desce` e de `OProjetorNosNomes.o_posto_se_reparte_pela_letra`).

**Derivado.**

1. `percurso`: o número de dobras do percurso integral. ★ `as_dobras_do_percurso_integral`:
   `percurso + 1 = 2^(letras)`; para toda fórmula de `n` letras, `2ⁿ − 1` dobras.
2. `folhas`: as fórmulas onde as dobras se completam. `o_numero_de_folhas` = 2ⁿ;
   `a_soma_das_folhas`: os Nomes se repartem sem perda pelas folhas.
3. ★ `completas_as_dobras_a_fronteira_e_lida`: há Nome se e só se, completas as dobras, alguma folha lê 1=1.
4. `com_o_reconhecedor_bastam_n_dobras`: escolhida a face certa em cada letra, `n` dobras levam ao Nome
   (`a_busca_acha`, `as_perguntas_da_busca`); a escolha da face é um reconhecimento.

**Parede, no ponto exato.** ★ `quem_le_so_as_folhas_percorre_todas`: quem lê 1=1 só nas folhas e deixa uma de
fora é enganado: `palavra w` (Nome só em `w`) e a primitiva falsa concordam em toda outra folha.
`menos_de_2n_folhas_nao_decidem`: com menos de 2ⁿ folhas lidas, há duas fórmulas indistinguíveis, uma com Nome
e outra sem. O percurso integral é uma dobra por palavra, não por letra nem por cláusula.

O polinomial exige escolher a face lendo a fórmula na fita, o que é o reconhecedor
(`OPrecoDoReconhecimento.a_hipotese_na_fita_e_a_fronteira`). `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AMaquinaUmIgualUm

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418 Finset
open TGLExt.ADerivadaNoZeroELocal TGLExt.OProjetorNosNomes

variable {n : ℕ}

/-- As dobras do percurso integral. -/
def percurso : List (Fin n) → CNF n → ℕ
  | [], _ => 0
  | i :: l, ψ => 1 + percurso l ([⟨i, true⟩] :: ψ) + percurso l ([⟨i, false⟩] :: ψ)

/-- ★ **AS DOBRAS DO PERCURSO INTEGRAL.** -/
theorem as_dobras_do_percurso_integral : ∀ (l : List (Fin n)) (ψ : CNF n),
    percurso l ψ + 1 = 2 ^ l.length
  | [], _ => rfl
  | i :: l, ψ => by
      have a := as_dobras_do_percurso_integral l ([⟨i, true⟩] :: ψ)
      have b := as_dobras_do_percurso_integral l ([⟨i, false⟩] :: ψ)
      rw [List.length_cons, pow_succ]
      simp only [percurso]
      omega

theorem para_toda_formula_2n_menos_um (φ : CNF n) : percurso (List.finRange n) φ + 1 = 2 ^ n := by
  rw [as_dobras_do_percurso_integral, List.length_finRange]

/-- As folhas: onde as dobras se completam. -/
def folhas : List (Fin n) → CNF n → List (CNF n)
  | [], ψ => [ψ]
  | i :: l, ψ => folhas l ([⟨i, true⟩] :: ψ) ++ folhas l ([⟨i, false⟩] :: ψ)

theorem o_numero_de_folhas : ∀ (l : List (Fin n)) (ψ : CNF n), (folhas l ψ).length = 2 ^ l.length
  | [], _ => rfl
  | i :: l, ψ => by
      rw [folhas, List.length_append, o_numero_de_folhas l, o_numero_de_folhas l, List.length_cons,
        pow_succ]
      ring

/-- Os Nomes se repartem sem perda pelas folhas. -/
theorem a_soma_das_folhas : ∀ (l : List (Fin n)) (ψ : CNF n),
    ((folhas l ψ).map nomes).sum = nomes ψ
  | [], ψ => by simp [folhas]
  | i :: l, ψ => by
      rw [folhas, List.map_append, List.sum_append, a_soma_das_folhas l, a_soma_das_folhas l]
      exact o_posto_se_reparte_pela_letra ψ i

/-- ★ **COMPLETAS AS DOBRAS, A FRONTEIRA É LIDA.** -/
theorem completas_as_dobras_a_fronteira_e_lida (φ : CNF n) :
    SAT φ ↔ ∃ ψ ∈ folhas (List.finRange n) φ, 0 < nomes ψ := by
  rw [ha_nome_sse_nomes, ← a_soma_das_folhas (List.finRange n) φ]
  constructor
  · intro h
    by_contra hc
    push_neg at hc
    have z : ((folhas (List.finRange n) φ).map nomes).sum = 0 := by
      apply List.sum_eq_zero
      intro x hx
      obtain ⟨ψ, hψ, rfl⟩ := List.mem_map.mp hx
      exact Nat.le_zero.mp (hc ψ hψ)
    omega
  · rintro ⟨ψ, hψ, h⟩
    exact lt_of_lt_of_le h (List.le_sum_of_mem (List.mem_map_of_mem hψ))

/-- Com o reconhecedor, `n` dobras levam ao Nome. -/
theorem com_o_reconhecedor_bastam_n_dobras (R : CNF n → Bool) (φ : CNF n)
    (hR : ∀ ψ : CNF n, φ <:+ ψ → (R ψ = true ↔ SAT ψ)) (hs : SAT φ) :
    custoCNF φ (OPrecoDoReconhecimento.busca R φ) = 0 ∧
      OPrecoDoReconhecimento.perguntas R (List.finRange n) φ = n :=
  ⟨OPrecoDoReconhecimento.a_busca_acha R φ hR hs, OPrecoDoReconhecimento.as_perguntas_da_busca R φ⟩

/-- ★ **PAREDE: QUEM LÊ SÓ AS FOLHAS PERCORRE TODAS.** -/
theorem quem_le_so_as_folhas_percorre_todas (S : Finset (Assignment n)) (w : Assignment n)
    (hw : w ∉ S) :
    (∀ x ∈ S, (custoCNF (palavra w) x = 0 ↔ custoCNF (AFormulaPrimitiva.falso : CNF n) x = 0)) ∧
      SAT (palavra w) ∧ ¬ SAT (AFormulaPrimitiva.falso : CNF n) := by
  refine ⟨fun x hx => ?_, (sat_e_existir_custo_zero _).mpr ⟨w, (o_custo_da_palavra w w).mpr rfl⟩,
    AFormulaPrimitiva.o_falso_nao_tem_nome⟩
  rw [o_custo_da_palavra, AFormulaPrimitiva.o_custo_do_falso]
  constructor
  · rintro rfl
    exact absurd hx hw
  · intro h
    exact absurd h one_ne_zero

/-- Com menos de `2ⁿ` folhas lidas, há duas fórmulas indistinguíveis, uma com Nome e outra sem. -/
theorem menos_de_2n_folhas_nao_decidem (S : Finset (Assignment n)) (hS : S.card < 2 ^ n) :
    ∃ φ ψ : CNF n, (∀ x ∈ S, (custoCNF φ x = 0 ↔ custoCNF ψ x = 0)) ∧ SAT φ ∧ ¬ SAT ψ := by
  have hw : ∃ w, w ∉ S := by
    by_contra h
    push_neg at h
    have hsub : (Finset.univ : Finset (Assignment n)) ⊆ S := fun x _ => h x
    have c := Finset.card_le_card hsub
    rw [Finset.card_univ, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at c
    omega
  obtain ⟨w, hw⟩ := hw
  exact ⟨palavra w, AFormulaPrimitiva.falso, quem_le_so_as_folhas_percorre_todas S w hw⟩

end TGLExt.AMaquinaUmIgualUm

#print axioms TGLExt.AMaquinaUmIgualUm.as_dobras_do_percurso_integral
#print axioms TGLExt.AMaquinaUmIgualUm.para_toda_formula_2n_menos_um
#print axioms TGLExt.AMaquinaUmIgualUm.o_numero_de_folhas
#print axioms TGLExt.AMaquinaUmIgualUm.a_soma_das_folhas
#print axioms TGLExt.AMaquinaUmIgualUm.completas_as_dobras_a_fronteira_e_lida
#print axioms TGLExt.AMaquinaUmIgualUm.com_o_reconhecedor_bastam_n_dobras
#print axioms TGLExt.AMaquinaUmIgualUm.quem_le_so_as_folhas_percorre_todas
#print axioms TGLExt.AMaquinaUmIgualUm.menos_de_2n_folhas_nao_decidem
