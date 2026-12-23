import TGLExt.Pareamento418.Network
import TGLExt.Pareamento418.Layers


/-! Bound the encoded input length by charging both clauses of every ordered pair. -/
set_option autoImplicit false
namespace Pair418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418

theorem range_mass (n budget : ℕ) (f : ℕ → Fm)
    (h : ∀ i, i < n → mass (f i) ≤ budget) :
    mass ((List.range n).flatMap f) ≤ n * budget := by
  induction n with
  | zero => simp [mass]
  | succ n ih =>
    have step := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have addMass (x y : Fm) : mass (x ++ y) = mass x + mass y := by
      simp [mass, List.flatMap_append]
    rw [List.range_succ, List.flatMap_append, addMass, Nat.succ_mul]
    simp only [List.flatMap_cons, List.flatMap_nil, List.append_nil]
    exact Nat.add_le_add step (h n (Nat.lt_succ_self n))

theorem edge_mass (n i j : ℕ) (hi : i < n) (hj : j < n) :
    mass (edge n i j) ≤ 2 * (n*n + 4*n + 4) := by
  have prod : i*n ≤ n*n := Nat.mul_le_mul_right n hi.le
  simp [edge, tag, mass, codificaClausula, codificaLiteral]
  omega

theorem network_bound (n : ℕ) :
    PaidCut418.size (network n) ≤ n*n*(2*(n*n + 4*n + 4)) + 2 := by
  rw [size_mass, network, Nat.mul_assoc n n]
  refine Nat.add_le_add_right ?_ 2
  refine range_mass n _ _ (fun i hi => ?_)
  exact range_mass n _ _ (fun j hj => edge_mass n i j hi hj)

end Pair418

#print axioms Pair418.range_mass
#print axioms Pair418.edge_mass
#print axioms Pair418.network_bound

set_option autoImplicit false
set_option maxHeartbeats 4000000
namespace Pair418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418

def lockPair (n i : ℕ) : Fm :=
  [[(i,true),(tag n i i,false)],[(i,false),(tag n i i,true)]]
def protectedNet (n : ℕ) : Fm :=
  network n ++ (List.range n).flatMap (lockPair n)

def liveEdge (e : ℕ ≃ ℕ) (w : List Bool) (n i j : ℕ) : Prop :=
  (w[e (tag n i j)]? = some true ∨ w[e i]? = some true ∨ w[e j]? = some false) ∧
  (w[e (tag n i j)]? = some true ∨ w[e i]? = some false ∨ w[e j]? = some true)
def linked (e : ℕ ≃ ℕ) (w : List Bool) (n i : ℕ) : Prop :=
  (w[e i]? = some true ∨ w[e (tag n i i)]? = some false) ∧
  (w[e i]? = some false ∨ w[e (tag n i i)]? = some true)

theorem net_iff (e : ℕ ≃ ℕ) (w : List Bool) (n : ℕ) :
    verificaNaFita (renameAll e (protectedNet n)) w = true ↔
      (∀ i < n, ∀ j < n, liveEdge e w n i j) ∧ (∀ i < n, linked e w n i) := by
  simp only [verificaNaFita,renameAll,List.all_eq_true,List.mem_map,protectedNet,
    List.mem_append,network,List.mem_flatMap,List.mem_range]
  constructor
  · intro h
    constructor
    · intro i hi j hj
      have a := h _ ⟨_,Or.inl ⟨i,hi,j,hj,show [(tag n i j,true),(i,true),(j,false)] ∈ edge n i j from
        List.mem_cons_self⟩,rfl⟩
      have b := h _ ⟨_,Or.inl ⟨i,hi,j,hj,show [(tag n i j,true),(i,false),(j,true)] ∈ edge n i j from
        by simp [edge]⟩,rfl⟩
      exact ⟨by simpa using a,by simpa using b⟩
    · intro i hi
      have a := h _ ⟨_,Or.inr ⟨i,hi,show [(i,true),(tag n i i,false)] ∈ lockPair n i from
        List.mem_cons_self⟩,rfl⟩
      have b := h _ ⟨_,Or.inr ⟨i,hi,show [(i,false),(tag n i i,true)] ∈ lockPair n i from
        by simp [lockPair]⟩,rfl⟩
      exact ⟨by simpa using a,by simpa using b⟩
  · rintro ⟨edges,locks⟩ _ ⟨c,hc,rfl⟩
    rcases hc with ⟨i,hi,j,hj,hc⟩ | ⟨i,hi,hc⟩
    · simp [edge] at hc
      rcases hc with rfl | rfl
      · simpa using (edges i hi j hj).1
      · simpa using (edges i hi j hj).2
    · simp [lockPair] at hc
      rcases hc with rfl | rfl
      · simpa using (locks i hi).1
      · simpa using (locks i hi).2

