import TGLExt.Fronteira418.LoopBound
import TGLExt.Fronteira418.FiltrosDaResposta

set_option autoImplicit false

/-!
# O Nome produzido pelo laço e a projeção dos bits
-/

namespace Fronteira418

open Turing TGLExt.APonteAoTM2 TGLExt.PonteCookLevin
open TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open CLRS.Chapter34.Turing.PolyBuilder

/-- A pilha final invertida é exatamente `oNome`, com o acumulador inicial. -/
theorem bits_iterate_reverse (σ : FormulaCrua → Bool) (n : ℕ)
    (f : FormulaCrua) (rev : List Bool) :
    ((passoParcial σ)^[n] (f, rev)).2 = (oNome σ n f).reverse ++ rev := by
  induction n generalizing f rev with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply, ih]
    simp [passoParcial, consultaParcial, oNome, List.reverse_cons, List.append_assoc]

/-- A projeção polinomial dos bits de uma entrada fórmula–testemunha. -/
noncomputable def bitsDaEntrada :
    Turing.TM2ComputableInPolyTime codificaEntrada id (fun p => codificaBits p.2) := by
  let B := boundedLoop_computableInPolyTime corpoSoBits
  exact
    { tm := B.tm
      inputAlphabet := B.inputAlphabet
      outputAlphabet := B.outputAlphabet
      time := B.time
      outputsFun := fun p => by
        simpa only [corpoSoBits, soBits_entrada, id_eq] using
          B.outputsFun (codificaEntrada p) }

/-- A carga, com sua configuração completa e seu relógio explícito. -/
noncomputable def preparedOutputs {γ : Type} [Fintype γ]
    (R : FinTM2) [Fintype (R.Γ R.k₁)]
    (fallback : γ) (readIn : γ → R.Γ R.k₀) (readOut : R.Γ R.k₁ → R.Γ R.k₀)
    (packed : List (Option (Sum γ (R.Γ R.k₁)))) :
    StateTransition.EvalsToInTime (machine R fallback readIn readOut).step
      (initList (machine R fallback readIn readOut) packed)
      (some (entryLoop R
        (List.replicate (ticks R packed) (some (Sum.inl fallback)))
        ((packed.filterMap id).map (readSymbol R readIn readOut))))
      (2 * packed.length + 2) := by
  refine ⟨⟨2 * packed.length + 2, prepared R fallback readIn readOut packed⟩, Nat.le_refl _⟩

end Fronteira418

#print axioms Fronteira418.bits_iterate_reverse
#print axioms Fronteira418.bitsDaEntrada
#print axioms Fronteira418.preparedOutputs
