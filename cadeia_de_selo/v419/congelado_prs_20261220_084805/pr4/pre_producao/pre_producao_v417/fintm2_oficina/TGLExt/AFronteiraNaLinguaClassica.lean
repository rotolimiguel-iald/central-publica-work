import Mathlib

/-! MOLDE DA OFICINA (só para a compilação rápida; NÃO vai ao kernel): cópia literal das
definições do kernel de que os módulos da oficina dependem. -/

namespace TGLExt.APonteAoTM2

def verificaNaFita (φf : List (List (ℕ × Bool))) (bits : List Bool) : Bool :=
  φf.all fun C => C.any fun p => (bits[p.1]? == some p.2)

inductive Simbolo where
  | tick | litT | litF | fimC | fimF | sep | um | zero
  deriving DecidableEq, Fintype

def codificaLiteral (p : ℕ × Bool) : List Simbolo :=
  (if p.2 then Simbolo.litT else Simbolo.litF) :: List.replicate p.1 Simbolo.tick

def codificaClausula (C : List (ℕ × Bool)) : List Simbolo :=
  C.flatMap codificaLiteral ++ [Simbolo.fimC]

def codificaFormula (φf : List (List (ℕ × Bool))) : List Simbolo :=
  φf.flatMap codificaClausula ++ [Simbolo.fimF]

def codificaBits (bits : List Bool) : List Simbolo :=
  bits.map fun b => if b then Simbolo.um else Simbolo.zero

def codificaEntrada (p : List (List (ℕ × Bool)) × List Bool) : List Simbolo :=
  codificaFormula p.1 ++ [Simbolo.sep] ++ codificaBits p.2

def codificaSaida (b : Bool) : List Bool := [b]

end TGLExt.APonteAoTM2

namespace TGLExt.AFronteiraNaLinguaClassica

open TGLExt.APonteAoTM2

def codificaSoFormula (f : List (List (ℕ × Bool))) : List Simbolo := codificaEntrada (f, [])

def satisfazivel (f : List (List (ℕ × Bool))) : Prop := ∃ bs : List Bool, verificaNaFita f bs = true

open Classical in
noncomputable def decideSAT (f : List (List (ℕ × Bool))) : Bool := decide (satisfazivel f)

def AFronteira : Prop :=
  Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)

end TGLExt.AFronteiraNaLinguaClassica
