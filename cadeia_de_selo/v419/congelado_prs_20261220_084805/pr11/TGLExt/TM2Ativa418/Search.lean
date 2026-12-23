import TGLExt.TM2Ativa418.Machine
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open Slot

theorem carry (d : List Slot) :
    ∀ (l : List Slot) (bi : Option Slot) (sg c o : Bool) (e r : List Simbolo),
    (∃ a rest v : List Slot, a.length+rest.length = l.length+d.length ∧
      Runs (d.length+1) (cf .inc none bi sg c o e r l d)
        (cf .vol2 none (some lo) sg c o e r a rest) ∧
      a.reverse ++ rest = l.reverse ++ v ∧ v.map reset = d.map reset ∧ rank v = rank d + 1) ∨
    (∃ a : List Slot, a.length = l.length+d.length ∧
      Runs (d.length+1) (cf .inc none bi sg c o e r l d)
        (cf .lim1 none none sg c o e r a []) ∧ rank d + 1 = 2 ^ count d) := by
  induction d with
  | nil =>
    intro l bi sg c o e r
    exact Or.inr ⟨l,rfl,um rfl rfl (fun q => by cases q <;> rfl),rfl⟩
  | cons b d ih =>
    intro l bi sg c o e r
    by_cases h : b = lo
    · subst b
      have st : Runs 1 (cf .inc none bi sg c o e r l (lo::d))
          (cf .vol2 none (some lo) sg c o e r l (hi::d)) :=
        um rfl rfl (fun q => by cases q <;> rfl)
      exact Or.inl ⟨l,hi::d,hi::d,rfl,st.mono (by omega),rfl,rfl,by simp [rank,Nat.add_comm]⟩
    have st : Runs 1 (cf .inc none bi sg c o e r l (b::d))
        (cf .inc none (some b) sg c o e r (reset b::l) d) := by
      cases b <;> first | exact absurd rfl h | exact um rfl rfl (fun q => by cases q <;> rfl)
    rcases ih (reset b::l) (some b) sg c o e r with
      ⟨a,rest,v,hl,h1,he,hm,hv⟩ | ⟨a,hl,h1,hv⟩
    · left
      refine ⟨a,rest,reset b::v,?_,(st.trans h1).mono (by rw [List.length_cons];omega),?_,?_,?_⟩
      · simp only [List.length_cons] at *; omega
      · simpa [List.reverse_cons] using he
      · cases b <;> simp [reset,hm]
      · cases b <;> first | exact absurd rfl h | simp only [reset,rank] <;> omega
    · right
      refine ⟨a,?_,(st.trans h1).mono (by rw [List.length_cons];omega),?_⟩
      · simp only [List.length_cons] at *; omega
      · cases b <;> first | exact absurd rfl h | simp only [rank,count,pow_add,pow_one] <;> omega

theorem search (F : Raw) (L R : ℕ)
    (hR : 4 * (codificaFormula F).length + 2 * L + 4 ≤ R) :
    ∀ (n : ℕ) (d : List Slot) (sg : Bool), d.length = L → rank d + n = 2 ^ count d →
      ∃ (b sg' : Bool) (l' d' : List Slot), l'.length + d'.length = L ∧
        Runs (n * R)
          (cf .dec none none sg false (verificaNaFita F (d.map value)) [Simbolo.sep]
            (codificaFormula F).reverse [] d)
          (cf .lim1 none none sg' false b [Simbolo.sep] (codificaFormula F).reverse l' d') ∧
        (b = true → satisfazivel F) ∧
        (b = false → ∀ x : List Slot, x.map reset = d.map reset → rank d ≤ rank x →
          verificaNaFita F (x.map value) = false) := by
  intro n
  induction n with
  | zero =>
    intro d sg hL hv
    have h := rank_lt d
    omega
  | succ n ih =>
    intro d sg hL hv
    have hmul := Nat.add_one_mul n R
    cases hver : verificaNaFita F (d.map value) with
    | true =>
      refine ⟨true,sg,[],d,by simpa using hL,?_,fun _ => ⟨d.map value,hver⟩,fun h => by cases h⟩
      exact (dec_sim sg false [Simbolo.sep] (codificaFormula F).reverse [] d).mono (by omega)
    | false =>
      have h0 := dec_nao sg false [Simbolo.sep] (codificaFormula F).reverse [] d
      rcases carry d [] none sg false false [Simbolo.sep] (codificaFormula F).reverse with
        ⟨a,t,v,hl,h1,he,hm,hr⟩ | ⟨a,hl,h1,hr⟩
      · have h2 := vol2_laco a (some lo) t sg false false [Simbolo.sep] (codificaFormula F).reverse
        simp only [List.reverse_nil,List.nil_append] at he
        rw [he] at h2
        have hd := congrArg List.length hm
        simp only [List.length_map] at hd
        have hc := congrArg count hm
        rw [count_reset,count_reset] at hc
        obtain ⟨sg1,h3⟩ := rodada F v sg false false [Simbolo.sep] (codificaFormula F).reverse (by simp)
        obtain ⟨b,sg',l',d',hlen,hrun,ht,hf⟩ := ih v sg1 (hd.trans hL) (by rw [hc]; omega)
        refine ⟨b,sg',l',d',hlen,?_,ht,?_⟩
        · refine (h0.trans (h1.trans (h2.trans (h3.trans hrun)))).mono ?_
          rw [List.length_reverse]
          simp only [List.length_nil] at hl
          omega
        · intro hb x hx hle
          by_cases hxe : rank x = rank d
          · rw [rank_id x d hx hxe]
            exact hver
          · exact hf hb x (hx.trans hm.symm) (by omega)
      · refine ⟨false,sg,a,[],by simpa [hL] using hl,
          (h0.trans h1).mono (by omega),(fun h => by cases h),?_⟩
        intro _ x hx hle
        have hxlt := rank_lt x
        have hc := congrArg count hx
        rw [count_reset,count_reset] at hc
        rw [hc] at hxlt
        rw [rank_id x d hx (by omega)]
        exact hver

end Active418
#print axioms Active418.carry
#print axioms Active418.search
