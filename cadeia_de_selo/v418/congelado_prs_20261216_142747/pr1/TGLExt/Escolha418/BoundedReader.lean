import TGLExt.Escolha418.Reader
import TGLExt.PalavraCNF418.Choice

/-! A bounded-depth derivation in the exact maximum-pivot sucK of the PR.
    A width cut is applied only to new resolvents, not to initial clauses.
    The depth is not a bound on the cost of materializing a round. -/
set_option autoImplicit false
set_option maxHeartbeats 1800000
namespace Reader418
open Exist418 Word418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto
open TGLExt.AMorteDoNomeEARessurreicaoDaPalavra TGLExt.OLeitorFiel

def missed (u : Bits) (p : ℕ × Bool) : Prop :=
  p.1 < u.length ∧ u[p.1]? ≠ some p.2

def blocked (u : Bits) (c : Clause) : Prop := ∀ p ∈ c, missed u p

theorem width (u : Bits) (c : Clause) (h : blocked u c) (nd : c.Nodup) :
    c.length ≤ u.length := by
  let pool := List.ofFn fun i : Fin u.length => (i.val,!(u.get i))
  have sub : c ⊆ pool := by
    intro p hp
    obtain ⟨lt,ne⟩ := h p hp
    rw [List.getElem?_eq_getElem lt] at ne
    have e : (!(u[p.1])) = p.2 := by
      cases v : u[p.1] <;> cases w : p.2 <;> simp_all
    exact List.mem_ofFn.mpr ⟨⟨p.1,lt⟩,Prod.ext rfl e⟩
  have a := (List.subperm_of_subset nd sub).length_le
  simpa [pool] using a

