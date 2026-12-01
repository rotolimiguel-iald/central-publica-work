import TGLExt.ODentroOuMorto

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
Sonda da ORDEM-011 r2: a leitura e a transição são uma única operação.
Refinamento semântico do bootstrap v415, ainda sem realização ou cota TM2.
Não altera os cinco alvos nem os bytes da candidata oficial.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OPassoFiel
open TGLExt.AparedeDoPassoIngenuo TGLExt.OSolverGF2
open TGLExt.OSinalDeRetorno
open TGLExt.APodaFechaOContorno TGLExt.OLivroConsultado
open TGLExt.OAlgoritmoPenP TGLExt.ODentroOuMorto TGLExt.OFechoDoCampo

/-- Um resultado terminal ou o próximo estado. Os dados variáveis permanecem no estado. -/
abbrev ReadStep (n : ℕ) := Sum (Config n) Bool

/-- A mesma descida é lida uma vez; o terminal guarda a resposta que `passoMaquina` apaga. -/
def readStep {n : ℕ} (φ : CNF n) (c : Config n) : ReadStep n :=
  let w := (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2
  if custoCNF φ w = 0 then .inr true
  else
    match primeiraSemPar φ w with
    | none => .inr false
    | some C =>
      match limpasNoveisDe φ c.livro c.esp C with
      | [] =>
        match c.pilha with
        | [] => .inr false
        | S₁ :: pilha₁ => .inl ⟨S₁, ressurreicaoConstrutiva S₁, pilha₁, c.livro⟩
      | novas =>
        match oMelhorDe φ c.esp novas with
        | some l => .inl ⟨c.esp ++ [(mascaraDeLiteral l, valorDeLiteral l)],
            ressurreicaoConstrutiva (c.esp ++ [(mascaraDeLiteral l, valorDeLiteral l)]),
            c.esp :: c.pilha, (c.esp, l) :: c.livro⟩
        | none => .inr false

/-- Esquecer a resposta terminal recupera exatamente o passo já selado. -/
def eraseResult {n : ℕ} : ReadStep n → Option (Config n)
  | .inl c => some c
  | .inr _ => none

theorem readStep_erases_to_bootstrap {n : ℕ} (φ : CNF n) (c : Config n) :
    eraseResult (readStep φ c) = passoMaquina φ c := by
  unfold readStep passoMaquina
  dsimp only
  split
  · rfl
  · split
    · simp_all [eraseResult]
    · split
      · split <;> simp_all [eraseResult]
      · split <;> simp_all [eraseResult]

theorem readStep_next_iff {n : ℕ} (φ : CNF n) (c c' : Config n) :
    readStep φ c = .inl c' ↔ passoMaquina φ c = some c' := by
  rw [← readStep_erases_to_bootstrap]
  cases h : readStep φ c <;> simp [eraseResult]

theorem readStep_preserves_light {n : ℕ} (φ : CNF n) (c c' : Config n)
    (hI : EstadoDaLuzComLivro φ c) (h : readStep φ c = .inl c') :
    EstadoDaLuzComLivro φ c' :=
  a_manutencao φ c hI c' ((readStep_next_iff φ c c').mp h)

theorem readStep_true_iff_zero {n : ℕ} (φ : CNF n) (c : Config n) :
    readStep φ c = .inr true ↔
      custoCNF φ (descerGenerico passoFiel φ c.esp φ.length ([], c.ponto)).2 = 0 := by
  unfold readStep
  dsimp only
  split
  · simp_all
  · split
    · simp_all
    · split
      · split <;> simp_all
      · split <;> simp_all

theorem readStep_true_is_sound {n : ℕ} (φ : CNF n) (c : Config n)
    (h : readStep φ c = .inr true) : SAT φ := by
  exact ⟨_, (custoCNF_zero_sse φ _).mp ((readStep_true_iff_zero φ c).mp h)⟩

/-- O terminal negativo é impossível sob o invariante da luz; falta de combustível não é usada. -/
theorem readStep_false_excludes_light {n : ℕ} (φ : CNF n) (c : Config n)
    (hI : EstadoDaLuzComLivro φ c) (h : readStep φ c = .inr false) : False := by
  rcases c with ⟨S, x, stack, book⟩
  unfold readStep at h
  dsimp only at h
  split at h
  · cases h
  · rename_i hcost
    split at h
    · rename_i hclause
      have hex := a_primeira_sem_par_existe φ _ hcost
      simp [hclause] at hex
    · rename_i C hclause
      split at h
      · rename_i hnew
        cases stack with
        | nil => exact o_terminal_impossivel φ S x book hI ⟨hcost, C, hclause, hnew⟩
        | cons top rest => cases h
      · rename_i novas hnew
        split at h
        · cases h
        · rename_i hbest
          exact hnew (o_melhor_de_none φ S (limpasNoveisDe φ book S C) hbest)

/-- A inscrição da fórmula permanece fora dos dados transitórios da busca. -/
def initialConfig {n : ℕ} (φ : CNF n) : Config n :=
  let S := fechoDoCampo φ (n + 2) []
  ⟨S, ressurreicaoConstrutiva S, [], []⟩

/-- Estado terminal absorvente: o sinal lido não provoca outra avaliação do bootstrap. -/
def advanceRead {n : ℕ} (φ : CNF n) : ReadStep n → ReadStep n
  | .inl c => readStep φ c
  | .inr b => .inr b

def readRun {n : ℕ} (φ : CNF n) (c : Config n) (k : ℕ) : ReadStep n :=
  (advanceRead φ)^[k] (.inl c)

theorem readRun_zero {n : ℕ} (φ : CNF n) (c : Config n) :
    readRun φ c 0 = .inl c := rfl

theorem readRun_succ {n : ℕ} (φ : CNF n) (c : Config n) (k : ℕ) :
    readRun φ c (k + 1) = advanceRead φ (readRun φ c k) := by
  exact Function.iterate_succ_apply' _ _ _

theorem readRun_erases_to_original_run {n : ℕ} (φ : CNF n) (c : Config n) (k : ℕ) :
    eraseResult (readRun φ c k) = aCorrida φ c k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [readRun_succ, aCorrida, ← ih]
    cases hr : readRun φ c k with
    | inl next => simpa [advanceRead, eraseResult] using readStep_erases_to_bootstrap φ next
    | inr b => rfl

theorem terminal_signal_is_stable {n : ℕ} (φ : CNF n) (c : Config n) (k : ℕ) (b : Bool)
    (h : readRun φ c k = .inr b) (later : ℕ) :
    readRun φ c (k + later) = .inr b := by
  induction later with
  | zero => simpa using h
  | succ later ih =>
    rw [Nat.add_succ, readRun_succ, ih]
    rfl

theorem readRun_invariant {n : ℕ} (φ : CNF n) (c : Config n)
    (hI : EstadoDaLuzComLivro φ c) (k : ℕ) :
    match readRun φ c k with
    | .inl next => EstadoDaLuzComLivro φ next
    | .inr b => b = true := by
  induction k with
  | zero => exact hI
  | succ k ih =>
    rw [readRun_succ]
    cases hr : readRun φ c k with
    | inr b => simpa [hr, advanceRead] using ih
    | inl next =>
      have hi : EstadoDaLuzComLivro φ next := by simpa [hr] using ih
      dsimp [advanceRead]
      cases hn : readStep φ next with
      | inl next' => exact readStep_preserves_light φ next next' hi hn
      | inr b =>
        cases b with
        | false => exact False.elim (readStep_false_excludes_light φ next hi hn)
        | true => rfl

theorem readRun_true_is_sound {n : ℕ} (φ : CNF n) (c : Config n) (k : ℕ)
    (h : readRun φ c k = .inr true) : SAT φ := by
  induction k with
  | zero => cases h
  | succ k ih =>
    rw [readRun_succ] at h
    cases hr : readRun φ c k with
    | inl next => exact readStep_true_is_sound φ next (by simpa [hr, advanceRead] using h)
    | inr b =>
      have hb : b = true := by simpa [hr, advanceRead] using h
      exact ih (by simpa [hb] using hr)

/-- Quando a leitura chega a um sinal, esse sinal decide SAT. Não afirma um prazo de chegada. -/
theorem first_signal_is_exact {n : ℕ} (φ : CNF n) (k : ℕ) (b : Bool)
    (h : readRun φ (initialConfig φ) k = .inr b) :
    b = true ↔ SAT φ := by
  constructor
  · intro hb
    exact readRun_true_is_sound φ (initialConfig φ) k (by simpa [hb] using h)
  · intro hs
    have hi := readRun_invariant φ (initialConfig φ) (o_estado_inicial_tem_luz φ hs) k
    simpa [h] using hi

#print axioms readStep_erases_to_bootstrap
#print axioms readStep_next_iff
#print axioms readStep_preserves_light
#print axioms readStep_true_iff_zero
#print axioms readStep_true_is_sound
#print axioms readStep_false_excludes_light
#print axioms readRun_erases_to_original_run
#print axioms terminal_signal_is_stable
#print axioms readRun_invariant
#print axioms readRun_true_is_sound
#print axioms first_signal_is_exact

end TGLExt.BootstrapReadStep
