import TGLExt.Fronteira418.PombosPipelineTM2
import TGLExt.CLRSLean.Chapter_34.Section_34_4_NP_Completeness_Proofs.PolyBuilder.UnaryIndex

/-!
# O relógio `p·b` e os índices das variáveis PHP

O laço duplo verificado emite uma unidade para cada par cujo primeiro marcador
é um pombo (`false`) e cujo segundo é um buraco (`true`). Na entrada marcada,
o relógio tem exatamente `p·b` unidades. A composição com o serializador unário
produz os índices `0, ..., p·b-1` por uma única TM2 polinomial.
-/
set_option autoImplicit false
noncomputable section

namespace Fronteira418

open CLRS.Chapter34.Turing.PolyBuilder

/-- Emite uma unidade somente no cruzamento pombo–buraco. -/
def produtoPHPBody : LoopBody (Bool × Bool) Unit where
  emit
    | (false, true) => [()]
    | _ => []
  cost _ := 1
  emit_length_le_cost pair := by
    rcases pair with ⟨pombo, buraco⟩
    cases pombo <;> cases buraco <;> simp

/-- Relógio do produto das duas contagens marcadas. -/
def relogioProdutoPHP (input : List Bool) : List Unit :=
  nestedLoopOutput produtoPHPBody input

/-- O relógio é uma TM2 polinomial concreta. -/
noncomputable def relogioProdutoPHP_TM2 :
    Turing.TM2ComputableInPolyTime id id relogioProdutoPHP := by
  change Turing.TM2ComputableInPolyTime id id (nestedLoopOutput produtoPHPBody)
  exact nestedLoop_computableInPolyTime produtoPHPBody

private theorem linhaProduto_length (pombo : Bool) (input : List Bool) :
    (input.flatMap fun buraco => produtoPHPBody.emit (pombo, buraco)).length =
      if !pombo then (input.filter id).length else 0 := by
  induction input with
  | nil => cases pombo <;> rfl
  | cons buraco buracos ih =>
      simp only [List.length_flatMap] at ih
      simp [produtoPHPBody] at ih
      cases pombo <;> cases buraco <;> simp [produtoPHPBody, ih]

private theorem produto_flatMap_length (outerInput innerInput : List Bool) :
    (outerInput.flatMap fun pombo =>
      innerInput.flatMap fun buraco => produtoPHPBody.emit (pombo, buraco)).length =
      (outerInput.filter fun bit => !bit).length * (innerInput.filter id).length := by
  induction outerInput with
  | nil => simp
  | cons pombo pombos ih =>
      simp only [List.flatMap_cons, List.length_append, linhaProduto_length, ih]
      cases pombo <;> simp [Nat.add_mul] ; omega

/-- A contagem geral do laço duplo é o produto dos dois filtros. -/
theorem relogioProdutoPHP_length (input : List Bool) :
    (relogioProdutoPHP input).length =
      (input.filter fun bit => !bit).length * (input.filter id).length := by
  exact produto_flatMap_length input input

/-- Na entrada `p` pombos e `b` buracos, o relógio tem exatamente `p·b`. -/
theorem relogioProdutoPHP_marcadosPHP (p b : ℕ) :
    (relogioProdutoPHP (marcadosPHP p b)).length = p * b := by
  rw [relogioProdutoPHP_length]
  simp [marcadosPHP]

/-- A corrente de índices de todas as variáveis. -/
def indicesVariaveisPHP (input : List Bool) : List Bool :=
  unaryIndexStream (relogioProdutoPHP input).length

/-- Uma TM2 polinomial produz todos os índices depois de calcular o produto. -/
noncomputable def indicesVariaveisPHP_TM2 :
    Turing.TM2ComputableInPolyTime id id indicesVariaveisPHP := by
  let composed := Turing.TM2Comp.TM2ComputableInPolyTime.comp_scratch
    relogioProdutoPHP_TM2 unaryIndexStream_computableInPolyTime
  change Turing.TM2ComputableInPolyTime id id
    (fun input => unaryIndexStream (relogioProdutoPHP input).length)
  exact Classical.choice composed

/-- Na família marcada, a saída é a corrente canônica de `p·b` índices. -/
theorem indicesVariaveisPHP_marcadosPHP (p b : ℕ) :
    indicesVariaveisPHP (marcadosPHP p b) = unaryIndexStream (p * b) := by
  simp [indicesVariaveisPHP, relogioProdutoPHP_marcadosPHP]

end Fronteira418

#print axioms Fronteira418.relogioProdutoPHP_TM2
#print axioms Fronteira418.relogioProdutoPHP_length
#print axioms Fronteira418.relogioProdutoPHP_marcadosPHP
#print axioms Fronteira418.indicesVariaveisPHP_TM2
#print axioms Fronteira418.indicesVariaveisPHP_marcadosPHP