theorem cannot_finish (n : ℕ) (e : ℕ ≃ ℕ) (w : List Bool) (hw :
    verificaNaFita (renameAll e (protectedNet n)) w = true) (i : ℕ) (hi : i < n) :
    e i < w.length := by
  have h := ((net_iff e w n).mp hw).2 i hi
  by_contra! late
  unfold linked at h
  rw [List.getElem?_eq_none late] at h
  simp at h
  rw [h.1] at h
  simp at h

theorem wire_bound (e : ℕ ≃ ℕ) (n i j : ℕ) (hi : i < n) (hj : j < n) :
    e i < size (renameAll e (protectedNet n)) ∧
    e (tag n i j) < size (renameAll e (protectedNet n)) := by
  have hc : [(tag n i j,true),(i,true),(j,false)] ∈ protectedNet n :=
    List.mem_append.mpr (Or.inl (List.mem_flatMap.mpr ⟨i,List.mem_range.mpr hi,
      List.mem_flatMap.mpr ⟨j,List.mem_range.mpr hj,List.mem_cons_self⟩⟩))
  have hm : [(e (tag n i j),true),(e i,true),(e j,false)] ∈ renameAll e (protectedNet n) :=
    List.mem_map.mpr ⟨_,hc,rfl⟩
  exact ⟨enough_bits _ _ hm (e i,true) (by simp),enough_bits _ _ hm (e (tag n i j),true) (by simp)⟩

open Classical in
noncomputable def control (n : ℕ) (v : ℕ → Bool) (pair : ℕ → ℕ → Prop) (p : ℕ) : Bool :=
  if p < n then v p else
  let i := (p-n)/n
  let j := (p-n)%n
  if i=j then v i else if pair i j then false else true

theorem read_tag (n i j : ℕ) (hj : j < n) (v : ℕ → Bool) (pair : ℕ → ℕ → Prop) :
    control n v pair (tag n i j) =
      (if i=j then v i else @ite Bool (pair i j) (Classical.propDecidable _) false true) := by
  have d : (i*n+j)/n = i := by
    rw [Nat.add_comm,Nat.mul_comm i,Nat.add_mul_div_left _ _ (by omega),Nat.div_eq_of_lt hj,Nat.zero_add]
  have m : (i*n+j)%n = j := by
    rw [Nat.add_comm,Nat.mul_comm i,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt hj]
  unfold control tag
  rw [if_neg (by omega),Nat.add_assoc,Nat.add_sub_cancel_left]
  exact congrArg (fun p : ℕ × ℕ =>
    if p.1=p.2 then v p.1 else @ite Bool (pair p.1 p.2) (Classical.propDecidable _) false true)
    (show ((i*n+j)/n,(i*n+j)%n)=(i,j) from Prod.ext d m)

def chunk (k l : ℕ) (f : ℕ → Bool) : List Bool :=
  (List.range l).map fun i => f (k+i)
theorem chunk_len (k l : ℕ) (f : ℕ → Bool) : (chunk k l f).length = l := by simp [chunk]
theorem chunk_get (k l : ℕ) (f : ℕ → Bool) (i : ℕ) (hi : i < l) :
    (chunk k l f)[i]? = some (f (k+i)) := by
  simp [chunk,hi]

