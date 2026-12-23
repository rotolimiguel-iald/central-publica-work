import TGLExt.OCertificadoDoPoco
import TGLExt.FinTM2Poco
import TGLExt.AAlvoDoFechamentoComputacional
import TGLExt.AFronteiraNaLinguaClassica

/-!
# A casa dos pombos no poço

O certificado positivo/disjunto/negativo com `b < p` implica `UNSAT` e, na
fita crua, `decideSAT = false`. A codificação em tokens tem `p` blocos de
pombo e `b` cliques de buraco. A máquina real do poço entrega esse veredito
em tempo linear no número de tokens.

Este módulo não supõe que a codificação em tokens seja `codificaSoFormula`.
A ponte entre essas duas entradas permanece fora do enunciado.
-/
set_option autoImplicit false

namespace Fronteira418

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- Uma CNF com a forma certificada da casa dos pombos. -/
structure CertificadoPombo {n : ℕ} (φ : CNF n) where
  p : ℕ
  b : ℕ
  bloco : Fin p → Clausula n
  comp : Fin n → Fin b
  mem : ∀ i, bloco i ∈ φ
  positivo : ∀ i, ∀ l ∈ bloco i, l.pos = true
  disj : ∀ i j, ∀ l ∈ bloco i, ∀ l' ∈ bloco j, l.var = l'.var → i = j
  neg : ∀ u v : Fin n, u ≠ v → comp u = comp v →
    ([⟨u, false⟩, ⟨v, false⟩] : Clausula n) ∈ φ
  menor : b < p

/-- O certificado da forma mata a fórmula. -/
theorem pombo_sem_nome {n : ℕ} (φ : CNF n) (H : CertificadoPombo φ) : ¬ SAT φ :=
  TGLExt.OCertificadoDoPoco.o_poco_mata_a_formula φ H.bloco H.comp
    H.mem H.positivo H.disj H.neg H.menor

/-- O bit da fórmula crua correspondente é `false`. -/
theorem decideSAT_pombo_false {n : ℕ} (φ : CNF n) (H : CertificadoPombo φ) :
    decideSAT (aFormulaNaFita φ) = false := by
  classical
  have hs : ¬ satisfazivel (aFormulaNaFita φ) := by
    intro hs
    exact pombo_sem_nome φ H
      ((TGLExt.AAlvoDoFechamentoComputacional.satNaFita_da_casa φ).mp hs)
  simp only [decideSAT, decide_eq_false_iff_not]
  exact hs

/-- Os `p` blocos de pombo. -/
def tokensPombos (p : ℕ) : List TokPoco := List.replicate p .blocoPombo

/-- Os `b` cliques de buraco. -/
def tokensBuracos (b : ℕ) : List TokPoco := List.replicate b .cliqueBuraco

/-- A palavra lida pela máquina do poço. -/
def tokensPoco (p b : ℕ) : List TokPoco := tokensPombos p ++ tokensBuracos b

theorem countP_append : ∀ (xs ys : List TokPoco),
    pocoCountP (xs ++ ys) = pocoCountP xs + pocoCountP ys := by
  intro xs
  induction xs with
  | nil => intro ys; simp [pocoCountP]
  | cons x xs ih =>
    intro ys
    cases x <;> simp [pocoCountP, ih, Nat.add_assoc, Nat.add_comm]

theorem countH_append : ∀ (xs ys : List TokPoco),
    pocoCountH (xs ++ ys) = pocoCountH xs + pocoCountH ys := by
  intro xs
  induction xs with
  | nil => intro ys; simp [pocoCountH]
  | cons x xs ih =>
    intro ys
    cases x <;> simp [pocoCountH, ih, Nat.add_assoc, Nat.add_comm]

theorem valid_append : ∀ (xs ys : List TokPoco),
    pocoAllValid (xs ++ ys) = (pocoAllValid xs && pocoAllValid ys) := by
  intro xs
  induction xs with
  | nil => intro ys; rfl
  | cons x xs ih =>
    intro ys
    cases x <;> simp [pocoAllValid, ih]

theorem countP_tokensPombos : ∀ p : ℕ, pocoCountP (tokensPombos p) = p := by
  intro p
  induction p with
  | zero => rfl
  | succ p ih =>
    rw [show tokensPombos (p + 1) = .blocoPombo :: tokensPombos p by
      simp [tokensPombos, List.replicate_succ]]
    simp [pocoCountP, ih]

