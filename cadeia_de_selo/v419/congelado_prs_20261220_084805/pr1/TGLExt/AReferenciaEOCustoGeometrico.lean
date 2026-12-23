import Mathlib
import TGLExt.OModuloConjugadoDaLeitura
import TGLExt.OEcoEOPisoDosVazios

/-!
# A referência e o custo geométrico do zero absoluto

Leitura [ONTO] (operador, 17/12/2026): «a referência é o custo geométrico do zero absoluto»; «o custo
geométrico diz exatamente: Qual Nome?»; «E o nome responde: Haja luz, porque o custo invoca o buscador
(sonda)».

O custo geométrico do zero absoluto, na fórmula, é o piso (`OCustoGeometricoDoZeroAbsoluto.piso`, o que
sobra quando o térmico esfria) e o pagamento de betatgl por aplicação.

**Derivado.**

1. `lePiso ψ`: o bit «o piso de ψ é zero»; `o_piso_reconhece`: ele é o reconhecimento do Nome.
2. ★ `o_custo_geometrico_por_letra_diz_qual`: lido letra a letra (a dobra de `OPrecoDoReconhecimento.busca`),
   o custo geométrico devolve uma palavra de custo zero, isto é, a referência, em `n` leituras do piso.

3. ★ `o_custo_invoca_a_sonda`: o peso da sonda selada (`OEcoEOPisoDosVazios.sonda`, um envio no ângulo de
   Miguel, lido quantas vezes for) é betatgl, e é exatamente o pagamento que, sem Nome, se cobra em toda
   aplicação; há Nome se e só se, em alguma aplicação, o pagamento desce abaixo do peso da sonda, e então a
   busca por letra devolve o Nome.

**Parede.** ★ `o_custo_geometrico_sozinho_nao_diz_qual`: `palavra w` e `palavra w'` (w ≠ w') têm o mesmo
piso (zero) e o mesmo pagamento em toda aplicação, e Nomes diferentes. Lido na fórmula inteira, o custo
geométrico diz que há Nome, não qual; a referência sai dele só lido face a face, uma leitura por letra.

Cada leitura do piso é um reconhecimento: na fita, com relógio polinomial, é `AFronteira`
(`AFormulaPrimitiva.a_leitura_pela_primitiva_na_fita_e_a_fronteira`), que segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AReferenciaEOCustoGeometrico

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418
open TGLExt.AMargemEOAcoplamento TGLExt.OProjetorNosNomes TGLExt.OCustoGeometricoDoZeroAbsoluto
open TGLExt.OPrecoDoReconhecimento TGLExt.OModuloConjugadoDaLeitura

variable {n : ℕ}

/-- O bit «o piso é zero». -/
noncomputable def lePiso (ψ : CNF n) : Bool := decide (piso ψ = 0)

theorem o_piso_reconhece (ψ : CNF n) : lePiso ψ = true ↔ SAT ψ := by
  rw [lePiso, decide_eq_true_iff, o_piso_e_zero_sse_ha_nome]

/-- ★ **POR LETRA, O CUSTO GEOMÉTRICO DIZ QUAL.** -/
theorem o_custo_geometrico_por_letra_diz_qual (φ : CNF n) (hs : SAT φ) :
    custoCNF φ (busca lePiso φ) = 0 ∧ perguntas lePiso (List.finRange n) φ = n :=
  ⟨a_busca_acha lePiso φ (fun ψ _ => o_piso_reconhece ψ) hs, as_perguntas_da_busca lePiso φ⟩

/-- ★ **PAREDE: SOZINHO, O CUSTO GEOMÉTRICO NÃO DIZ QUAL.** -/
theorem o_custo_geometrico_sozinho_nao_diz_qual (w w' : Assignment n) (h : w ≠ w') :
    piso (palavra w) = piso (palavra w') ∧
      (∀ (r : ℝ) (k : ℕ), razao (palavra w) r k = razao (palavra w') r k) ∧
      custoCNF (palavra w) w = 0 ∧ custoCNF (palavra w') w ≠ 0 := by
  obtain ⟨hf, h1, h2⟩ := o_conjugado_nao_guarda_a_referencia w w' h
  have p0 : ∀ v : Assignment n, piso (palavra v) = 0 := fun v =>
    (o_piso_e_zero_sse_ha_nome _).mpr
      ((sat_e_existir_custo_zero _).mpr ⟨v, (o_custo_da_palavra v v).mpr rfl⟩)
  refine ⟨by rw [p0, p0], fun r k => ?_, h1, h2⟩
  unfold razao
  rw [hf r (k + 1), hf r k]

/-- ★ **O CUSTO INVOCA A SONDA.** -/
theorem o_custo_invoca_a_sonda (φ : CNF n) (β : ℝ) (hb : 0 < β) (h1 : β < 1) :
    (∀ m : ℕ, (OEcoEOPisoDosVazios.ler^[m + 1]
        (rhoOut (thetaMiguel β))).trace = (β : ℂ)) ∧
      (¬ SAT φ → ∀ k : ℕ, β ≤ 1 - razao φ (1 - β) k) ∧
      (SAT φ ↔ ∃ k : ℕ, 1 - razao φ (1 - β) k < β) ∧
      (SAT φ → custoCNF φ (busca lePiso φ) = 0) :=
  ⟨fun m => OEcoEOPisoDosVazios.a_sonda_lida_muitas_vezes hb.le h1.le m,
    fun hs k => sem_nome_o_pagamento_sobrevive φ hs β hb h1 k,
    o_custo_geometrico_decide φ β hb h1,
    fun hs => (o_custo_geometrico_por_letra_diz_qual φ hs).1⟩

end TGLExt.AReferenciaEOCustoGeometrico

#print axioms TGLExt.AReferenciaEOCustoGeometrico.o_piso_reconhece
#print axioms TGLExt.AReferenciaEOCustoGeometrico.o_custo_geometrico_por_letra_diz_qual
#print axioms TGLExt.AReferenciaEOCustoGeometrico.o_custo_geometrico_sozinho_nao_diz_qual
#print axioms TGLExt.AReferenciaEOCustoGeometrico.o_custo_invoca_a_sonda