theorem splice (k l : ℕ) (f g : ℕ → Bool) (i : ℕ) (hi : i < l) :
    (chunk 0 k f ++ chunk k l g)[i]? = some (if i < k then f i else g i) := by
  by_cases a : i < k
  · rw [List.getElem?_append_left (by rw [chunk_len];exact a),chunk_get _ _ _ _ a,
      Nat.zero_add,if_pos a]
  · rw [List.getElem?_append_right (by rw [chunk_len];omega),chunk_len,
      chunk_get _ _ _ _ (by omega),Nat.add_sub_of_le (by omega),if_neg a]

end Pair418
set_option autoImplicit false
set_option maxHeartbeats 4000000
namespace Pair418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418

variable {t : ℕ}

def connects (a b : Fin t → ℕ) (i j : ℕ) : Prop := ∃ r, a r = i ∧ b r = j

open Classical in
noncomputable def color (a b : Fin t → ℕ) (x : Fin t → Bool) (i : ℕ) : Bool :=
  if ∃ r, (a r = i ∨ b r = i) ∧ x r = true then true else false

theorem colors (a b : Fin t → ℕ) (ha : Function.Injective a) (hb : Function.Injective b)
    (sep : ∀ i j, a i ≠ b j) (x : Fin t → Bool) (r : Fin t) :
    color a b x (a r) = x r ∧ color a b x (b r) = x r := by
  constructor
  · unfold color
    split
    · next h =>
      obtain ⟨s,h1,h2⟩ := h
      rcases h1 with e | e
      · rwa [← ha e,eq_comm]
      · exact absurd e.symm (sep r s)
    · next h =>
      cases e : x r with
      | true => exact absurd ⟨r,Or.inl rfl,e⟩ h
      | false => rfl
  · unfold color
    split
    · next h =>
      obtain ⟨s,h1,h2⟩ := h
      rcases h1 with e | e
      · exact absurd e (sep s r)
      · rwa [← hb e,eq_comm]
    · next h =>
      cases e : x r with
      | true => exact absurd ⟨r,Or.inr rfl,e⟩ h
      | false => rfl

noncomputable def paint (n : ℕ) (e : ℕ ≃ ℕ) (a b : Fin t → ℕ)
    (x : Fin t → Bool) (i : ℕ) :=
  control n (color a b x) (connects a b) (e.symm i)

noncomputable def leftPart (n k : ℕ) (e : ℕ ≃ ℕ) (a b : Fin t → ℕ) (x : Fin t → Bool) :=
  chunk 0 k (paint n e a b x)
noncomputable def rightPart (n k : ℕ) (e : ℕ ≃ ℕ) (a b : Fin t → ℕ) (x : Fin t → Bool) :=
  chunk k (size (renameAll e (protectedNet n))) (paint n e a b x)
noncomputable def word (n k : ℕ) (e : ℕ ≃ ℕ) (a b : Fin t → ℕ) (x y : Fin t → Bool) :=
  leftPart n k e a b x ++ rightPart n k e a b y

theorem at_key (n k : ℕ) (e : ℕ ≃ ℕ) (a b : Fin t → ℕ) (x y : Fin t → Bool)
    (i : ℕ) (h : e i < size (renameAll e (protectedNet n))) :
    (word n k e a b x y)[e i]? = some
      (if e i < k then control n (color a b x) (connects a b) i
       else control n (color a b y) (connects a b) i) := by
  unfold word leftPart rightPart
  rw [splice _ _ _ _ _ h]
  simp only [paint,Equiv.symm_apply_apply]