theorem countP_tokensBuracos : ∀ b : ℕ, pocoCountP (tokensBuracos b) = 0 := by
  intro b
  induction b with
  | zero => rfl
  | succ b ih =>
    rw [show tokensBuracos (b + 1) = .cliqueBuraco :: tokensBuracos b by
      simp [tokensBuracos, List.replicate_succ]]
    simp [pocoCountP, ih]

theorem countH_tokensPombos : ∀ p : ℕ, pocoCountH (tokensPombos p) = 0 := by
  intro p
  induction p with
  | zero => rfl
  | succ p ih =>
    rw [show tokensPombos (p + 1) = .blocoPombo :: tokensPombos p by
      simp [tokensPombos, List.replicate_succ]]
    simp [pocoCountH, ih]

theorem countH_tokensBuracos : ∀ b : ℕ, pocoCountH (tokensBuracos b) = b := by
  intro b
  induction b with
  | zero => rfl
  | succ b ih =>
    rw [show tokensBuracos (b + 1) = .cliqueBuraco :: tokensBuracos b by
      simp [tokensBuracos, List.replicate_succ]]
    simp [pocoCountH, ih]

theorem valid_tokensPombos : ∀ p : ℕ, pocoAllValid (tokensPombos p) = true := by
  intro p
  induction p with
  | zero => rfl
  | succ p ih =>
    rw [show tokensPombos (p + 1) = .blocoPombo :: tokensPombos p by
      simp [tokensPombos, List.replicate_succ]]
    simp [pocoAllValid, ih]

theorem valid_tokensBuracos : ∀ b : ℕ, pocoAllValid (tokensBuracos b) = true := by
  intro b
  induction b with
  | zero => rfl
  | succ b ih =>
    rw [show tokensBuracos (b + 1) = .cliqueBuraco :: tokensBuracos b by
      simp [tokensBuracos, List.replicate_succ]]
    simp [pocoAllValid, ih]

/-- A codificação tem exatamente `p` pombos, `b` buracos e é válida. -/
theorem tokensPoco_contagens (p b : ℕ) :
    pocoCountP (tokensPoco p b) = p ∧ pocoCountH (tokensPoco p b) = b ∧
      pocoAllValid (tokensPoco p b) = true := by
  simp [tokensPoco, countP_append, countH_append, valid_append,
    countP_tokensPombos, countP_tokensBuracos, countH_tokensPombos,
    countH_tokensBuracos, valid_tokensPombos, valid_tokensBuracos]

/-- Com menos buracos que pombos, o veredito do poço é `false`. -/
theorem tokensPoco_recusa (p b : ℕ) (h : b < p) : pocoSpecBool (tokensPoco p b) = false := by
  obtain ⟨hp, hb, hv⟩ := tokensPoco_contagens p b
  simp [pocoSpecBool, hp, hb, hv, h]

/-- Execução real da máquina do poço para a fórmula certificada: saída
`decideSAT = false`, com prazo `2 · |tokens| + 3`. -/
theorem pombo_no_poco_execucao {n : ℕ} (φ : CNF n) (H : CertificadoPombo φ) :
    ∃ k : ℕ, ∃ c : Turing.TM2.Cfg PocoΓ PocoΛ Pocoσ,
      HaltsInSteps finTM2_Poco (initCfg finTM2_Poco (tokensPoco H.p H.b)) c k ∧
      c.stk PocoK.saida = codificaSaida (decideSAT (aFormulaNaFita φ)) ∧
      1 ≤ k ∧ k ≤ pocoPoly.eval (tokensPoco H.p H.b).length := by
  obtain ⟨k, c, hhalt, hout, hpos, hle⟩ :=
    finTM2_Poco_polyOutputs (tokensPoco H.p H.b)
  refine ⟨k, c, hhalt, ?_, hpos, hle⟩
  have hs := tokensPoco_recusa H.p H.b H.menor
  have hd := decideSAT_pombo_false φ H
  unfold pocoSpec at hout
  rw [hs] at hout
  simpa [hd, codificaSaida] using hout

end Fronteira418

#print axioms Fronteira418.pombo_sem_nome
#print axioms Fronteira418.decideSAT_pombo_false
#print axioms Fronteira418.tokensPoco_contagens
#print axioms Fronteira418.tokensPoco_recusa
#print axioms Fronteira418.pombo_no_poco_execucao
