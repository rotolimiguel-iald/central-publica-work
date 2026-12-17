import TGLExt.Fatoracao418.FirstLetter
/-! A compact family forcing exponentially many paid splits in the fixed order.
    No statement about the lower complexity of deciding SAT. -/
set_option autoImplicit false
set_option maxHeartbeats 2200000
set_option maxRecDepth 4096
namespace Factored418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open PaidCut418

def high (k : ℕ) (f : Fm) := ∀ c ∈ f, ∀ p ∈ c, k ≤ p.1

def liftRow (c : Cl) : Cl := c.map fun p => (p.1+1,p.2)
def liftAll (f : Fm) : Fm := f.map liftRow
def walls (k : ℕ) : Fm := [[(k,true),(k+1,true)],[(k,false),(k+1,false)]]
def gadget (k : ℕ) : Fm :=
  [[(0,true),(k,true),(k+1,false)],[(0,true),(k,false),(k+1,true)],
   [(0,true),(k,false),(k+1,false)],[(0,false),(k,true),(k+1,true)],
   [(0,false),(k,true),(k+1,false)],[(0,false),(k,false),(k+1,true)]]

def bunch : ℕ → Fm
  | 0 => []
  | k+1 => gadget (k+1) ++ liftAll (bunch k)

def trap (k : ℕ) := walls k ++ bunch k

theorem side_add (b : Bool) (f g : Fm) :
    side b (f ++ g) = side b f ++ side b g := by
  simp [side]

theorem fixed_add (b : Bool) (f g : Fm) :
    fixa b (f ++ g) = fixa b f ++ fixa b g := by
  induction f with
  | nil => rfl
  | cons c f ih =>
    simp only [List.cons_append,fixa,ih]
    split <;> rfl

theorem lift_high (f : Fm) : high 1 (liftAll f) := by
  intro c hc p hp
  obtain ⟨a,_,rfl⟩ := List.mem_map.mp hc
  obtain ⟨q,_,rfl⟩ := List.mem_map.mp hp
  exact Nat.succ_pos _

theorem no_side (k : ℕ) (b : Bool) (f : Fm) (hf : high (k+1) f) :
    side b f = [] := by
  apply List.eq_nil_iff_forall_not_mem.mpr
  intro c hc
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hc
  have h := List.mem_filter.mp ha
  have ht := h.2
  simp only [Bool.and_eq_true,touched,Bool.or_eq_true,hit,List.any_eq_true,
    beq_iff_eq] at ht
  rcases ht.1 with ⟨p,hp,he,_⟩ | ⟨p,hp,he,_⟩ <;>
    have := hf a h.1 p hp <;> omega

theorem high_down (k : ℕ) (b : Bool) (f : Fm) (hf : high (k+1) f) :
    high k (fixa b f) := by
  induction f with
  | nil => simp [high,fixa]
  | cons c f ih =>
    have hi := ih (fun a ha => hf a (List.mem_cons_of_mem _ ha))
    rw [fixa]
    split
    · exact hi
    · intro a ha p hp
      rcases List.mem_cons.mp ha with rfl | hm
      · have hx := hf c List.mem_cons_self (p.1+1,p.2)
          (TGLExt.OTetoDoCorte.mem_fixaC c p hp)
        exact Nat.le_of_succ_le_succ hx
      · exact hi a hm p hp

theorem shift_back (b : Bool) (f : Fm) : fixa b (liftAll f) = f := by
  have row (c : Cl) : fixaC (liftRow c) = c := by
    induction c with
    | nil => rfl
    | cons a c ih =>
      change (a.1,a.2) :: fixaC (liftRow c) = _
      rw [ih]
  induction f with
  | nil => rfl
  | cons c f ih =>
    change fixa b (liftRow c :: liftAll f) = _
    have h : ¬ hit b (liftRow c) = true := by simp [hit,liftRow,List.any_map]
    unfold hit at h
    rw [fixa,if_neg h,row,ih]

theorem fixed_gadget (k : ℕ) (b : Bool) : high k (fixa b (gadget (k+1))) := by
  cases b <;> simp [high,gadget,fixa,fixaC] <;>
    aesop

theorem branch_gadget (k : ℕ) (b : Bool) :
    (side b (gadget (k+1))).length = 3 := by
  cases b <;> simp [side,gadget,touched,hit]

theorem trap_forced (k : ℕ) (pad : Fm) (h : high k pad) :
    forced k (pad ++ bunch k) := by
  induction k generalizing pad with
  | zero => trivial
  | succ k ih =>
    rw [forced,bunch]
    have side3 (b : Bool) :
        (side b (pad ++ (gadget (k+1) ++ liftAll (bunch k)))).length = 3 := by
      rw [side_add,side_add,no_side k b pad h,no_side 0 b _ (lift_high _),
        List.nil_append,List.append_nil,branch_gadget]
    have down (b : Bool) :
        forced k (fixa b (pad ++ (gadget (k+1) ++ liftAll (bunch k)))) := by
      rw [fixed_add,fixed_add,shift_back,← List.append_assoc]
      apply ih
      intro c hc
      rcases List.mem_append.mp hc with hp | hg
      · exact high_down k b pad h c hp
      · exact fixed_gadget k b c hg
    refine ⟨?_,?_,down true,down false⟩
    · simp [binaryTest,List.all_append,gadget]
    · rw [cheapTest,side3,side3]
      decide

