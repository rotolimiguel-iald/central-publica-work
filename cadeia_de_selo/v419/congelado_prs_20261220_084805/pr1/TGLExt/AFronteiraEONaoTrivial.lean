import Mathlib
import TGLExt.OSeletorComoPontoFlutuante

/-!
# A fronteira é o não trivial

Leitura [ONTO] (operador, 17/12/2026): «A fronteira é literalmente o não trivial».

**Derivado.**

1. ★ `o_trivial_e_imediato`: `trivial φ` (a fórmula é vazia, ou tem a cláusula vazia) é lido numa passada,
   e nesse caso o Nome é só «a fórmula é vazia». O trivial não tem fronteira.
2. ★ `em_toda_folha_ha_um_par_nao_trivial`: para toda palavra `w` (com `n ≥ 1`) há duas fórmulas não triviais,
   `palavra w` (nominada) e `fechada w` (a mesma mais a cláusula que só `w` viola), com custos que só
   diferem em `w`: fora de `w` nenhuma das duas tem Nome, em `w` a primeira tem e a segunda não.
   O não trivial está em cada uma das `2ⁿ` folhas.

**Parede.** ★ `o_nao_trivial_na_fita_e_a_fronteira`: decidir o não trivial na fita com relógio polinomial é
`AFronteira`. A fronteira é exatamente o não trivial (o trivial sai numa passada), e o não trivial está em
toda folha. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.AFronteiraEONaoTrivial

open TGLExt TGLExt.TraducaoTuring TGLExt.AContagemEACarga Cube418
open TGLExt.OProjetorNosNomes TGLExt.AMorteNoPocoComoSinal

variable {n : ℕ}

/-- O trivial: a fórmula vazia, ou uma fórmula com a cláusula vazia. -/
def trivial (φ : CNF n) : Bool := φ.isEmpty || φ.any List.isEmpty

/-- ★ **O TRIVIAL É IMEDIATO.** -/
theorem o_trivial_e_imediato (φ : CNF n) (h : trivial φ = true) : SAT φ ↔ φ = [] := by
  unfold trivial at h
  rw [Bool.or_eq_true, List.isEmpty_iff, List.any_eq_true] at h
  rcases h with h | ⟨C, hC, hCe⟩
  · subst h
    exact ⟨fun _ => rfl, fun _ => ⟨fun _ => false, by simp⟩⟩
  · rw [List.isEmpty_iff] at hCe
    subst hCe
    constructor
    · rintro ⟨x, hx⟩
      have := hx [] hC
      simp [satisfeita] at this
    · intro h0
      rw [h0] at hC
      simp at hC

/-- A cláusula que só `w` viola. -/
def fecha (w : Assignment n) : Clausula n := (List.finRange n).map fun i => ⟨i, !w i⟩

/-- A palavra `w` escrita, fechada em `w`. -/
def fechada (w : Assignment n) : CNF n := palavra w ++ [fecha w]

theorem a_fecha_so_cai_em_w (w : Assignment n) : satisfeita (fecha w) w = false := by
  rw [Bool.eq_false_iff]
  intro h
  rw [sat_iff] at h
  obtain ⟨l, hl, hx⟩ := h
  rw [fecha, List.mem_map] at hl
  obtain ⟨i, _, rfl⟩ := hl
  cases hw : w i <;> simp [hw] at hx

theorem o_custo_da_fecha_em_w (w : Assignment n) : custoCNF [fecha w] w = 1 := by
  simp [custoCNF, a_fecha_so_cai_em_w]

theorem em_w_a_nominada_passa (w : Assignment n) : custoCNF (palavra w) w = 0 :=
  (o_custo_da_palavra w w).mpr rfl

theorem em_w_a_fechada_cai (w : Assignment n) : custoCNF (fechada w) w = 1 := by
  unfold fechada
  rw [o_custo_soma, em_w_a_nominada_passa, o_custo_da_fecha_em_w]

theorem fora_de_w_nenhuma_tem_nome (w x : Assignment n) (hx : x ≠ w) :
    custoCNF (palavra w) x ≠ 0 ∧ custoCNF (fechada w) x ≠ 0 := by
  have h1 : custoCNF (palavra w) x ≠ 0 := fun h => hx ((o_custo_da_palavra w x).mp h)
  refine ⟨h1, ?_⟩
  unfold fechada
  rw [o_custo_soma]
  omega

