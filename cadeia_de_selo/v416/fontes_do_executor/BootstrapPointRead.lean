import BootstrapReadStep

set_option autoImplicit false

/-! Reconstrução exata por inscrições para os espectros de literais consistentes.
O resultado simplifica uma operação do bootstrap; não fornece a máquina nem sua cota.
-/

namespace TGLExt.BootstrapReadStep

open TGLExt.TraducaoTuring TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.OSolverGF2
open TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.OLivroConsultado TGLExt.ODentroOuMorto
open TGLExt.OSinalDeRetorno

theorem reduce_preserves_absent {n : ℕ} (j : Fin n) (ps : Espectro2 n)
    (a : Fin n → Bool) (v : ZMod 2)
    (hp : ∀ e ∈ ps, e.1 j = false) (ha : a j = false) :
    (reduzirNova a v ps).1 j = false := by
  induction ps generalizing a v with
  | nil => exact ha
  | cons p ps ih =>
    rw [reduzirNova_cons]
    apply ih _ _ (fun e he => hp e (List.mem_cons_of_mem _ he))
    have hj := hp p (List.mem_cons_self)
    unfold passoReduzir
    split
    · exact ha
    · split
      · simp [xorPonto, ha, hj]
      · exact ha

theorem insert_preserves_absent {n : ℕ} (j : Fin n) (ps : Espectro2 n)
    (e : (Fin n → Bool) × ZMod 2)
    (hp : ∀ p ∈ ps, p.1 j = false) (he : e.1 j = false) :
    ∀ p ∈ inserirEscalonado e ps, p.1 j = false := by
  have hr := reduce_preserves_absent j ps e.1 e.2 hp he
  unfold inserirEscalonado
  dsimp only
  split
  · exact hp
  · intro p h
    rcases List.mem_cons.mp h with h | h
    · subst p; exact hr
    · obtain ⟨q, hq, rfl⟩ := List.mem_map.mp h
      split
      · simp [xorPonto, hp q hq, hr]
      · exact hp q hq

theorem echelon_preserves_absent {n : ℕ} (j : Fin n) (S : Espectro2 n)
    (hs : ∀ e ∈ S, e.1 j = false) :
    ∀ e ∈ oEscalonado S, e.1 j = false := by
  unfold oEscalonado
  suffices h : ∀ (xs ps : Espectro2 n),
      (∀ e ∈ xs, e.1 j = false) → (∀ e ∈ ps, e.1 j = false) →
      ∀ e ∈ xs.foldl (fun acc q => inserirEscalonado q acc) ps, e.1 j = false by
    exact h S [] hs (by simp)
  intro xs
  induction xs with
  | nil => intro ps _ hp; exact hp
  | cons e xs ih =>
    intro ps hx hp
    rw [List.foldl_cons]
    exact ih _ (fun q hq => hx q (List.mem_cons_of_mem _ hq))
      (insert_preserves_absent j ps e hp (hx e List.mem_cons_self))

theorem reconstruction_absent_bit {n : ℕ} (S : Espectro2 n) (j : Fin n)
    (h : conteudoDe S j = none) : ressurreicaoConstrutiva S j = false := by
  have hn : S.find? (fun e => e.1 j) = none := by
    simpa only [conteudoDe, Option.map_eq_none_iff] using h
  have hz : ∀ e ∈ S, e.1 j = false := by
    simpa only [Bool.not_eq_true] using List.find?_eq_none.mp hn
  apply pontoConstruido_no_bit_de_nao_pivo
  intro e he hb
  have hzero := echelon_preserves_absent j S hz e he
  have hone := bitPivo_spec e.1 j hb
  simp_all

/-- O posto ausente lê falso; o posto inscrito lê o seu valor. Nenhuma escolha. -/
def pointFromInscription {n : ℕ} (S : Espectro2 n) (j : Fin n) : Bool :=
  match conteudoDe S j with
  | none => false
  | some v => decide (v = 1)

theorem reconstruction_eq_inscription {n : ℕ} (S : Espectro2 n)
    (hlit : soLiterais S)
    (hc : ∃ y : Fin n → Bool, serveEspectro2 y S = true) :
    ressurreicaoConstrutiva S = pointFromInscription S := by
  funext j
  cases h : conteudoDe S j with
  | none => simpa [pointFromInscription, h] using reconstruction_absent_bit S j h
  | some v =>
    obtain ⟨e, he, hj, hv⟩ := conteudoDe_some S j v h
    obtain ⟨l, rfl⟩ := hlit e he
    have hvar : j = l.var := by simpa [mascaraDeLiteral] using hj
    have hvale := (serveEspectro2_literais_sse S hlit _).mp (o_solver_serve S hc) l he
    have hbit : ressurreicaoConstrutiva S j = l.pos := by
      simpa [Literal.vale, hvar] using hvale
    rw [hbit]
    simp only [pointFromInscription, h]
    rw [← hv]
    cases hp : l.pos <;> simp [valorDeLiteral, hp]

#print axioms reduce_preserves_absent
#print axioms insert_preserves_absent
#print axioms echelon_preserves_absent
#print axioms reconstruction_absent_bit
#print axioms reconstruction_eq_inscription

end TGLExt.BootstrapReadStep
