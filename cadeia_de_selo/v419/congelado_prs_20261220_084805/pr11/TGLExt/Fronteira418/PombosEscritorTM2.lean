import TGLExt.Fronteira418.PombosTradutor
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.Macros

/-!
# O escritor dos tokens do poço, como TM2 polinomial

O macro verificado `boundedLoop_computableInPolyTime` compila um corpo local que
emite um bloco de pombo para `false` e um clique de buraco para `true`.
Na entrada `p` marcadores negativos seguidos de `b` positivos, a saída é
exatamente `tokensPoco p b`.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open CLRS.Chapter34.Turing.PolyBuilder

/-- Corpo local do escritor de tokens. -/
def corpoTokens : LoopBody Bool TokPoco where
  emit := fun bit => if bit then [TokPoco.cliqueBuraco] else [TokPoco.blocoPombo]
  cost := fun _ => 1
  emit_length_le_cost := by intro bit; cases bit <;> simp

/-- O algoritmo que o macro executa. -/
def escreveTokens (input : List Bool) : List TokPoco := input.flatMap corpoTokens.emit

/-- O escritor é uma TM2 concreta, polinomial no contrato do Mathlib. -/
def escreveTokens_TM2 : Turing.TM2ComputableInPolyTime id id escreveTokens := by
  change Turing.TM2ComputableInPolyTime id id
    (fun input : List Bool => input.flatMap corpoTokens.emit)
  exact boundedLoop_computableInPolyTime corpoTokens

/-- A entrada unária que marca `p` pombos e `b` buracos. -/
def marcadosPHP (p b : ℕ) : List Bool := List.replicate p false ++ List.replicate b true

theorem escreve_pombos : ∀ p : ℕ, escreveTokens (List.replicate p false) = tokensPombos p := by
  intro p
  induction p with
  | zero => rfl
  | succ p ih =>
    simp [escreveTokens, corpoTokens, tokensPombos, List.replicate_succ,
      List.flatMap_cons]
    change escreveTokens (List.replicate p false) = tokensPombos p
    exact ih

theorem escreve_buracos : ∀ b : ℕ, escreveTokens (List.replicate b true) = tokensBuracos b := by
  intro b
  induction b with
  | zero => rfl
  | succ b ih =>
    simp [escreveTokens, corpoTokens, tokensBuracos, List.replicate_succ,
      List.flatMap_cons]
    change escreveTokens (List.replicate b true) = tokensBuracos b
    exact ih

/-- A saída da TM2 sobre a entrada marcada é a palavra esperada pelo poço. -/
theorem escreveTokens_marcadosPHP (p b : ℕ) :
    escreveTokens (marcadosPHP p b) = tokensPoco p b := by
  simp [escreveTokens, marcadosPHP, List.flatMap_append, tokensPoco]
  change escreveTokens (List.replicate p false) ++ escreveTokens (List.replicate b true) =
    tokensPombos p ++ tokensBuracos b
  rw [escreve_pombos, escreve_buracos]

/-- O tamanho da entrada marcada é `p+b`. -/
theorem marcadosPHP_length (p b : ℕ) : (marcadosPHP p b).length = p + b := by
  simp [marcadosPHP]

end Fronteira418

#print axioms Fronteira418.corpoTokens
#print axioms Fronteira418.escreveTokens
#print axioms Fronteira418.escreveTokens_TM2
#print axioms Fronteira418.escreveTokens_marcadosPHP
#print axioms Fronteira418.marcadosPHP_length