theorem trap_length (k : ℕ) : (trap k).length = 2 + 6*k := by
  have len (i : ℕ) : (bunch i).length = 6*i := by
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [bunch,List.length_append,liftAll,List.length_map,ih]
      have hx : (gadget (i+1)).length = 6 := rfl
      omega
  rw [trap,List.length_append,len]
  rfl

theorem trap_cost (k : ℕ) :
    2^k ≤ (readRaw (trap k)).leaves ∧ 2^k ≤ (readRaw (trap k)).cost := by
  apply forced_cost
  · exact trap_forced k _ (by simp [high,walls])
  · have hh := input_rows (trap k)
    rw [trap_length] at hh
    omega

theorem trap_unsat (k : ℕ) : decideSAT (trap (k+1)) = false := by
  classical
  apply Bool.eq_false_iff.mpr
  rw [Ne,decideSAT,decide_eq_true_eq]
  rintro ⟨w, hw⟩
  rw [trap,bunch,verificaNaFita,List.all_append,List.all_append] at hw
  simp only [Bool.and_eq_true] at hw
  have h := And.intro hw.1 hw.2.1
  simp only [walls,gadget,List.all_cons,List.all_nil,List.any_cons,List.any_nil] at h
  generalize w[0]? = x at h
  generalize w[k+1]? = a at h
  generalize w[k+1+1]? = b at h
  rcases x with _|(_|_) <;> rcases a with _|(_|_) <;> rcases b with _|(_|_) <;> simp at h

theorem lift_charge (c : Cl) : (codificaClausula (liftRow c)).length =
    (codificaClausula c).length + c.length := by
  induction c with
  | nil => rfl
  | cons p c ih =>
    unfold liftRow codificaClausula at *
    simp only [List.map_cons,List.flatMap_cons,List.length_append,List.length_cons] at *
    have h : (codificaLiteral (p.1+1,p.2)).length = (codificaLiteral p).length + 1 := by
      simp [codificaLiteral]
    omega

theorem lift_mass (f : Fm) : mass (liftAll f) = mass f + f.flatten.length := by
  induction f with
  | nil => rfl
  | cons c f ih =>
    have h := lift_charge c
    unfold mass liftAll at *
    simp only [List.map_cons,List.flatten_cons,List.flatMap_cons,List.length_append] at *
    omega

theorem plus_mass (f g : Fm) : mass (f ++ g) = mass f + mass g := by
  simp [mass,List.flatMap_append]

theorem bunch_units (k : ℕ) : (bunch k).flatten.length = 18*k := by
  have hh (f : Fm) : (liftAll f).flatten.length = f.flatten.length := by
    induction f with
    | nil => rfl
    | cons c f ih =>
      change (liftRow c ++ (liftAll f).flatten).length = _
      rw [List.length_append,ih,List.flatten_cons,List.length_append]
      simp [liftRow]
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [bunch,List.flatten_append,List.length_append,hh,ih]
    have : (gadget (k+1)).flatten.length = 18 := rfl
    omega

theorem bunch_mass (k : ℕ) : mass (bunch k) = 15*k^2 + 27*k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [bunch,plus_mass,lift_mass,bunch_units,ih]
    have h : mass (gadget (k+1)) = 12*k+42 := by
      simp [gadget,mass,codificaClausula,codificaLiteral]
      omega
    rw [h]
    ring

theorem tape_size (k : ℕ) : size (trap k) = 15*k^2+31*k+10 := by
  rw [size_mass,trap,plus_mass,bunch_mass]
  have h : mass (walls k) = 4*k+8 := by
    simp [walls,mass,codificaClausula,codificaLiteral]
    omega
  rw [h]
  ring

def swapFirst (k i : ℕ) : ℕ := if i = k then 0 else if i = 0 then k else i
def relabel (k : ℕ) (f : Fm) : Fm :=
  f.map fun c => c.map fun p => (swapFirst k p.1,p.2)

theorem involution (k i : ℕ) : swapFirst k (swapFirst k i) = i := by
  unfold swapFirst
  split_ifs <;> omega

theorem pull_back (k : ℕ) (f : Fm) (h : satisfazivel (relabel k f)) :
    satisfazivel f := by
  obtain ⟨w,hw⟩ := h
  refine ⟨List.ofFn (fun i : Fin (size f) => w[swapFirst k i.val]?.getD false),?_⟩
  simp only [relabel,verificaNaFita,List.all_eq_true,List.forall_mem_map,
    List.any_eq_true,beq_iff_eq] at hw ⊢
  intro c hc
  obtain ⟨v,hv,he⟩ := hw c hc
  obtain ⟨p,hp,rfl⟩ := List.mem_map.mp hv
  refine ⟨p,hp,?_⟩
  rw [List.getElem?_ofFn,dif_pos (enough_bits f c hc p hp)]
  change w[swapFirst k p.1]? = some p.2 at he
  simp [he]

