import BootstrapReadableState

set_option autoImplicit false

/-!
An effective distinction between a recorded attempt and a closed refutation.
The test inspects the current spectrum and pending stack, not SAT. Its
soundness is proved for records of the exact reachable bootstrap history.
No bound on the number of closed records is assumed or concluded.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.ODentroOuMorto
open TGLExt.OSinalDeRetorno

def recordIsInside {n : ℕ} (S : Espectro2 n) (p : Espectro2 n × Literal n) : Bool :=
  decide ((p.1 ++ [(mascaraDeLiteral p.2, valorDeLiteral p.2)]) <+: S)

theorem recordIsInside_spec {n : ℕ} (S : Espectro2 n)
    (p : Espectro2 n × Literal n) :
    recordIsInside S p = true ↔ dentroDoPonto S p := by
  simp [recordIsInside, dentroDoPonto]

/-- A closed record is outside both the current branch and every pending one. -/
def recordIsClosed {n : ℕ} (c : Config n) (p : Espectro2 n × Literal n) : Bool :=
  !recordIsInside c.esp p && !(c.pilha.any (fun S => recordIsInside S p))

theorem recordIsClosed_spec {n : ℕ} (c : Config n)
    (p : Espectro2 n × Literal n) :
    recordIsClosed c p = true ↔
      ¬ dentroDoPonto c.esp p ∧ ∀ S ∈ c.pilha, ¬ dentroDoPonto S p := by
  simp [recordIsClosed, Bool.and_eq_true,
    Bool.eq_false_iff, List.any_eq_true, recordIsInside_spec]

/-- The historical soundness condition holds on every reached state, including
negative instances. The classical case split is proof-side, not a test in code. -/
theorem reachable_book_is_sound {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c) :
    livroSadio φ c.esp c.pilha c.livro := by
  classical
  by_cases hsat : SAT φ
  · have h := readRun_invariant φ (initialConfig φ)
      (o_estado_inicial_tem_luz φ hsat) k
    rw [hr] at h
    exact h.sadio
  · intro p _
    right; right
    intro h
    obtain ⟨y, hy, _⟩ := h
    exact hsat ⟨y, (custoCNF_zero_sse φ y).mp hy⟩

/-- A completed entry certifies exclusion of its branch. An entry which is
only attempted or pending cannot pass this test. -/
theorem closed_record_refutes_branch {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c)
    (p : Espectro2 n × Literal n) (hp : p ∈ c.livro)
    (hc : recordIsClosed c p = true) : mortoNoPonto φ p := by
  have hs := reachable_book_is_sound φ k c hr p hp
  have hn := (recordIsClosed_spec c p).mp hc
  rcases hs with h | ⟨S, hS, h⟩ | h
  · exact (hn.1 h).elim
  · exact (hn.2 S hS h).elim
  · exact h

def closedRecords {n : ℕ} (c : Config n) : List (Espectro2 n × Literal n) :=
  c.livro.filter (recordIsClosed c)

theorem closedRecords_are_refutations {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (hr : readRun φ (initialConfig φ) k = .inl c) :
    ∀ p ∈ closedRecords c, mortoNoPonto φ p := by
  intro p hp
  have h := List.mem_filter.mp hp
  exact closed_record_refutes_branch φ k c hr p h.1 h.2

#print axioms recordIsInside
#print axioms recordIsClosed
#print axioms recordIsClosed_spec
#print axioms reachable_book_is_sound
#print axioms closed_record_refutes_branch
#print axioms closedRecords
#print axioms closedRecords_are_refutations

-- These three finite configurations exercise the status test, not SAT.
-- Expected: current=false, pending=false, closed=true.
#eval
  let l : Literal 1 := ⟨0, true⟩
  let p : Espectro2 1 × Literal 1 := ([], l)
  let S : Espectro2 1 := [(mascaraDeLiteral l, valorDeLiteral l)]
  let active : Config 1 := ⟨S, fun _ => true, [], [p]⟩
  let pending : Config 1 := ⟨[], fun _ => false, [S], [p]⟩
  let closed : Config 1 := ⟨[], fun _ => false, [], [p]⟩
  [recordIsClosed active p, recordIsClosed pending p, recordIsClosed closed p]

end TGLExt.BootstrapReadStep