theorem diagonal (n k : ℕ) (e : ℕ ≃ ℕ) (a b : Fin t → ℕ)
    (ha : Function.Injective a) (hb : Function.Injective b) (sep : ∀ i j, a i ≠ b j)
    (x : Fin t → Bool) :
    verificaNaFita (renameAll e (protectedNet n)) (word n k e a b x x) = true := by
  classical
  have key (i : ℕ) (hi : i < n) :
      (word n k e a b x x)[e i]? = some (color a b x i) := by
    rw [at_key _ _ _ _ _ _ _ _ (wire_bound e n i i hi hi).1,ite_self,control,if_pos hi]
  have tg (i j : ℕ) (hi : i < n) (hj : j < n) :
      (word n k e a b x x)[e (tag n i j)]? = some
        (if i=j then color a b x i else if connects a b i j then false else true) := by
    rw [at_key _ _ _ _ _ _ _ _ (wire_bound e n i j hi hj).2,ite_self,read_tag _ _ _ hj]
  apply (net_iff _ _ _).mpr
  constructor
  · intro i hi j hj
    unfold liveEdge
    rw [key i hi,key j hj,tg i j hi hj]
    by_cases h : i = j
    · subst j
      cases color a b x i <;> simp
    · rw [if_neg h]
      by_cases q : connects a b i j
      · rw [if_pos q]
        obtain ⟨r,rfl,rfl⟩ := q
        have hcol := colors a b ha hb sep x r
        rw [hcol.1,hcol.2]
        cases x r <;> simp
      · simp [q]
  · intro i hi
    unfold linked
    rw [key i hi,tg i i hi hi,if_pos rfl]
    cases color a b x i <;> simp

theorem exact_pair (n k : ℕ) (e : ℕ ≃ ℕ) (a b : Fin t → ℕ)
    (ha : Function.Injective a) (hb : Function.Injective b)
    (hl : ∀ i, a i < n ∧ e (a i) < k) (hr : ∀ i, b i < n ∧ k ≤ e (b i))
    (x y : Fin t → Bool) :
    verificaNaFita (renameAll e (protectedNet n)) (word n k e a b x y) = true ↔ x = y := by
  classical
  have sep (i j) : a i ≠ b j := fun eq => by
    have h := (hl i).2
    rw [eq] at h
    exact Nat.not_lt.mpr (hr j).2 h
  constructor
  · intro h
    funext r
    obtain ⟨ai,al⟩ := hl r
    obtain ⟨bi,br⟩ := hr r
    have pair : connects a b (a r) (b r) := ⟨r,rfl,rfl⟩
    have w := ((net_iff _ _ _).mp h).1 _ ai _ bi
    have off (z : Fin t → Bool) :
        control n (color a b z) (connects a b) (tag n (a r) (b r)) = false := by
      rw [read_tag _ _ _ bi,if_neg (sep _ _),if_pos pair]
    have vx : control n (color a b x) (connects a b) (a r) = x r := by
      rw [control,if_pos ai,(colors a b ha hb sep x r).1]
    have vy : control n (color a b y) (connects a b) (b r) = y r := by
      rw [control,if_pos bi,(colors a b ha hb sep y r).2]
    unfold liveEdge at w
    rw [at_key _ _ _ _ _ _ _ _ (wire_bound e n _ _ ai bi).2,off,off,ite_self,
        at_key _ _ _ _ _ _ _ _ (wire_bound e n _ _ ai bi).1,if_pos al,vx,
        at_key _ _ _ _ _ _ _ _ (wire_bound e n _ _ bi ai).1,if_neg (Nat.not_lt.mpr br),vy] at w
    cases hx : x r <;> cases hy : y r <;> simp [hx,hy] at w ⊢
  · rintro rfl
    exact diagonal _ _ _ _ _ ha hb sep x

end Pair418
set_option autoImplicit false
set_option maxHeartbeats 4000000
namespace Pair418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418

open TGLExt.OPontoDeContradicao TGLExt.ONomeEABordaDasMortas

def verdict (l : List Fm) : Option Bool :=
  if [] ∈ l then some true else if l.all (fun g => g == [[]]) then some false else none

def tick (l : List Fm) : List Fm :=
  if (verdict l).isSome then l else (advance l).1