theorem split_miss (u : Bits) (b : Bool) (p : ℕ × Bool)
    (h : missed (u ++ [b]) p) : missed u p ∨ p = (u.length,!b) := by
  obtain ⟨lt,ne⟩ := h
  rw [List.length_append,List.length_singleton] at lt
  by_cases h' : p.1 < u.length
  · rw [antes u b p.1 h'] at ne
    exact Or.inl ⟨h',ne⟩
  have e : p.1 = u.length := by omega
  rw [e,ultima u b _ rfl] at ne
  right
  apply Prod.ext e
  change p.2 = !b
  cases b <;> cases a : p.2 <;> simp_all

theorem without_pivot (u : Bits) (b : Bool) (c : Clause)
    (h : blocked (u ++ [b]) c) (no : (u.length,!b) ∉ c) : blocked u c := by
  intro p hp
  exact (split_miss u b p (h p hp)).resolve_right (fun e => no (e ▸ hp))

theorem stripped (u : Bits) (b : Bool) (c : Clause)
    (h : blocked (u ++ [b]) c) : blocked u (tira u.length (!b) c) := by
  intro p hp
  obtain ⟨mem,ne⟩ := mem_tira _ _ _ _ hp
  exact (split_miss u b p (h p mem)).resolve_right (fun e =>
    ne ⟨congrArg Prod.fst e,congrArg Prod.snd e⟩)

theorem merge (u : Bits) (g : Formula) (k n : ℕ)
    (lt : u.length < n) (wk : n ≤ k+1)
    (left : ∃ c ∈ g, blocked (u ++ [false]) c)
    (right : ∃ d ∈ g, blocked (u ++ [true]) d) :
    ∃ e ∈ passoK k n g, blocked u e := by
  obtain ⟨c,hc,bc⟩ := left
  obtain ⟨d,hd,bd⟩ := right
  by_cases pc : (u.length,true) ∈ c
  · by_cases pd : (u.length,false) ∈ d
    · have lim (b : Bool) (t : Clause) (h : blocked (u ++ [b]) t) :
          ∀ p ∈ t, p.1 ≤ u.length := by
        intro p hp
        have a := (h p hp).1
        rw [List.length_append,List.length_singleton] at a
        omega
      have inG := mem_resolventes_intro n g u.length lt c d hc hd pc pd
        (lim false c bc) (lim true d bd)
      have miss : blocked u (resolvente u.length c d) := by
        intro p hp
        rcases List.mem_append.mp (List.mem_dedup.mp hp) with hp|hp
        · exact stripped u false c bc _ hp
        · exact stripped u true d bd _ hp
      have len := width u _ miss (List.nodup_dedup _)
      have lk : (resolvente u.length c d).length ≤ k := len.trans (by omega)
      exact ⟨resolvente u.length c d,List.mem_append_right _ (List.mem_filter.mpr
        ⟨inG,decide_eq_true lk⟩),miss⟩
    · exact ⟨d,List.mem_append_left _ hd,without_pivot u true d bd pd⟩
  · exact ⟨c,List.mem_append_left _ hc,without_pivot u false c bc pc⟩

/-- Every dead prefix has a clause falsified by that prefix after at most
    one round per omitted variable, even if the input contains duplicates. -/
theorem dead_prefix (f : Formula) (k n : ℕ) (h : below n f) (wk : n ≤ k+1) :
    ∀ (r : ℕ) (u : Bits), u.length + r = n → ¬ tem f r u →
      ∃ c ∈ sucK k n r f, blocked u c := by
  intro r
  induction r with
  | zero =>
    intro u hu no
    rw [tem_zero,ver_sse] at no
    by_contra impossible
    apply no
    intro c hc
    by_contra bad
    apply impossible
    refine ⟨c,hc,?_⟩
    intro p hp
    have a := h c hc p hp
    exact ⟨by omega,fun e => bad (cumpre_de_letra _ _ _ hp e)⟩
  | succ r ih =>
    intro u hu no
    rw [a_morte_da_letra,not_or] at no
    refine merge u (sucK k n r f) k n (by omega) wk ?_ ?_
    · exact ih _ (by rw [List.length_append,List.length_singleton];omega) no.1
    · exact ih _ (by rw [List.length_append,List.length_singleton];omega) no.2

theorem empty_in_depth (f : Formula) (k n : ℕ) (h : below n f) (wk : n ≤ k+1) :
    ([] : Clause) ∈ sucK k n n f ↔ ¬ satisfazivel f := by
  refine ⟨o_fecho_truncado_e_correto _ _ _ _,?_⟩
  intro ns
  have no : ¬ tem f n [] := by
    rintro ⟨v,_,hv⟩
    exact ns ⟨v,hv⟩
  obtain ⟨c,hc,b⟩ := dead_prefix f k n h wk n [] (by simp) no
  cases c with
  | nil => exact hc
  | cons p c => exact False.elim (Nat.not_lt_zero _ (b p List.mem_cons_self).1)

/-- Obtain an actual list from the executable priority-zero sender and parser. -/
def propose (f : Formula) : Bits :=
  match openZero [] (encodePR f) with
  | some (some w) => w
  | _ => []

theorem proposes (f : Formula) (h : satisfazivel f) :
    verificaNaFita f (propose f) = true := by
  obtain ⟨a,b⟩ := (all_pr f).2 h
  unfold propose
  rw [a]
  exact b

def reader (f : Formula) : Saida :=
  le propose (unary f - 1) (unary f) (unary f) f

theorem complete_reader (f : Formula) :
    (reader f = Saida.verdade ↔ satisfazivel f) ∧
    (reader f = Saida.mentira ↔ ¬ satisfazivel f) ∧ reader f ≠ Saida.naoLido := by
  have sat (hs : satisfazivel f) : reader f = Saida.verdade :=
    le_verdade _ _ _ _ _ (proposes f hs)
  have unsat (hs : ¬ satisfazivel f) : reader f = Saida.mentira := by
    apply le_mentira
    · exact fun a => hs ⟨_,a⟩
    · exact (empty_in_depth f _ _ (bound_index f) (by omega)).mpr hs
  refine ⟨⟨nunca_chama_de_verdade_a_mentira _ _ _ _ _,sat⟩,
    ⟨nunca_chama_de_mentira_a_verdade _ _ _ _ _,unsat⟩,?_⟩
  by_cases h : satisfazivel f
  · rw [sat h]; decide
  · rw [unsat h]; decide

theorem width_three_still_silent (σ : Formula → Bits) (t : ℕ) :
    le σ 3 6 t (TGLExt.OTerceiroLadoNaoFecha.tetra true) = Saida.naoLido := by
  have a := TGLExt.OTerceiroLadoNaoFecha.o_terceiro_lado_nao_fecha_na_largura_tres
  exact le_cala _ _ _ _ _ (fun h => a.1 ⟨_,h⟩) (a.2 t)

end Reader418

#print axioms Reader418.width
#print axioms Reader418.split_miss
#print axioms Reader418.without_pivot
#print axioms Reader418.stripped
#print axioms Reader418.merge
#print axioms Reader418.dead_prefix
#print axioms Reader418.empty_in_depth
#print axioms Reader418.proposes
#print axioms Reader418.complete_reader
#print axioms Reader418.width_three_still_silent
