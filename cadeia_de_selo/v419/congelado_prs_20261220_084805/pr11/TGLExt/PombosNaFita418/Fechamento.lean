import TGLExt.PombosNaFita418.Reconhecedor
import TGLExt.Fronteira418.PombosFechamento

/-!
# O reconhecedor PHP na fita, sem hipótese (candidato, 19/12/2026)

A máquina dos negativos do Kimi (`negativosPHP_TM2`, em `TGLExt.Fronteira418.NegativosPHP`)
é exatamente a hipótese `M₂` de `reconhecePHP_TM2` (módulo `Reconhecedor`). Com ela:

* ★ `reconhecePHP_naFita : TM2ComputableInPolyTime codificaSoFormula codificaSaida
  reconhecePHP`: uma TM2 polinomial lê **qualquer** fórmula crua na fita e diz se ela é
  literalmente `phpCNF p b` com `b < p`;
* `PHPInput_sse`: pertencer ao subtipo `PHPInput` de `PombosFechamento` é exatamente
  `reconhecePHP f = true`; a promessa do contrato `phpDecide_TM2` passa a ser verificável
  na fita;
* `a_familia_PHP_na_fita`: a família como linguagem, decidida na fita para toda fórmula,
  sem falso positivo (`decideSAT = false`) e completa.

Parede franca, em teorema: `no_subtipo_o_bit_e_constante` (no subtipo PHP o bit público
é sempre `false`). O conteúdo está no reconhecimento, não no bit. Não decide fórmula
fora da família; `AFronteira` segue [OPEN].
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- ★ O reconhecedor PHP na fita, no contrato polinomial do Mathlib, sem hipótese. -/
noncomputable def reconhecePHP_naFita :
    Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida reconhecePHP :=
  reconhecePHP_TM2 negativosPHP_TM2

/-- Pertencer ao subtipo `PHPInput` é ser reconhecido. -/
theorem PHPInput_sse (f : List (List (ℕ × Bool))) :
    (∃ p b : ℕ, b < p ∧ f = aFormulaNaFita (phpCNF p b)) ↔ reconhecePHP f = true := by
  constructor
  · rintro ⟨p, b, hb, rfl⟩
    exact reconhecePHP_da_familia p b hb
  · intro h
    obtain ⟨p, b, hb, he⟩ := dados_de_reconhecePHP f h
    exact ⟨p, b, hb, he.symm⟩

/-- A família PHP como linguagem: decidida na fita para toda fórmula, sem falso positivo
e completa. -/
theorem a_familia_PHP_na_fita :
    Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida reconhecePHP) ∧
      (∀ f, reconhecePHP f = true → decideSAT f = false) ∧
      (∀ p b, b < p → reconhecePHP (aFormulaNaFita (phpCNF p b)) = true) :=
  ⟨⟨reconhecePHP_naFita⟩, decideSAT_de_reconhecePHP, reconhecePHP_da_familia⟩

/-- Parede: no subtipo PHP o bit público é constante. -/
theorem no_subtipo_o_bit_e_constante (v : PHPInput) : decideSAT v.1 = false := by
  obtain ⟨p, b, hb, he⟩ := v.2
  rw [he]
  exact decideSAT_php p b hb

end Fronteira418

#print axioms Fronteira418.reconhecePHP_naFita
#print axioms Fronteira418.PHPInput_sse
#print axioms Fronteira418.a_familia_PHP_na_fita
#print axioms Fronteira418.no_subtipo_o_bit_e_constante
