import TGLExt.Escolha418.Relay
/- An order is data. The proofs below give the endpoint for every
   covering order, and distinguish the true chain from its composition. -/
set_option autoImplicit false
set_option maxHeartbeats 3500000
namespace Relay418
open Exist418 Basin418 Word418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto TGLExt.OPesoEOGradienteNegativo
open TGLExt.OTransporteDoDesenho

def covered (s : List Nat) (f : Formula) : Prop :=
  ∀ c ∈ f, ∀ p ∈ c, p.1 ∈ s

def finish : List Nat → Formula → Formula
  | [],f => f
  | i::s,f => finish s (retire i f)

def along : ∀ (s : List Nat) (f : Formula), Transporte f (finish s f)
  | [],f => Transporte.refl f
  | i::s,f => (byRetire i f).comp (along s (retire i f))

theorem progress (i : Nat) (s : List Nat) (f : Formula)
    (a : freshRows f) (h : covered (i::s) f) : covered s (retire i f) := by
  intro c hc p hp
  obtain ⟨e,d,hd,m⟩ := decreases_support _ _ a _ hc _ hp
  exact (List.mem_cons.mp (h d hd p m)).resolve_left e

theorem endpoint (s : List Nat) (f : Formula) (a : freshRows f) (h : covered s f) :
    finish s f = [] ∨ ([] : Clause) ∈ finish s f := by
  induction s generalizing f with
  | nil =>
    cases f with
    | nil => exact Or.inl rfl
    | cons c g =>
      right
      cases c with
      | nil => exact List.mem_cons_self ..
      | cons p t =>
        have no := h _ (List.mem_cons_self ..) p (List.mem_cons_self ..)
        cases no
  | cons i s ih => exact ih _ (after_clean _) (progress i s f a h)

def residual (s : List Nat) (f : Formula) := finish s (enxuga f)

def relay (s : List Nat) (f : Formula) : Transporte f (residual s f) :=
  (byClean f).comp (along s (enxuga f))

theorem terminates (s : List Nat) (f : Formula) (h : covered s f) :
    residual s f = [] ∨ ([] : Clause) ∈ residual s f :=
  endpoint _ _ (after_clean f) (fun c hc => h c (survivor _ c hc).1)

def plans (f : Formula) := List.range (unary f)
theorem plans_cover (f : Formula) : covered (plans f) f :=
  fun c hc p hp => List.mem_range.mpr (bound_index f c hc p hp)

def result (s : List Nat) (f : Formula) : Option Bits :=
  if residual s f = [] then some ((relay s f).ergue []) else none

theorem solves (s : List Nat) (f : Formula) (h : covered s f) :
    (result s f = none ↔ ¬ satisfazivel f) ∧
    ∀ w, result s f = some w → verificaNaFita f w = true := by
  have t := relay s f
  rcases terminates s f h with q|q
  · have y : verificaNaFita f ((relay s f).ergue []) = true :=
      (relay s f).volta [] (by rw [q];rfl)
    have v : satisfazivel f := ⟨_,y⟩
    simp [result,q,v,y]
  · have u := chegando_a_vazia_nao_ha_nome t q
    have n : residual s f ≠ [] := by intro e; rw [e] at q; cases q
    simp [result,n,u]

theorem every_input (f : Formula) :
    (result (plans f) f = none ↔ ¬ satisfazivel f) ∧
    ∀ w, result (plans f) f = some w → verificaNaFita f w = true :=
  solves _ _ (plans_cover f)

def drawings : List Nat → Formula → List Formula
  | [],f => [f]
  | i::s,f => f :: drawings s (retire i f)

theorem length_drawings (s : List Nat) (f : Formula) :
    (drawings s f).length = s.length + 1 := by
  induction s generalizing f with
  | nil => rfl
  | cons i s ih => simp only [drawings,List.length_cons,ih]

def allowance (d : Nat) : List Nat → Formula → Prop
  | [],_ => True
  | i::s,f => (retire i f).length ≤ f.length + d ∧ allowance d s (retire i f)

theorem envelope (d : Nat) (s : List Nat) (f : Formula) (h : allowance d s f)
    (g : Formula) (a : g ∈ drawings s f) :
    g.length ≤ f.length + s.length*d := by
  induction s generalizing f with
  | nil => simp [drawings] at a; simp [a]
  | cons i s ih =>
    rw [drawings] at a
    rw [allowance] at h
    rw [List.length_cons,Nat.succ_mul]
    rcases List.mem_cons.mp a with rfl | m
    · omega
    · have t := ih _ h.2 m
      omega

theorem slope_clock (d : Nat) (s : List Nat) (f : Formula) (h : allowance d s f) :
    relogio (drawings s f) ≤ (s.length+1)*(f.length+s.length*d) := by
  have a := o_relogio_cabe _ _ (envelope d s f h)
  rw [length_drawings] at a
  exact a

theorem descent_clock (s : List Nat) (f : Formula) (h : allowance 0 s f) :
    relogio (drawings s f) ≤ (s.length+1)*f.length := by
  simpa using slope_clock 0 s f h

theorem raw_count (i : Nat) (f : Formula) :
    (morre i f).length ≤ f.length + f.length*f.length := by
  let right := f.filter fun c => decide ((i,false) ∈ c)
  have l (s : Formula) :
      (s.flatMap fun c => right.map (resolvente i c)).length = s.length*right.length := by
    induction s with
    | nil => simp
    | cons c t ih =>
      rw [List.flatMap_cons,List.length_append,List.length_map,ih,List.length_cons,Nat.succ_mul,Nat.add_comm]
  rw [morre,List.length_append]
  refine Nat.add_le_add (List.length_filter_le _ _) ?_
  rw [l]
  exact Nat.mul_le_mul (List.length_filter_le _ _) (List.length_filter_le _ _)

/- Composing the map erases the account, not the work.
   The two endpoint drawings alone are always small. -/
def terminal (f : Formula) : Formula :=
  if residual (plans f) f = [] then [] else [[]]

theorem terminal_yes (f : Formula) : terminal f = [] ↔ satisfazivel f := by
  have a := (every_input f).1
  unfold terminal
  split
  · rename_i h
    exact iff_of_true rfl ⟨(relay (plans f) f).ergue [],(relay (plans f) f).volta [] (by rw [h]; rfl)⟩
  · rename_i h
    exact iff_of_false (by decide) (a.mp (by simp [result,h]))

def contracted (f : Formula) : Transporte f (terminal f) where
  ergue := (relay (plans f) f).ergue
  ida := fun v => ⟨[],by rw [(terminal_yes f).mpr v]; rfl⟩
  volta := by
    intro w hw
    apply (relay (plans f) f).volta w
    unfold terminal at hw
    split at hw
    · rename_i h
      rw [h]
      rfl
    · exact False.elim (Bool.false_ne_true hw)

theorem short_account (f : Formula) :
    Nonempty (Transporte f (terminal f)) ∧
    relogio [f,terminal f] ≤ f.length + 1 := by
  refine ⟨⟨contracted f⟩,?_⟩
  unfold terminal
  split <;> simp [relogio]

end Relay418
#print axioms Relay418.progress
#print axioms Relay418.endpoint
#print axioms Relay418.terminates
#print axioms Relay418.plans_cover
#print axioms Relay418.solves
#print axioms Relay418.every_input
#print axioms Relay418.length_drawings
#print axioms Relay418.envelope
#print axioms Relay418.slope_clock
#print axioms Relay418.descent_clock
#print axioms Relay418.raw_count
#print axioms Relay418.terminal_yes
#print axioms Relay418.short_account
