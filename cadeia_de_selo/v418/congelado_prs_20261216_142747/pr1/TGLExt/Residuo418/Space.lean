import TGLExt.ODecisorExaustivo

/-! Stack space in every configuration reached by the fixed exhaustive reader.
    Includes malformed input and the default push on empty input in tiq. -/
set_option autoImplicit false
set_option maxHeartbeats 4600000
set_option maxRecDepth 4096
namespace Space418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.ODecisorExaustivo

/-- A leading tick in vol or lit permits one extra input cell. On entering
    lit this tick is discarded, so the allowance cannot accumulate. -/
def tick : List Simbolo → ℕ
  | .tick :: _ => 1
  | _ => 0

def extra : Option DΛ → List Simbolo → ℕ
  | some .vol, e => tick e
  | some .lit, e => tick e
  | _, _ => 0

def reserve : Option DΛ → List Simbolo → ℕ
  | some .ini, e => e.length
  | _, _ => 0

def output : Option DΛ → ℕ
  | none => 1
  | _ => 0

def Check (L : ℕ) (q : Option DΛ) (e : List Simbolo) (s : List Bool)
    (r : List Simbolo) (l d : List Bool) : Prop :=
  e.length + r.length ≤ L + extra q e ∧
  l.length + d.length + reserve q e ≤ L ∧ s.length ≤ output q

def Bounded (L : ℕ) (c : Cf) : Prop :=
  Check L c.l (c.stk .ent) (c.stk .sai) (c.stk .rev) (c.stk .esq) (c.stk .dir)

def cells (c : Cf) : ℕ :=
  (c.stk .ent).length + (c.stk .rev).length + (c.stk .esq).length +
  (c.stk .dir).length + (c.stk .sai).length

theorem allowance (q : Option DΛ) (e : List Simbolo) :
    extra q e + output q ≤ 1 := by
  have h : tick e ≤ 1 := by
    rcases e with _ | ⟨x,e⟩
    · decide
    · cases x <;> simp [tick]
  rcases q with _ | q
  · simp [extra,output]
  · cases q <;> simp [extra,output,h]

theorem total (L : ℕ) (c : Cf) (h : Bounded L c) :
    cells c ≤ 2*L+1 := by
  have a := allowance c.l (c.stk .ent)
  unfold Bounded Check at h
  unfold cells
  omega