theorem yes_iff (f : Fm) (k : ℕ) :
    verdict (camada f k) = some true ↔
      ∃ w : List Bool, w.length = k ∧ verificaNaFita f w = true := by
  have e : verdict (camada f k) = some true ↔ [] ∈ camada f k := by
    unfold verdict
    split_ifs <;> simp_all
  rw [e]
  constructor
  · intro h
    obtain ⟨w,len,eq⟩ := mem_camada f k [] h
    exact ⟨w,len,(accepts_iff f w).mpr eq.symm⟩
  · rintro ⟨w,len,h⟩
    have hm := camada_mem f w
    rwa [len,(accepts_iff f w).mp h] at hm

theorem no_iff (f : Fm) (k : ℕ) :
    verdict (camada f k) = some false ↔ PontoDeContradicao f k := by
  have eq : (camada f k).all (fun g => g == [[]]) = true ↔ PontoDeContradicao f k := by
    rw [List.all_eq_true]
    simp only [beq_iff_eq]
    constructor
    · intro h w hw
      apply h
      rw [← hw]
      exact camada_mem _ _
    · intro h g hg
      obtain ⟨w,hw,rfl⟩ := mem_camada _ _ _ hg
      exact h w hw
  unfold verdict
  by_cases h : [] ∈ camada f k
  · rw [if_pos h]
    have hn : ¬ PontoDeContradicao f k := by
      intro hp
      have := depois_do_ponto f k k hp le_rfl [] h
      contradiction
    simp [hn]
  · rw [if_neg h,← eq]
    split <;> simp_all <;> assumption

theorem sound (f : Fm) (k : ℕ) (v : Bool) (h : verdict (camada f k) = some v) :
    decideSAT f = v := by
  cases v with
  | true =>
    obtain ⟨w,_,ok⟩ := (yes_iff _ _).mp h
    simp only [decideSAT,decide_eq_true_eq]
    exact ⟨w,ok⟩
  | false =>
    simp only [decideSAT,decide_eq_false_iff_not]
    exact com_ponto_nao_ha_nome f k ((no_iff _ _).mp h)

theorem by_depth (f : Fm) (n : ℕ) (bound : ∀ c ∈ f, ∀ p ∈ c, p.1 < n) :
    verdict (camada f n) ≠ none := by
  rcases todo_traco_tem_borda f n bound with h | ⟨w,len,h,_⟩
  · rw [(no_iff _ _).mpr h];simp
  · rw [(yes_iff _ _).mpr ⟨w,len,h⟩];simp

theorem always_stops (f : Fm) : ∃ k, verdict (camada f k) ≠ none :=
  ⟨size f,by_depth _ _ (enough_bits f)⟩

-- Certificate of first hitting time. No time argument enters tick or verdict.
noncomputable def hit (f : Fm) := Nat.find (always_stops f)

theorem hit_le (f : Fm) (n : ℕ) (bound : ∀ c ∈ f, ∀ p ∈ c, p.1 < n) :
    hit f ≤ n := Nat.find_min' (always_stops f) (by_depth f n bound)

theorem at_hit (f : Fm) : verdict (camada f (hit f)) = some (decideSAT f) := by
  have h : verdict (camada f (hit f)) ≠ none := Nat.find_spec (always_stops f)
  cases e : verdict (camada f (hit f)) with
  | none => contradiction
  | some b => rw [sound f _ b e]

theorem before (f : Fm) (k : ℕ) (h : k < hit f) : verdict (camada f k) = none :=
  not_ne_iff.mp (Nat.find_min (always_stops f) h)

