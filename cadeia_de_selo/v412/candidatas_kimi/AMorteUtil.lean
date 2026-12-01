import OProcessoFinal

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A morte útil (o refinamento do V-vem): o lado guardado guarda alguma solução

[do Kimi, 24/11/2026, R0 — a completude não pede guardar toda a luz: pede guardar alguma]

## De onde vem

A pedra `AVvem` mediu a sadiê na forma forte (guardar toda solução). A análise mais fina: o processo só
precisa do eco — e o eco vem quando o resíduo final é um singleton que É solução — basta que cada morte
guarde ALGUMA solução. É a `morteUtil`: mais fraca que a `morteSadia`, e suficiente. E a medida por
`decide` dá o mapa: na fórmula de uma cláusula, os dois lados são úteis (a luz mora nos dois); na fórmula
de duas, só o lado oposto ao canto é útil — a forma da gravação importa, e a regra não é local.

## O que fica provado nesta pedra

1. `morteUtil` — a condição por morte, refinada: o lado guardado guarda alguma solução.
2. ★ as medidas por `decide`: na fórmula da medida, o lado do poço é INÚTIL e o lado oposto é ÚTIL; na
   fórmula de uma cláusula, os dois lados são úteis — a utilidade é global na fórmula, não local no poço.
3. A nota: a completude pede a morte útil em cada morte — mais fraca que a sadia, e suficiente.

## O que NÃO se afirma

* A regra do registro útil em geral (a forma do eixo e do valor que a realiza para toda fórmula) é o
  conteúdo último — a doutrina do operador, nomeada.
* Nada sobre a natureza. O gate do Instituto segue nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AMorteUtil

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal

variable {n : ℕ}

/-- [DEF] **A morte útil**: o lado guardado (a paridade `v` no eixo `a`) guarda ALGUMA solução da fórmula
que serve o espectro. (A condição por morte que a completude pede — mais fraca que a sadia, e suficiente.) -/
def morteUtil {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2) : Prop :=
  ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true ∧ paridade2 y a = v

/-- A sadia implica a útil, quando há luz servindo o espectro. (Auxiliar da ponte.) -/
theorem a_morte_sadia_e_util {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2)
    (hsadia : morteSadia φ S a v)
    (hcons : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) :
    morteUtil φ S a v := by
  obtain ⟨y, hy, hyserv⟩ := hcons
  exact ⟨y, hy, hyserv, hsadia y hy hyserv⟩

/-- A morte útil guarda a luz (a forma fraca da preservação). (Auxiliar do laço.) -/
theorem a_morte_util_guarda_alguma_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2)
    (hutil : morteUtil φ S a v) :
    ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y (S ++ [(a, v)]) = true := by
  obtain ⟨y, hy, hyserv, hpar⟩ := hutil
  refine ⟨y, hy, ?_⟩
  rw [serveEspectro2_append]
  have h1 : serveEspectro2 y [(a, v)] = true := by
    unfold serveEspectro2
    rw [List.all_cons, List.all_nil]
    show ((paridade2 y a == v) && true) = true
    rw [hpar]
    simp
  rw [h1]
  simp [hyserv]

/-! ## As medidas -/

/-- A fórmula de uma cláusula: `x₀ ∨ x₁`. -/
def phiUm : CNF 2 := [[⟨0, true⟩, ⟨1, true⟩]]

/-- O eixo das duas variáveis. -/
def eixoUm : Fin 2 → Bool := fun _ => true

/-- ★ Medida 1: na fórmula da medida (duas cláusulas), o lado do poço é INÚTIL. -/
theorem a_medida_o_lado_do_poco_e_inutil :
    ¬ morteUtil phiMedida [] eixoMedida 0 := by
  unfold morteUtil
  decide

/-- ★ Medida 2: na fórmula da medida, o lado oposto é ÚTIL. -/
theorem a_medida_o_lado_oposto_e_util :
    morteUtil phiMedida [] eixoMedida 1 := by
  unfold morteUtil
  decide

/-- ★ Medida 3: na fórmula de uma cláusula, o lado do canto (paridade 0) é ÚTIL (o `(V,V)` serve). -/
theorem a_medida_uma_clausula_o_lado_do_canto_e_util :
    morteUtil phiUm [] eixoUm 0 := by
  unfold morteUtil
  decide

/-- ★ Medida 4: na fórmula de uma cláusula, o lado oposto também é ÚTIL. -/
theorem a_medida_uma_clausula_o_lado_oposto_e_util :
    morteUtil phiUm [] eixoUm 1 := by
  unfold morteUtil
  decide

/-- ★ Medida 5: na fórmula de uma cláusula, NENHUM dos lados é sadio (a `(V,V)` e o canto têm paridades
opostas) — a sadiê é mais forte que o processo pede. -/
theorem a_medida_uma_clausula_nenhum_lado_e_sadio :
    ¬ morteSadia phiUm [] eixoUm 0 ∧ ¬ morteSadia phiUm [] eixoUm 1 := by
  unfold morteSadia
  decide

end TGLExt.AMorteUtil

#print axioms TGLExt.AMorteUtil.a_morte_sadia_e_util
#print axioms TGLExt.AMorteUtil.a_medida_o_lado_oposto_e_util
#print axioms TGLExt.AMorteUtil.a_medida_uma_clausula_nenhum_lado_e_sadio