theorem swap_preserves (k : ℕ) (f : Fm) : decideSAT (relabel k f) = decideSAT f := by
  classical
  apply Bool.eq_iff_iff.mpr
  rw [decideSAT,decideSAT,decide_eq_true_eq,decide_eq_true_eq]
  refine ⟨pull_back k f,?_⟩
  intro h
  apply pull_back k
  have eq : relabel k (relabel k f) = f := by
    simp [relabel,List.map_map,Function.comp_def,involution]
  exact eq.symm ▸ h

theorem common_letter (k : ℕ) (c : Cl) (hc : c ∈ bunch k) :
    c.length = 3 ∧ ∃ b, (k,b) ∈ c := by
  induction k generalizing c with
  | zero => simp [bunch] at hc
  | succ k ih =>
    rw [bunch,List.mem_append] at hc
    rcases hc with ha|ha
    · simp only [gadget,List.mem_cons,List.not_mem_nil,or_false] at ha
      rcases ha with rfl|rfl|rfl|rfl|rfl|rfl
      · exact ⟨rfl,true,by simp⟩
      · exact ⟨rfl,false,by simp⟩
      · exact ⟨rfl,false,by simp⟩
      · exact ⟨rfl,true,by simp⟩
      · exact ⟨rfl,true,by simp⟩
      · exact ⟨rfl,false,by simp⟩
    · obtain ⟨a,hm,rfl⟩ := List.mem_map.mp ha
      obtain ⟨hl,b,hb⟩ := ih _ hm
      exact ⟨by simp [liftRow,hl],b,List.mem_map.mpr ⟨(k,b),hb,rfl⟩⟩

theorem trap_first_hits (k : ℕ) : FirstHits (relabel k (trap k)) := by
  intro c hc
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hc
  rw [trap,List.mem_append] at ha
  rcases ha with h|h
  · simp only [walls,List.mem_cons,List.not_mem_nil,or_false] at h
    rcases h with rfl|rfl <;> simp
  · obtain ⟨hl,b,hb⟩ := common_letter k a h
    rw [List.length_map,hl]
    refine ⟨le_rfl,fun _ => ?_⟩
    have m : (0,b) ∈ a.map (fun p => (swapFirst k p.1,p.2)) :=
      List.mem_map.mpr ⟨(k,b),hb,by simp [swapFirst]⟩
    have hitb : hit b (a.map fun p => (swapFirst k p.1,p.2)) = true :=
      List.any_eq_true.mpr ⟨(0,b),m,by simp⟩
    cases b <;> simp [touched,hitb]

theorem trap_expensive (k : ℕ) :
    cheapTest (relabel (k+1) (trap (k+1))) = false := by
  have cnt (b : Bool) : 3 ≤ (side b (relabel (k+1) (trap (k+1)))).length := by
    have eg : (side b (relabel (k+1) (gadget (k+1)))).length = 3 := by
      cases b <;> simp [relabel,gadget,side,touched,hit,swapFirst]
    have app (a f : Fm) : relabel (k+1) (a++f) =
        relabel (k+1) a ++ relabel (k+1) f := by simp [relabel]
    rw [trap,bunch,app,app,side_add,side_add,List.length_append,List.length_append,eg]
    omega
  have big (a b : ℕ) (ha : 3 ≤ a) (hb : 3 ≤ b) : ¬a*b ≤ a+b := by
    nlinarith
  exact decide_eq_false (big _ _ (cnt true) (cnt false))

theorem two_orders (k : ℕ) :
    let f := trap (k+1)
    let g := relabel (k+1) f
    (readRaw f).answer = false ∧ (readRaw g).answer = false ∧
      2^(k+1) ≤ (readRaw f).leaves ∧ (readRaw g).leaves ≤ 2 ∧
      (readRaw g).cost ≤ 2 * allowance (size g) := by
  dsimp only
  have h := first_charged_decision _ (trap_first_hits (k+1)) (trap_expensive k)
  exact ⟨(charged_decision _).1.trans (trap_unsat k),
    h.1.trans ((swap_preserves _ _).trans (trap_unsat k)),
    (trap_cost _).1, h.2.1, h.2.2.2⟩

end Factored418

#print axioms Factored418.side_add
#print axioms Factored418.fixed_add
#print axioms Factored418.lift_high
#print axioms Factored418.no_side
#print axioms Factored418.high_down
#print axioms Factored418.shift_back
#print axioms Factored418.fixed_gadget
#print axioms Factored418.branch_gadget
#print axioms Factored418.trap_forced
#print axioms Factored418.trap_length
#print axioms Factored418.trap_cost
#print axioms Factored418.trap_unsat
#print axioms Factored418.lift_charge
#print axioms Factored418.lift_mass
#print axioms Factored418.plus_mass
#print axioms Factored418.bunch_units
#print axioms Factored418.bunch_mass
#print axioms Factored418.tape_size
#print axioms Factored418.involution
#print axioms Factored418.pull_back
#print axioms Factored418.swap_preserves
#print axioms Factored418.common_letter
#print axioms Factored418.trap_first_hits
#print axioms Factored418.trap_expensive
#print axioms Factored418.two_orders
