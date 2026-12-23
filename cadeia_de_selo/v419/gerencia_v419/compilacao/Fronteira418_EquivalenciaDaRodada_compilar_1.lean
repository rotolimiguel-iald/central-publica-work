import TGLExt.Fronteira418.NomePorIteracao
import TGLExt.PolynomialFuelInput
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Reverse


set_option autoImplicit false

/-!
# O produtor polinomial completo da testemunha

O escritor de combustível alimenta o laço concreto. Depois da última rodada,
a fórmula residual é descartada e os bits acumulados são invertidos.
-/

namespace Fronteira418

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open CLRS.Chapter34.Turing.PolyBuilder

/-- A palavra original marcada como dado, e não como saída reciclada. -/
def palavraComoCelulas (M : DecisorCompleto) (w : List Simbolo) :
    List (Sum Simbolo (M.tm.Γ M.tm.k₁)) :=
  w.map Sum.inl

/-- O número de marcas do pacote linear é o comprimento da palavra original. -/
theorem pack_ticks (M : DecisorCompleto) (w : List Simbolo) :
    ticks M.tm (GoalPNP.PolynomialFuelInput.pack Polynomial.X (palavraComoCelulas M w)) =
      w.length := by
  simp [ticks, GoalPNP.PolynomialFuelInput.pack, palavraComoCelulas, List.filter_append]

/-- Os dados do pacote linear são exatamente a palavra original marcada à esquerda. -/
theorem pack_data (M : DecisorCompleto) (w : List Simbolo) :
    (GoalPNP.PolynomialFuelInput.pack Polynomial.X (palavraComoCelulas M w)).filterMap id =
      palavraComoCelulas M w := by
  simp [GoalPNP.PolynomialFuelInput.pack, palavraComoCelulas,
    List.filterMap_append, List.filterMap_map]

/-- O pacote usado como entrada do laço para uma fórmula. -/
noncomputable def empacotaFormula (M : DecisorCompleto) (f : FormulaCrua) :
    List (Option (Sum Simbolo (M.tm.Γ M.tm.k₁))) :=
  GoalPNP.PolynomialFuelInput.pack Polynomial.X (palavraComoCelulas M (codificaSoFormula f))

/-- O laço inteiro já é uma máquina polinomial sobre o pacote da fórmula. -/
noncomputable def loopOutputPoly (M : DecisorCompleto)
    [Fintype (M.tm.Γ M.tm.k₁)] :
    Turing.TM2ComputableInPolyTime (empacotaFormula M) codificaEntrada
      (fun f => (passoParcial decideSAT)^[(codificaSoFormula f).length + 1] (f, [])) where
  tm := machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)
  inputAlphabet := Equiv.refl _
  outputAlphabet := M.outputAlphabet
  time := 2 * Polynomial.X + 2 + (loopBound M).comp (2 * Polynomial.X)
  outputsFun f := by
    let w := codificaSoFormula f
    let packed := GoalPNP.PolynomialFuelInput.pack Polynomial.X (palavraComoCelulas M w)
    have prep := preparedOutputs M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M) packed
    have run := loop_run M w.length (f, [])
    rw [pack_ticks M w, pack_data M w] at prep
    have prep' : StateTransition.EvalsToInTime
        (machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)).step
        (initList (machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)) packed)
        (some (entryLoop M.tm (canonicalFuel M w.length)
          (List.map M.inputAlphabet.invFun (codificaEntrada (f, [])))))
        (2 * packed.length + 2) := by
      simpa [packed, w, canonicalFuel, codificaSoFormula, readSymbol,
        palavraComoCelulas, Function.comp_def] using prep
    have chain := StateTransition.EvalsToInTime.trans
      (machine M.tm Simbolo.sep M.inputAlphabet.invFun (readOutM M)).step
      (2 * packed.length + 2) (loopClock M w.length (f, [])) _ _ _ prep' run
    refine ⟨{ steps := chain.toEvalsTo.steps, evals_in_steps := ?_ }, ?_⟩
    · simpa [empacotaFormula, packed, w, machine,
        GoalPNP.IgnoreCertificate.Cell] using chain.toEvalsTo.evals_in_steps
    have hb := loopClock_le_bound M w.length (f, []) (by simp [w, codificaSoFormula])
    have hb0 : loopClock M w.length (f, []) ≤ (loopBound M).eval (2 * w.length) := by
      simpa [w, codificaSoFormula] using hb
    have hsteps := chain.steps_le_m
    have hlen : packed.length = 2 * w.length := by
      simp [packed, GoalPNP.PolynomialFuelInput.pack, palavraComoCelulas, Nat.two_mul]
    change chain.toEvalsTo.steps ≤
      (2 * Polynomial.X + 2 + (loopBound M).comp (2 * Polynomial.X)).eval packed.length
    have hb' : loopClock M w.length (f, []) ≤
        (loopBound M).eval (2 * packed.length) :=
      hb0.trans (Turing.TM2Comp.Polynomial.eval_mono_nat (by omega))
    have hcost : loopClock M w.length (f, []) + (2 * packed.length + 2) ≤
        2 * packed.length + 2 + (loopBound M).eval (2 * packed.length) := by
      omega
    have heq : 2 * packed.length + 2 + (loopBound M).eval (2 * packed.length) =
        (2 * Polynomial.X + 2 + (loopBound M).comp (2 * Polynomial.X)).eval
          packed.length := by
      simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_ofNat,
        Polynomial.eval_X, Polynomial.eval_comp]
    exact hsteps.trans (hcost.trans_eq heq)

