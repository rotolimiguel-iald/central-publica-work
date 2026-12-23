import ReadPR
/-! A fixed point of the concrete width-three list operator on an inconsistent
    CNF with no empty clause. All four vertex constraints are parity checks. -/
set_option autoImplicit false
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096
namespace LocalPR418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoComoProjecao TGLExt.OFechoTruncado

abbrev Row := List (ℕ × Bool)
abbrev Formula := List Row

/-- Exclude four words. The charge chooses the required parity of the vertex. -/
def vertex (p : Bool) (i j k : ℕ) : Formula :=
  [[(i,true),(j,true),(k,p)],[(i,true),(j,false),(k,!p)],
   [(i,false),(j,true),(k,!p)],[(i,false),(j,false),(k,p)]]

def tetra (p : Bool) : Formula :=
  vertex p 0 1 2 ++ vertex false 0 3 4 ++ vertex false 1 3 5 ++ vertex false 2 4 5

def checkBit (s : Bool) (x y z : Option Bool) : Bool :=
  let row := fun (a b c : Bool) =>
    ((x == some a) || ((y == some b) || ((z == some c) || false)))
  row true true s && (row true false (!s) && (row false true (!s) &&
    (row false false s && true)))

theorem vertex_read (w : List Bool) (s : Bool) (i j k : ℕ) :
    verificaNaFita (vertex s i j k) w = checkBit s w[i]? w[j]? w[k]? := by
  rfl

theorem parity_bit : ∀ (s : Bool) (x y z : Option Bool), checkBit s x y z = true →
    ((x.getD false ^^ y.getD false) ^^ z.getD false) = s := by decide

theorem incompatible : ∀ a b c d e f : Bool,
    ((a ^^ b) ^^ c) = true → ((a ^^ d) ^^ e) = false →
    ((b ^^ d) ^^ f) = false → ((c ^^ e) ^^ f) = false → False := by decide

theorem tetra_unsat : ¬ satisfazivel (tetra true) := by
  rintro ⟨w,hw⟩
  unfold tetra verificaNaFita at hw
  simp only [List.all_append, Bool.and_eq_true] at hw
  obtain ⟨⟨⟨ha,hb⟩,hc⟩,hd⟩ := hw
  have rule (p : Bool) (i j k : ℕ) (h : verificaNaFita (vertex p i j k) w = true) :
      ((w[i]?.getD false ^^ w[j]?.getD false) ^^ w[k]?.getD false) = p :=
    parity_bit _ _ _ _ ((vertex_read _ _ _ _ _).symm.trans h)
  exact incompatible _ _ _ _ _ _ (rule true 0 1 2 ha) (rule false 0 3 4 hb)
    (rule false 1 3 5 hc) (rule false 2 4 5 hd)

theorem tetra_sat : satisfazivel (tetra false) :=
  ⟨[false,false,false,false,false,false],by decide⟩

def survives (f : Formula) (n : ℕ) : Bool :=
  (List.range n).all fun i => f.all fun c =>
    decide (2 ≤ (tira i true c).length) && decide (2 ≤ (tira i false c).length)

theorem two_left : ∀ p : Bool, survives (tetra p) 6 = true := by decide

theorem no_new_rows (f : Formula) (n : ℕ) (h : survives f n = true) :
    passoK 3 n f = f := by
  have no : ((resolventes n f).filter fun c => decide (c.length ≤ 3)) = [] := by
    apply List.eq_nil_iff_forall_not_mem.mpr
    intro e he
    obtain ⟨hm,hw⟩ := List.mem_filter.mp he
    obtain ⟨i,hi,hi'⟩ := List.mem_flatMap.mp hm
    obtain ⟨c,hc,hc'⟩ := List.mem_flatMap.mp hi'
    obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc'
    have hh := List.all_eq_true.mp h i hi
    have ha := of_decide_eq_true (Bool.and_eq_true_iff.mp (List.all_eq_true.mp hh c hc)).1
    have hb := of_decide_eq_true (Bool.and_eq_true_iff.mp (List.all_eq_true.mp hh d hd)).2
    have hw' := of_decide_eq_true hw
    rw [resolvente,List.length_append] at hw'
    omega
  rw [passoK,no,List.append_nil]

theorem stationary (p : Bool) (t : ℕ) : sucK 3 6 t (tetra p) = tetra p := by
  induction t with
  | zero => rfl
  | succ t ih => rw [sucK,ih,no_new_rows _ _ (two_left p)]

theorem exact_gap :
    ([] : Row) ∈ fecho (inscrita (tetra true)) ∧
    (∀ t, ([] : Row) ∉ sucK 3 6 t (tetra true)) ∧
    satisfazivel (tetra false) ∧ (∀ t, sucK 3 6 t (tetra false) = tetra false) := by
  refine ⟨(a_resposta_esta_no_ponto_fixo _).mpr tetra_unsat,?_,tetra_sat,stationary false⟩
  intro t
  rw [stationary]
  decide

end LocalPR418

#print axioms LocalPR418.vertex_read
#print axioms LocalPR418.parity_bit
#print axioms LocalPR418.incompatible
#print axioms LocalPR418.tetra_unsat
#print axioms LocalPR418.tetra_sat
#print axioms LocalPR418.two_left
#print axioms LocalPR418.no_new_rows
#print axioms LocalPR418.stationary
#print axioms LocalPR418.exact_gap
