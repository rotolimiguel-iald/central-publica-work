import BootstrapPointRead

set_option autoImplicit false

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro TGLExt.AMorteEARessurreicao
open TGLExt.OSolverGF2 TGLExt.OSinalDeRetorno TGLExt.OLivroConsultado
open TGLExt.ODentroOuMorto TGLExt.OFechoDoCampo TGLExt.OCustoDoProcesso
open TGLExt.OAlgoritmoPenP TGLExt.APodaFechaOContorno

/-- Propriedade estrutural, sem supor SAT nem receber um certificado da fórmula. -/
def readableSpectrum {n : ℕ} (S : Espectro2 n) : Prop :=
  soLiterais S ∧ ∃ y : Fin n → Bool, serveEspectro2 y S = true

def readableConfig {n : ℕ} (c : Config n) : Prop :=
  readableSpectrum c.esp ∧ ∀ S ∈ c.pilha, readableSpectrum S

theorem closure_consistent {n : ℕ} (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n),
      (∃ y : Fin n → Bool, serveEspectro2 y S = true) →
      ∃ y : Fin n → Bool, serveEspectro2 y (fechoDoCampo φ fuel S) = true := by
  intro fuel
  induction fuel with
  | zero => intro S h; exact h
  | succ f ih =>
    intro S h
    unfold fechoDoCampo
    split
    · exact h
    · rename_i l hl
      obtain ⟨C, _, hC⟩ := passoNoCampo_mem S φ l hl
      exact ih _ (a_porta_limpa_mantem_a_casa S l h (passoDePropagacao_nova S C l hC))

theorem initial_readable {n : ℕ} (φ : CNF n) : readableConfig (initialConfig φ) := by
  constructor
  · constructor
    · exact fecho_so_literais φ (n + 2) [] (by simp [soLiterais])
    · exact closure_consistent φ (n + 2) [] ⟨fun _ => false, rfl⟩
  · simp [initialConfig]

theorem readable_append {n : ℕ} (S : Espectro2 n) (l : Literal n)
    (h : readableSpectrum S) (hr : retornoUtil S l = true) :
    readableSpectrum (S ++ [(mascaraDeLiteral l, valorDeLiteral l)]) := by
  constructor
  · intro e he
    rcases List.mem_append.mp he with he | he
    · exact h.1 e he
    · simp only [List.mem_singleton] at he
      exact ⟨l, he⟩
  · exact a_porta_limpa_mantem_a_casa S l h.2 hr

theorem step_preserves_readable {n : ℕ} (φ : CNF n) (c next : Config n)
    (hc : readableConfig c) (h : readStep φ c = .inl next) : readableConfig next := by
  have hs := (readStep_next_iff φ c next).mp h
  unfold passoMaquina at hs
  dsimp only at hs
  split at hs
  · cases hs
  · split at hs
    · cases hs
    · rename_i C hC
      split at hs
      · split at hs
        · cases hs
        · rename_i S rest hstack
          cases hs
          constructor
          · exact hc.2 S (by simp [hstack])
          · intro E hE
            exact hc.2 E (by simp [hstack, hE])
      · split at hs
        · rename_i l hl
          cases hs
          have hm := o_melhor_de_mem φ c.esp _ l hl
          have hr : retornoUtil c.esp l = true :=
            retornoUtil_das_limpas φ c.esp C l (List.mem_filter.mp hm).1
          constructor
          · exact readable_append c.esp l hc.1 hr
          · intro S hS
            rcases List.mem_cons.mp hS with hS | hS
            · subst S; exact hc.1
            · exact hc.2 S hS
        · cases hs

theorem reachable_readable {n : ℕ} (φ : CNF n) (k : ℕ) (c : Config n)
    (h : readRun φ (initialConfig φ) k = .inl c) : readableConfig c := by
  induction k generalizing c with
  | zero =>
    simp only [readRun_zero, Sum.inl.injEq] at h
    subst c
    exact initial_readable φ
  | succ k ih =>
    rw [readRun_succ] at h
    cases hm : readRun φ (initialConfig φ) k with
    | inr b => simp [hm, advanceRead] at h
    | inl middle =>
      have hs : readStep φ middle = .inl c := by simpa [hm, advanceRead] using h
      exact step_preserves_readable φ middle c (ih middle hm) hs

/-- A reconstrução direta vale em toda execução, inclusive nas fórmulas sem solução. -/
theorem reachable_reconstruction {n : ℕ} (φ : CNF n) (k : ℕ) (c : Config n)
    (h : readRun φ (initialConfig φ) k = .inl c) :
    ressurreicaoConstrutiva c.esp = pointFromInscription c.esp ∧
      ∀ S ∈ c.pilha, ressurreicaoConstrutiva S = pointFromInscription S := by
  have hc := reachable_readable φ k c h
  exact ⟨reconstruction_eq_inscription c.esp hc.1.1 hc.1.2,
    fun S hS => reconstruction_eq_inscription S (hc.2 S hS).1 (hc.2 S hS).2⟩

#print axioms closure_consistent
#print axioms initial_readable
#print axioms readable_append
#print axioms step_preserves_readable
#print axioms reachable_readable
#print axioms reachable_reconstruction

end TGLExt.BootstrapReadStep