/-- Marca os símbolos originais antes da escrita do combustível. -/
noncomputable def entradaMarcada (M : DecisorCompleto) [Fintype (M.tm.Γ M.tm.k₁)] :
    Turing.TM2ComputableInPolyTime codificaSoFormula id
      (fun f => palavraComoCelulas M (codificaSoFormula f)) := by
  let E := listMap_computableInPolyTime
    (Sum.inl : Simbolo → Sum Simbolo (M.tm.Γ M.tm.k₁))
  exact
    { tm := E.tm
      inputAlphabet := E.inputAlphabet
      outputAlphabet := E.outputAlphabet
      time := E.time
      outputsFun := fun f => by
        simpa only [id_eq, palavraComoCelulas] using E.outputsFun (codificaSoFormula f) }

/-- A escrita de combustível vista como uma máquina identidade sobre fórmulas. -/
noncomputable def escritorParaFormula (M : DecisorCompleto)
    [Fintype (M.tm.Γ M.tm.k₁)] :
    Turing.TM2ComputableInPolyTime codificaSoFormula (empacotaFormula M) id := by
  let W := GoalPNP.PolynomialFuelInput.writer (Sum Simbolo (M.tm.Γ M.tm.k₁)) Polynomial.X
  let C := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch (entradaMarcada M) W
  let M0 : Turing.TM2ComputableInPolyTime codificaSoFormula id
      (GoalPNP.PolynomialFuelInput.pack Polynomial.X ∘
        fun f => palavraComoCelulas M (codificaSoFormula f)) := Classical.choice C
  exact
    { tm := M0.tm
      inputAlphabet := M0.inputAlphabet
      outputAlphabet := M0.outputAlphabet
      time := M0.time
      outputsFun := fun f => by
        simpa only [empacotaFormula, Function.comp_apply, id_eq] using M0.outputsFun f }

/-- O leitor usa uma consulta a mais que o comprimento da fórmula codificada. -/
noncomputable def leitorEstendido (f : FormulaCrua) : List Bool :=
  oNome decideSAT ((codificaSoFormula f).length + 1) f

/-- As consultas extras não prejudicam a correção da testemunha. -/
theorem leitorEstendido_certo (f : FormulaCrua) (hf : satisfazivel f) :
    verificaNaFita f (leitorEstendido f) = true := by
  apply o_sentido_constroi_o_nome ((codificaSoFormula f).length + 1) f
  · intro C hC p hp
    have hi := indice_na_fita f hC hp
    have hn : nomesDaFita f ≤ (codificaSoFormula f).length := by
      simp [nomesDaFita, codificaSoFormula, codificaEntrada, codificaBits]
    omega
  · simpa [decideSAT] using hf

/-- O estado final produzido pela composição do escritor com o laço. -/
noncomputable def estadoFinalPoly (M : DecisorCompleto)
    [Fintype (M.tm.Γ M.tm.k₁)] :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaEntrada
      (fun f => (passoParcial decideSAT)^[(codificaSoFormula f).length + 1] (f, [])) := by
  let C := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    (escritorParaFormula M) (loopOutputPoly M)
  simpa only [Function.comp_id] using Classical.choice C