local macro "dischargeCell " h:ident : tactic =>
  `(tactic| (simp only [Check, extra, reserve, output, tick, List.length_cons,
      List.length_nil] at $h ⊢ <;> omega))

theorem active_step (L : ℕ) (q : DΛ) (v : Dσ) (e : List Simbolo) (s : List Bool)
    (r : List Simbolo) (l d : List Bool) (h : Check L (some q) e s r l d) :
    Bounded L (Turing.TM2.stepAux (decM q) v (pil e s r l d)) := by
  cases q
  · cases e with
    | nil => change Check L (some .rst) [] s r l d; dischargeCell h
    | cons x t => change Check L (some .ini) t s (x::r) l (false::d); dischargeCell h
  · cases r with
    | nil => change Check L (some .lit) e s [] l d; dischargeCell h
    | cons x t => change Check L (some .rst) (x::e) s t l d; dischargeCell h
  · rcases e with _ | ⟨x,t⟩
    · change Check L (some .dec) [] s r l d; dischargeCell h
    cases x
    · change Check L (some .dec) t s r l d; dischargeCell h
    · change Check L (some .tiq) t s (.litT::r) l d; dischargeCell h
    · change Check L (some .tiq) t s (.litF::r) l d; dischargeCell h
    · change Check L (some .lit) t s (.fimC::r) l d; dischargeCell h
    · change Check L (some .dec) t s (.fimF::r) l d; dischargeCell h
    · change Check L (some .dec) t s r l d; dischargeCell h
    · change Check L (some .dec) t s r l d; dischargeCell h
    · change Check L (some .dec) t s r l d; dischargeCell h
  · rcases e with _ | ⟨x,t⟩
    · change Check L (some .vol) [.tick] s r l d; dischargeCell h
    cases x
    · cases d with
      | nil => change Check L (some .tiq) t s (.tick::r) l []; dischargeCell h
      | cons b u => change Check L (some .tiq) t s (.tick::r) (b::l) u; dischargeCell h
    · change Check L (some .vol) (.litT::t) s r l d; dischargeCell h
    · change Check L (some .vol) (.litF::t) s r l d; dischargeCell h
    · change Check L (some .vol) (.fimC::t) s r l d; dischargeCell h
    · change Check L (some .vol) (.fimF::t) s r l d; dischargeCell h
    · change Check L (some .vol) (.sep::t) s r l d; dischargeCell h
    · change Check L (some .vol) (.um::t) s r l d; dischargeCell h
    · change Check L (some .vol) (.zero::t) s r l d; dischargeCell h
  · cases l with
    | nil => change Check L (some .lit) e s r [] d; dischargeCell h
    | cons b u => change Check L (some .vol) e s r u (b::d); dischargeCell h
  · rcases v with ⟨sy,bi,sg,cs,ok⟩
    cases ok
    · change Check L (some .inc) e s r l d; dischargeCell h
    · change Check L (some .lim1) e s r l d; dischargeCell h
  · rcases d with _ | ⟨b,u⟩
    · change Check L (some .lim1) e s r l []; dischargeCell h
    · cases b
      · change Check L (some .vol2) e s r l (true::u); dischargeCell h
      · change Check L (some .inc) e s r (false::l) u; dischargeCell h
  · cases l with
    | nil => change Check L (some .rst) e s r [] d; dischargeCell h
    | cons b u => change Check L (some .vol2) e s r u (b::d); dischargeCell h
  · cases e with
    | nil => change Check L (some .lim2) [] s r l d; dischargeCell h
    | cons x t => change Check L (some .lim1) t s r l d; dischargeCell h
  · cases r with
    | nil => change Check L (some .lim3) e s [] l d; dischargeCell h
    | cons x t => change Check L (some .lim2) e s t l d; dischargeCell h
  · cases d with
    | nil => change Check L (some .lim4) e s r l []; dischargeCell h
    | cons b u => change Check L (some .lim3) e s r l u; dischargeCell h
  · cases l with
    | nil => change Check L (some .fim) e s r [] d; dischargeCell h
    | cons b u => change Check L (some .lim4) e s r u d; dischargeCell h
  · change Check L none e (v.ok::s) r l d; dischargeCell h

theorem step (L : ℕ) (a b : Cf) (ha : Bounded L a)
    (hab : Turing.TM2.step decM a = some b) : Bounded L b := by
  rcases a with ⟨lb,v,S⟩
  have hs : S = pil (S .ent) (S .sai) (S .rev) (S .esq) (S .dir) :=
    funext fun k => by cases k <;> rfl
  rcases lb with _ | q
  · contradiction
  change some (Turing.TM2.stepAux (decM q) v S) = some b at hab
  rw [← Option.some.inj hab,hs]
  exact active_step L q v _ _ _ _ _ ha

def trace (w : List Simbolo) (k : ℕ) : Option Cf :=
  (flip bind (Turing.TM2.step decM))^[k] (some (Turing.initList decTM w))

theorem invariant (w : List Simbolo) (k : ℕ) (c : Cf) (h : trace w k = some c) :
    Bounded w.length c := by
  induction k generalizing c with
  | zero =>
    change some (Turing.initList decTM w) = some c at h
    rw [← Option.some.inj h,init_eq]
    change Check w.length (some .ini) w [] [] [] []
    simp [Check,extra,reserve,output]
  | succ k ih =>
    unfold trace at h
    rw [Function.iterate_succ_apply'] at h
    change (trace w k).bind (Turing.TM2.step decM) = some c at h
    cases hw : trace w k with
    | none => rw [hw] at h; contradiction
    | some a => rw [hw] at h; exact step w.length a c (ih a hw) h

theorem space_bound (w : List Simbolo) (k : ℕ) (c : Cf) (h : trace w k = some c) :
    cells c ≤ 2*w.length+1 :=
  total _ _ (invariant w k c h)

/-- Every input actually reaches twice its length in stack symbols during
    initialization, even if the formula later accepts immediately. -/
theorem reaches_double (w : List Simbolo) :
    ∃ k c, k ≤ w.length+1 ∧ trace w k = some c ∧ cells c = 2*w.length := by
  obtain ⟨r⟩ := ini_laco w none [] []
  refine ⟨r.steps,cf .rst none none false false true [] (w.reverse ++ []) []
    (List.replicate w.length false ++ []),r.steps_le_m,?_,?_⟩
  · unfold trace
    rw [init_eq]
    exact r.evals_in_steps
  · simp [cells,cf,pil,two_mul]

end Space418

#print axioms Space418.allowance
#print axioms Space418.total
#print axioms Space418.active_step
#print axioms Space418.step
#print axioms Space418.invariant
#print axioms Space418.space_bound
#print axioms Space418.reaches_double