theorem a_palavra_tem_nome (w : Assignment n) : SAT (palavra w) :=
  (sat_e_existir_custo_zero _).mpr ⟨w, em_w_a_nominada_passa w⟩

theorem a_fechada_nao_tem_nome (w : Assignment n) : ¬ SAT (fechada w) := by
  rw [sat_e_existir_custo_zero]
  rintro ⟨x, hx⟩
  by_cases h : x = w
  · subst h
    rw [em_w_a_fechada_cai] at hx
    exact absurd hx one_ne_zero
  · exact (fora_de_w_nenhuma_tem_nome w x h).2 hx

theorem a_palavra_nao_e_trivial (w : Assignment n) (hn : 0 < n) : trivial (palavra w) = false := by
  rw [Bool.eq_false_iff]
  intro h
  have h0 := (o_trivial_e_imediato _ h).mp (a_palavra_tem_nome w)
  have hl := o_tamanho_da_palavra w
  rw [h0] at hl
  simp at hl
  omega

theorem sem_clausula_vazia (w : Assignment n) (hn : 0 < n) : ∀ C ∈ fechada w, C ≠ [] := by
  intro C hC h
  subst h
  unfold fechada at hC
  rw [List.mem_append] at hC
  rcases hC with hC | hC
  · unfold palavra at hC
    rw [List.mem_map] at hC
    obtain ⟨i, _, hi⟩ := hC
    exact List.cons_ne_nil _ _ hi
  · rw [List.mem_singleton] at hC
    have hl : (fecha w).length = n := by simp [fecha]
    rw [← hC] at hl
    simp at hl
    omega

theorem a_fechada_nao_e_trivial (w : Assignment n) (hn : 0 < n) : trivial (fechada w) = false := by
  rw [Bool.eq_false_iff]
  intro h
  unfold trivial at h
  rw [Bool.or_eq_true, List.isEmpty_iff, List.any_eq_true] at h
  rcases h with h | ⟨C, hC, hCe⟩
  · simp [fechada] at h
  · rw [List.isEmpty_iff] at hCe
    exact sem_clausula_vazia w hn C hC hCe

/-- ★ **EM TODA FOLHA HÁ UM PAR NÃO TRIVIAL.** -/
theorem em_toda_folha_ha_um_par_nao_trivial (w : Assignment n) (hn : 0 < n) :
    trivial (palavra w) = false ∧ trivial (fechada w) = false ∧
      SAT (palavra w) ∧ ¬ SAT (fechada w) ∧
      (∀ x, x ≠ w → custoCNF (palavra w) x ≠ 0 ∧ custoCNF (fechada w) x ≠ 0) ∧
      custoCNF (palavra w) w = 0 ∧ custoCNF (fechada w) w = 1 :=
  ⟨a_palavra_nao_e_trivial w hn, a_fechada_nao_e_trivial w hn, a_palavra_tem_nome w,
    a_fechada_nao_tem_nome w, fora_de_w_nenhuma_tem_nome w, em_w_a_nominada_passa w,
    em_w_a_fechada_cai w⟩

section Fita

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OQueSeparaDaFronteira

/-- ★ **PAREDE.** Decidir o não trivial na fita com relógio polinomial é a fronteira. -/
theorem o_nao_trivial_na_fita_e_a_fronteira :
    (∃ σ : List (List (ℕ × Bool)) → Bool, (∀ f, σ f = true ↔ satisfazivel f) ∧
      ∃ h : Turing.TM2ComputableInTime codificaSoFormula codificaSaida σ,
        RelogioPolinomial h.time) ↔ AFronteira :=
  OSeletorComoPontoFlutuante.o_ponto_flutuante_na_fita_e_a_fronteira

end Fita

end TGLExt.AFronteiraEONaoTrivial

#print axioms TGLExt.AFronteiraEONaoTrivial.o_trivial_e_imediato
#print axioms TGLExt.AFronteiraEONaoTrivial.em_toda_folha_ha_um_par_nao_trivial
#print axioms TGLExt.AFronteiraEONaoTrivial.o_nao_trivial_na_fita_e_a_fronteira