/-- O produtor polinomial do Nome, condicionado à máquina da rodada. -/
noncomputable def produtorNome (M : DecisorCompleto)
    [Fintype (M.tm.Γ M.tm.k₁)] :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaBits leitorEstendido := by
  let B := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    (estadoFinalPoly M) bitsDaEntrada
  let R := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    (Classical.choice B) (reverse_computableInPolyTime (Γ := Simbolo))
  let N0 := Classical.choice R
  exact
    { tm := N0.tm
      inputAlphabet := N0.inputAlphabet
      outputAlphabet := N0.outputAlphabet
      time := N0.time
      outputsFun := fun f => by
        have run := N0.outputsFun f
        simp only [Function.comp_apply, id_eq] at run
        rw [bits_iterate_reverse] at run
        simpa [leitorEstendido, codificaBits, List.map_reverse] using run }

/-- A fórmula e o Nome estendido como uma única palavra. -/
noncomputable def formulaENomeEstendidoComoPalavra (M : DecisorCompleto)
    [Fintype (M.tm.Γ M.tm.k₁)] :
    Turing.TM2ComputableInPolyTime codificaSoFormula id
      (fun f => codificaSoFormula f ++ codificaBits (leitorEstendido f)) := by
  let N := produtorNome M
  let N' : Turing.TM2ComputableInPolyTime codificaSoFormula id
      (fun f => codificaBits (leitorEstendido f)) :=
    { tm := N.tm
      inputAlphabet := N.inputAlphabet
      outputAlphabet := N.outputAlphabet
      time := N.time
      outputsFun := fun f => by simpa only [id_eq] using N.outputsFun f }
  exact fixedPairSameInputConcat_computableInPolyTime
    encodeSimbolo decodeSimbolo decode_encodeSimbolo formulaComoPalavra N'

/-- O escritor completo do par fórmula–testemunha, ainda condicionado à rodada. -/
noncomputable def escritorEstendido (M : DecisorCompleto)
    [Fintype (M.tm.Γ M.tm.k₁)] :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaEntrada
      (fun f => (f, leitorEstendido f)) := by
  let J := formulaENomeEstendidoComoPalavra M
  have hsemantic (f : FormulaCrua) :
      codificaSoFormula f ++ codificaBits (leitorEstendido f) =
        codificaEntrada (f, leitorEstendido f) := by
    simp [codificaSoFormula, codificaEntrada, codificaBits, List.append_assoc]
  exact
    { tm := J.tm
      inputAlphabet := J.inputAlphabet
      outputAlphabet := J.outputAlphabet
      time := J.time
      outputsFun := fun f => by
        have run := J.outputsFun f
        simp only [id_eq] at run
        rw [hsemantic] at run
        exact run }

/-- Fecho condicional: a máquina da rodada continua sendo a hipótese computacional.
Não há aqui uma prova não condicional de `AFronteira`, pois `M` já executa
`passoParcial decideSAT`. -/
theorem a_fronteira_se_a_rodada_for_dada (M : DecisorCompleto)
    [Fintype (M.tm.Γ M.tm.k₁)] : AFronteira :=
  Fronteira418.QWEN.a_escrita_e_a_fronteira.mp
    (Fronteira418.QWEN.a_escrita_do_leitor_fecha
      leitorEstendido leitorEstendido_certo (escritorEstendido M))

end Fronteira418

#print axioms Fronteira418.loopOutputPoly
#print axioms Fronteira418.escritorParaFormula
#print axioms Fronteira418.leitorEstendido_certo
#print axioms Fronteira418.produtorNome
#print axioms Fronteira418.escritorEstendido
#print axioms Fronteira418.a_fronteira_se_a_rodada_for_dada



set_option autoImplicit false

/-!
# A rodada polinomial não é uma hipótese mais fraca que a fronteira

A autoredutibilidade fornece as duas direções. Portanto, instanciar a máquina
da rodada é exatamente o trabalho que resta para obter `AFronteira`; a montagem
posterior não elimina essa hipótese.
-/

namespace Fronteira418

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome

/-- Uma decisão polinomial produz a rodada; uma rodada polinomial produz a fronteira. -/
theorem a_fronteira_equivale_a_rodada :
    AFronteira ↔ Nonempty DecisorCompleto := by
  constructor
  · rintro ⟨D⟩
    exact ⟨maquinaDaRodadaConcreta D⟩
  · rintro ⟨M⟩
    letI : Fintype (M.tm.Γ M.tm.k₁) :=
      Fintype.ofEquiv Simbolo M.outputAlphabet.symm
    exact a_fronteira_se_a_rodada_for_dada M

end Fronteira418

#print axioms Fronteira418.a_fronteira_equivale_a_rodada
