import BootstrapReturnBridge

set_option autoImplicit false
set_option maxHeartbeats 1600000

/-!
Concrete finite-alphabet serialization of the historical book. The size bound
counts every record. It does not assume that the number of records is small.
-/

namespace TGLExt.BootstrapTM2Realization

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.ODentroOuMorto
open TGLExt.BootstrapReadStep TGLExt.APonteAoTM2

/-- A step retains old records or adds the spectrum at which it was taken. -/
theorem book_entry_predecessor {n : ℕ} (φ : CNF n) (c d : Config n)
    (h : readStep φ c = .inl d) (p : Espectro2 n × Literal n)
    (hp : p ∈ d.livro) : p ∈ c.livro ∨ p.1 = c.esp := by
  rcases c with ⟨S, x, stack, book⟩
  unfold readStep at h
  dsimp only at h
  split at h
  · cases h
  · split at h
    · cases h
    · split at h
      · cases stack with
        | nil => cases h
        | cons top rest =>
          cases h
          exact Or.inl hp
      · split at h
        · cases h
          rcases List.mem_cons.mp hp with rfl | hp
          · exact Or.inr rfl
          · exact Or.inl hp
        · cases h

/-- Every historical spectrum was once current, so its materialized size is
bounded even when the whole history has no polynomial bound yet. -/
theorem reachable_book_frame_length_le_n {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (h : readRun φ (initialConfig φ) k = .inl c) :
    ∀ p ∈ c.livro, p.1.length ≤ n := by
  induction k generalizing c with
  | zero =>
    simp only [readRun_zero, Sum.inl.injEq] at h
    subst c
    simp [initialConfig]
  | succ k ih =>
    rw [readRun_succ] at h
    cases hm : readRun φ (initialConfig φ) k with
    | inr b => simp [hm, advanceRead] at h
    | inl middle =>
      have hs : readStep φ middle = .inl c := by
        simpa [hm, advanceRead] using h
      intro p hp
      rcases book_entry_predecessor φ middle c hs p hp with hp | he
      · exact ih middle hm p hp
      · rw [he]
        exact reachable_spectrum_length_le_n φ middle k hm

/-- A record contains the actual literal, its spectrum and an external frame
delimiter. Input-dependent data are symbols, not controller states. -/
def encodeBookRecord {n : ℕ} (p : Espectro2 n × Literal n) : List CelulaB :=
  celulas (codificaLiteral (p.2.var.val, p.2.pos) ++
    [Simbolo.sep] ++ encodeSpectrum p.1) ++ [CelulaB.fimQuadro]

def encodeBook {n : ℕ} (book : List (Espectro2 n × Literal n)) : List CelulaB :=
  book.flatMap encodeBookRecord

theorem encodeBookRecord_length {n : ℕ} (p : Espectro2 n × Literal n) :
    (encodeBookRecord p).length = p.1.length * (n + 2) + p.2.var.val + 3 := by
  simp only [encodeBookRecord, celulas, List.length_append, List.length_map,
    codificaLiteral, List.length_cons, List.length_replicate,
    List.length_nil, encodeSpectrum_length]
  omega

theorem encodeBook_length_bound {n : ℕ} (book : List (Espectro2 n × Literal n))
    (h : ∀ p ∈ book, p.1.length ≤ n) :
    (encodeBook book).length ≤ book.length * (n * (n + 2) + n + 2) := by
  induction book with
  | nil => simp [encodeBook]
  | cons p rest ih =>
    have hp := h p (by simp)
    have hr := ih (fun q hq => h q (List.mem_cons_of_mem p hq))
    have hv := p.2.var.isLt
    have hm := Nat.mul_le_mul_right (n + 2) hp
    change (encodeBookRecord p ++ encodeBook rest).length ≤ _
    rw [List.length_append, encodeBookRecord_length, List.length_cons, Nat.succ_mul]
    omega

theorem reachable_book_encoding_bound {n : ℕ} (φ : CNF n) (k : ℕ)
    (c : Config n) (h : readRun φ (initialConfig φ) k = .inl c) :
    (encodeBook c.livro).length ≤ c.livro.length * (n * (n + 2) + n + 2) :=
  encodeBook_length_bound c.livro (reachable_book_frame_length_le_n φ k c h)

#print axioms book_entry_predecessor
#print axioms reachable_book_frame_length_le_n
#print axioms encodeBookRecord
#print axioms encodeBook
#print axioms encodeBookRecord_length
#print axioms encodeBook_length_bound
#print axioms reachable_book_encoding_bound

end TGLExt.BootstrapTM2Realization
