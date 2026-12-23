import TGLExt.Fronteira418.NCompleto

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
