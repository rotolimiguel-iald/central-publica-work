import TGLExt.Residuo418.Basin
import TGLExt.Residuo418.ActualSteps
/- Separate the address from what is written at the address.
   Each counter value appears at a real decision transition. -/
set_option autoImplicit false
set_option maxHeartbeats 3000000
set_option maxRecDepth 4500
noncomputable section
namespace Basin418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.ODecisorExaustivo
open StateTransition
abbrev delta := Turing.TM2.step decM

def checkpoint (f : Formula) (d : List Bool) (sg : Bool) :=
  cf .dec none none sg false (verificaNaFita f d) [Simbolo.sep] (codificaFormula f).reverse [] d

def reaches (f : Formula) (L j : ℕ) (a : Cf) : Prop :=
  ∃ (d : List Bool) (sg : Bool), d.length = L ∧ val d = j ∧
    Nonempty (EvalsTo delta a (some (checkpoint f d sg)))

theorem extend_reach {f : Formula} {L j p : ℕ} {a b : Cf} (h : Runs p a b)
    (g : reaches f L j b) : reaches f L j a := by
  obtain ⟨r⟩ := h
  obtain ⟨d,sg,hd,hj,⟨s⟩⟩ := g
  exact ⟨d,sg,hd,hj,⟨EvalsTo.trans delta a b _ r.toEvalsTo s⟩⟩

theorem seek (f : Formula) (hu : ¬ satisfazivel f) (L j : ℕ) (hj : j < 2^L) (n : ℕ) :
    ∀ (d : List Bool) (sg : Bool), d.length = L → val d + n = j →
      reaches f L j (checkpoint f d sg) := by
  induction n with
  | zero =>
    intro d sg hL hv
    exact ⟨d,sg,hL,hv,⟨EvalsTo.refl delta _⟩⟩
  | succ n ih =>
    intro d sg hL hv
    have hver : verificaNaFita f d = false :=
      Bool.eq_false_iff.mpr (fun h => hu ⟨d,h⟩)
    unfold checkpoint
    rw [hver]
    apply extend_reach (dec_nao sg false [Simbolo.sep] (codificaFormula f).reverse [] d)
    rcases forma d with ⟨k,rest,hd⟩ | hd
    · subst d
      have hk : k + 1 + rest.length = L := by
        rw [← hL, List.length_append, List.length_replicate, List.length_cons]
        omega
      have h1 := inc_laco k [] none rest sg false false [Simbolo.sep]
        (codificaFormula f).reverse
      have h2 := vol2_laco (List.replicate k false ++ []) (some false) (true :: rest)
        sg false false [Simbolo.sep] (codificaFormula f).reverse
      have hd2 : (List.replicate k false ++ ([] : List Bool)).reverse ++ true :: rest =
          List.replicate k false ++ true :: rest := by simp
      rw [hd2] at h2
      obtain ⟨sg1,h3⟩ := rodada f (List.replicate k false ++ true :: rest) sg false false
        [Simbolo.sep] (codificaFormula f).reverse (by simp)
      have suffix := ih (List.replicate k false ++ true :: rest) sg1
        (by rw [List.length_append,List.length_replicate,List.length_cons]; omega)
        (by rw [val_inc]; omega)
      exact extend_reach h1 (extend_reach h2 (extend_reach h3 suffix))
    · rw [hL] at hd
      subst d
      have e := val_rep_true L
      omega

def initial (f : Formula) := Turing.initList decTM (codificaSoFormula f)

theorem every_counter (f : Formula) (hu : ¬ satisfazivel f) (j : ℕ) (hj : j < 2^lengthIn f) :
    reaches f (lengthIn f) j (initial f) := by
  let w := codificaSoFormula f
  have hw : w = codificaFormula f ++ [Simbolo.sep] := by
    simp [w,codificaSoFormula,codificaEntrada,codificaBits]
  have h1 := (ini_laco w none [] []).conv rfl
    (cf_congr rfl rfl rfl (List.append_nil _) rfl (List.append_nil _)) (le_refl _)
  obtain ⟨sg,h2⟩ := rodada f (List.replicate w.length false) false false true [] w.reverse
    (by rw [hw]; simp)
  rw [initial,init_eq]
  exact extend_reach h1 (extend_reach h2 (seek f hu w.length j hj j _ sg
    (List.length_replicate ..) (by rw [val_rep_false,Nat.zero_add])))

