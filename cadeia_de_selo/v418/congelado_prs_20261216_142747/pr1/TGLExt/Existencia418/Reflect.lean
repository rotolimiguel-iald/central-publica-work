import TGLExt.Existencia418.Window
set_option autoImplicit false
set_option maxHeartbeats 1400000
namespace Exist418

def mirror (m : Nat) (f : Formula) : Formula :=
  f.map fun c => c.map (fun p => (m-p.1,p.2))

theorem involution (m : Nat) (f : Formula) (h : ∀ c ∈ f, ∀ p ∈ c, p.1 ≤ m) :
    mirror m (mirror m f) = f := by
  simp only [mirror,List.map_map]
  conv => rhs; rw [← List.map_id f]
  apply List.map_congr_left
  intro c hc
  simp only [Function.comp_apply,List.map_map,id_eq]
  conv => rhs; rw [← List.map_id c]
  apply List.map_congr_left
  intro p hp
  have a := h c hc p hp
  change (m-(m-p.1),p.2) = p
  rw [Nat.sub_sub_self a]

theorem pull_model (m : Nat) (f : Formula) : finiteSAT (mirror m f) → finiteSAT f := by
  rw [← finite_iff, ← finite_iff, answer_iff, answer_iff]
  rintro ⟨x,h⟩
  refine ⟨fun i => x (m-i),?_⟩
  intro c hc
  have g := h _ (List.mem_map.mpr ⟨c,hc,rfl⟩)
  simpa only [litOK,List.any_map,Function.comp_def] using g

theorem finite_mirror (m : Nat) (f : Formula) (h : ∀ c ∈ f, ∀ p ∈ c, p.1 ≤ m) :
    finiteSAT (mirror m f) ↔ finiteSAT f := by
  refine ⟨pull_model _ _,fun a => pull_model m _ ?_⟩
  rw [involution m f h]
  exact a

theorem local_bound (n : Nat) : ∀ c ∈ localChain n, ∀ p ∈ c, p.1 ≤ 3*n := by
  intro c hc p hp
  have a := (chain_aligned n).1 p.1 (List.mem_flatMap.mpr ⟨encode c,
    List.mem_map.mpr ⟨c,hc,rfl⟩,List.mem_map.mpr ⟨p,hp,rfl⟩⟩)
  omega

def newLabels (n : Nat) : Formula :=
  [(3*n-0,true)] :: [(3*n-n,false)] ::
    (List.range n).flatMap (fun i =>
      let c := fun (s : Bool) =>
        [(3*n-i,false),(3*n-(n+1+2*i+s.toNat),true),(3*n-(i+1),true)]
      [c false,c true])

theorem relabel (n : Nat) : mirror (3*n) (localChain n) = newLabels n := by
  simp only [mirror,localChain,newLabels,List.map_cons,List.map_nil,List.map_flatMap]

theorem undo (n : Nat) : mirror (3*n) (newLabels n) = localChain n := by
  rw [← relabel]
  exact involution _ _ (local_bound n)

theorem same_bit (n : Nat) : finiteSAT (newLabels n) ↔ finiteSAT (localChain n) := by
  rw [← relabel]
  exact finite_mirror _ _ (local_bound n)

theorem front_load_cons (c : Clause) (d : DB) :
    loadDB (encode c::d) = loadDB d + c.length + 2 := by
  unfold loadDB support
  simp only [List.length_cons, List.flatMap_cons, List.length_append]
  have e : (encode c).scope.length = c.length := List.length_map _
  have a : (encode c).rows.length = 1 := rfl
  omega

theorem front_load_edges (n : Nat) (l : List Nat) :
    loadDB (((l.flatMap fun i =>
      [[(i,false),(n+1+2*i+false.toNat,true),(i+1,true)], [(i,false),(n+1+2*i+true.toNat,true),(i+1,true)]])).map encode) = 10*l.length + 1 := by
  induction l with
  | nil => rfl
  | cons i l ih =>
    rw [List.flatMap_cons, List.cons_append, List.cons_append, List.nil_append,
        List.map_cons, List.map_cons, front_load_cons, front_load_cons, ih, List.length_cons]
    simp only [List.length_cons,List.length_nil]
    omega

theorem front_chain_load (n : Nat) :
    loadDB ((localChain n).map encode) = 10*n+7 := by
  rw [localChain,List.map_cons,List.map_cons,front_load_cons,front_load_cons,front_load_edges n (List.range n),
      List.length_range,List.length_singleton,List.length_singleton]

def frontPaidDown (k : Nat) (f : Formula) :=
  let d := f.map encode
  (loadDB d)^2 + bill (down k) d


theorem cheap (n : Nat) : frontPaidDown (3*n+1) (localChain n) ≤ (6*n+4)*(30*n+9)^2 := by
  have a := front_chain_load n
  have k := (same_chain n).2.1
  have u := budget (down (3*n+1)) ((localChain n).map encode) (30*n+9) (by omega)
  rw [down_length] at u
  have v : loadDB ((localChain n).map encode) ^ 2 ≤ (30*n+9)^2 :=
    Nat.pow_le_pow_left (by omega) 2
  rw [show 6*n+4 = (2*(3*n+1)+1)+1 by omega, Nat.succ_mul (2*(3*n+1)+1) ((30*n+9)^2),
       Nat.add_comm _ ((30*n+9)^2)]
  exact Nat.add_le_add v u

end Exist418

#print axioms Exist418.involution
#print axioms Exist418.pull_model
#print axioms Exist418.finite_mirror
#print axioms Exist418.local_bound
#print axioms Exist418.relabel
#print axioms Exist418.undo
#print axioms Exist418.same_bit
#print axioms Exist418.front_load_cons
#print axioms Exist418.front_load_edges
#print axioms Exist418.front_chain_load
#print axioms Exist418.cheap