theorem walk (f : Fm) (k : ℕ) :
    tick^[k] [norm f] = camada f (min k (hit f)) := by
  induction k with
  | zero => simp [camada]
  | succ k ih =>
    rw [Function.iterate_succ_apply',ih]
    by_cases h : k < hit f
    · rw [min_eq_left h.le,min_eq_left h,tick,before _ _ h]
      exact (advance_paid _).1
    · rw [min_eq_right (by omega),min_eq_right (by omega),tick,at_hit]
      rfl

theorem first_fixed (f : Fm) (k : ℕ) :
    tick (tick^[k] [norm f]) = tick^[k] [norm f] ↔ hit f ≤ k := by
  constructor
  · intro fix
    by_contra! lt
    obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le lt.le
    have e : tick^[hit f] [norm f] = tick^[k] [norm f] := by
      rw [hj,Nat.add_comm,Function.iterate_add_apply,Function.iterate_fixed fix]
    rw [walk,walk,min_self,min_eq_left lt.le] at e
    have a := at_hit f
    rw [e,before _ _ lt] at a
    contradiction
  · intro h
    rw [walk,min_eq_right h,tick,at_hit]
    rfl

theorem rerun (f : Fm) (k : ℕ) :
    verdict (tick^[k] [norm f]) = if hit f ≤ k then some (decideSAT f) else none := by
  rw [walk]
  split
  · next h => rw [min_eq_right h,at_hit]
  · next h => rw [min_eq_left (by omega),before _ _ (by omega)]

theorem zero_one (f : Fm) (k : ℕ) (fixed : tick (tick^[k] [norm f]) = tick^[k] [norm f]) :
    (verdict (tick^[k] [norm f]) = some true ↔ satisfazivel f) ∧
    (verdict (tick^[k] [norm f]) = some false ↔ PontoDeContradicao f (hit f)) := by
  rw [walk,min_eq_right ((first_fixed _ _).mp fixed),no_iff,at_hit]
  simp [decideSAT]

-- Per pass: inspect the entire layer twice, charge once per inspected record,
-- plus every generated child and all residual comparisons in advance.
def bill (l : List Fm) := 2*l.length + (if (verdict l).isSome then 0 else (advance l).2)

theorem unit_price (l : List Fm) :
    2*l.length ≤ bill l ∧ bill l ≤ 4*l.length + 2*l.length*l.length := by
  have := (advance_paid l).2
  unfold bill
  split <;> omega

def ledger (f : Fm) : ℕ → ℕ
  | 0 => bill (camada f 0)
  | k+1 => ledger f k + bill (camada f (k+1))

theorem ledger_lower (f : Fm) (k d : ℕ) (le : k ≤ d) :
    2*(camada f k).length ≤ ledger f d := by
  induction d with
  | zero =>
    have : k=0 := by omega
    rw [this,ledger];exact (unit_price _).1
  | succ d ih =>
    rw [ledger]
    by_cases h : k = d+1
    · rw [h]; exact (unit_price _).1.trans (Nat.le_add_left _ _)
    · exact (ih (by omega)).trans (Nat.le_add_right _ _)

theorem ledger_upper (f : Fm) (d r : ℕ) (w : ∀ k ≤ d, (camada f k).length ≤ r) :
    ledger f d ≤ (d+1)*(4*r+2*r*r) := by
  have h (k : ℕ) (hk : k ≤ d) : bill (camada f k) ≤ 4*r+2*r*r := by
    have e := w k hk
    exact (unit_price _).2.trans (by gcongr)
  induction d with
  | zero => simpa [ledger] using h 0 le_rfl
  | succ d ih =>
    rw [ledger,Nat.succ_mul (d+1)]
    exact Nat.add_le_add (ih (fun k hk => w _ (by omega)) (fun k hk => h _ (by omega))) (h _ le_rfl)

end Pair418
#print axioms Pair418.net_iff
#print axioms Pair418.cannot_finish
#print axioms Pair418.wire_bound
#print axioms Pair418.read_tag
#print axioms Pair418.chunk_len
#print axioms Pair418.chunk_get
#print axioms Pair418.splice
#print axioms Pair418.colors
#print axioms Pair418.at_key
#print axioms Pair418.diagonal
#print axioms Pair418.exact_pair
#print axioms Pair418.yes_iff
#print axioms Pair418.no_iff
#print axioms Pair418.sound
#print axioms Pair418.by_depth
#print axioms Pair418.always_stops
#print axioms Pair418.hit_le
#print axioms Pair418.at_hit
#print axioms Pair418.before
#print axioms Pair418.walk
#print axioms Pair418.first_fixed
#print axioms Pair418.rerun
#print axioms Pair418.zero_one
#print axioms Pair418.unit_price
#print axioms Pair418.ledger_lower
#print axioms Pair418.ledger_upper