def frame (f : Formula) (k : ℕ) : Option Cf :=
  (flip bind delta)^[k] (some (initial f))

def footprint (c : Cf) := (c.l, (c.stk DK.ent).length, (c.stk DK.sai).length,
  (c.stk DK.rev).length, (c.stk DK.esq).length, (c.stk DK.dir).length)

def target (f : Formula) :=
  (some DΛ.dec,1,0,(codificaFormula f).length,0,lengthIn f)

def zone (f : Formula) (k : ℕ) : ℕ :=
  if (frame f k).map footprint = some (target f) then 1 else 0
def value (f : Formula) (k : ℕ) : ℕ :=
  ((frame f k).map fun c => val (c.stk DK.dir)).getD 0

theorem at_zone (f : Formula) (hu : ¬ satisfazivel f) (out : List Bool)
    (run : EvalsTo delta (initial f) (some (Turing.haltList decTM out)))
    (j : ℕ) (hj : j < 2 ^ lengthIn f) :
    ∃ k < run.steps, zone f k = 1 ∧ value f k = j := by
  obtain ⟨d,sg,hd,hv,⟨r⟩⟩ := every_counter f hu j hj
  have he : frame f r.steps = some (checkpoint f d sg) := r.evals_in_steps
  have le : r.steps ≤ run.steps :=
    ActualSteps418.prefix_le_halt ⟨_,r,le_rfl⟩ rfl run
  have lt : r.steps < run.steps := by
    have endeq : frame f run.steps = some (Turing.haltList decTM out) := run.evals_in_steps
    apply Nat.lt_of_le_of_ne le
    intro eq
    rw [eq,endeq] at he
    have clash := congrArg (fun c : Cf => c.l) (Option.some.inj he)
    change (none : Option DΛ) = some DΛ.dec at clash
    contradiction
  refine ⟨r.steps,lt,?_,?_⟩
  · have e : footprint (checkpoint f d sg) = target f := by
      change (some DΛ.dec,1,0,(codificaFormula f).reverse.length,0,d.length) = _
      rw [List.length_reverse,hd]
      rfl
    simp [zone,he,e]
  · rw [value,he]
    exact hv

theorem exponential_visits (f : Formula) (hu : ¬ satisfazivel f) (out : List Bool)
    (run : EvalsTo delta (initial f) (some (Turing.haltList decTM out))) :
    2 ^ lengthIn f ≤ visits run.steps (zone f) 1 := by
  let S := (Finset.range run.steps).filter (fun k => zone f k = 1)
  have sub : Finset.range (2 ^ lengthIn f) ⊆ S.image (value f) := by
    intro j hj
    obtain ⟨k,hk,hz,hv⟩ := at_zone f hu out run j (Finset.mem_range.mp hj)
    exact Finset.mem_image.mpr ⟨k,Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hk,hz⟩,hv⟩
  have h := (Finset.card_le_card sub).trans Finset.card_image_le
  rw [Finset.card_range] at h
  exact h

theorem two_bins (f : Formula) (t : ℕ) : (field t (zone f)).card ≤ 2 := by
  have h : field t (zone f) ⊆ ({0,1} : Finset ℕ) := by
    intro i hi
    obtain ⟨k,_,rfl⟩ := Finset.mem_image.mp hi
    unfold zone
    split <;> simp
  exact (Finset.card_le_card h).trans (by decide)

end Basin418

#print axioms Basin418.extend_reach
#print axioms Basin418.seek
#print axioms Basin418.every_counter
#print axioms Basin418.at_zone
#print axioms Basin418.exponential_visits
#print axioms Basin418.two_bins
