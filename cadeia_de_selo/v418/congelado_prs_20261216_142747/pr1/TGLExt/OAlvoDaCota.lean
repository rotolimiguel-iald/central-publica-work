import TGLExt.Cota418.RelogioPago
import TGLExt.Fatoracao418.Dense
import Mathlib

/-!
# O alvo da cota, com o Nome sendo a fórmula (candidato v418, fora do selo)

[INPUT] «Fórmula = custo da aplicação de um ato conservado»; «A fórmula dá a palavra. NOME = fórmula»;
«Exatamente, isso que eu peço pra vc provar».

O alvo, na forma do sinal transportado: os restos distintos que atravessam cada corte nunca passam de um
polinômio do tamanho da fórmula.

1. `AlvoPelosRestos`: o alvo na ordem da fita. `AlvoEmAlgumaOrdem`: o alvo com a ordem escolhida para cada fórmula.
2. `do_alvo_ao_relogio`: o alvo dá o leitor por camadas correto com trabalho polinomial (em unidades do leitor, não
   em transições da TM2).
3. `a_ordem_da_fita_serve`: o alvo na ordem da fita dá o alvo em alguma ordem.
4. ★ PAREDE `os_restos_do_igual`: a fórmula `igual t` (2t letras, 2t cláusulas de duas letras: as duas metades
   da palavra coincidem) tem pelo menos `2ᵗ` restos distintos no corte `t`, na ordem da fita.
   `o_leitor_paga_no_igual`: o leitor por camadas paga `2·2ᵗ` nela.

O que NÃO está aqui: `AlvoEmAlgumaOrdem` não está provado nem refutado neste kernel. A parede acima é de uma ordem
(a da fita); na ordem que alterna as duas metades o mesmo conteúdo tem poucos restos. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OAlvoDaCota

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto
open PaidCut418 Factored418

/-- O alvo, na ordem da fita: os restos de cada corte cabem em um polinômio do tamanho da fórmula. -/
def AlvoPelosRestos : Prop :=
  ∃ c : ℕ, ∀ f : Fm, ∀ k, k ≤ size f → (camada f k).length ≤ (size f + 1) ^ c

/-- O alvo com a ordem lida de cada fórmula. O polinômio é do tamanho da fórmula original. -/
def AlvoEmAlgumaOrdem : Prop :=
  ∃ c : ℕ, ∀ f : Fm, ∃ e : ℕ ≃ ℕ,
    ∀ k, k ≤ size (renameAll e f) → (camada (renameAll e f) k).length ≤ (size f + 1) ^ c

/-- Do alvo ao relógio do leitor por camadas. -/
theorem do_alvo_ao_relogio (h : AlvoPelosRestos) :
    ∃ c : ℕ, ∀ f : Fm,
      (PaidCut418.solve f).1 = decideSAT f ∧ (PaidCut418.solve f).2 ≤ budget (size f) ((size f + 1) ^ c) := by
  obtain ⟨c, hc⟩ := h
  exact ⟨c, fun f => ⟨correct f, paid f _ (hc f)⟩⟩

theorem renomear_pela_identidade (f : Fm) : renameAll (Equiv.refl ℕ) f = f := by
  unfold renameAll
  have e : (fun c : Cl => c.map fun p => ((Equiv.refl ℕ) p.1, p.2)) = id := by
    funext c
    show c.map (fun p => (p.1, p.2)) = c
    exact List.map_id c
  rw [e, List.map_id]

theorem a_ordem_da_fita_serve (h : AlvoPelosRestos) : AlvoEmAlgumaOrdem := by
  obtain ⟨c, hc⟩ := h
  refine ⟨c, fun f => ⟨Equiv.refl ℕ, ?_⟩⟩
  rw [renomear_pela_identidade]
  exact hc f

/-! ## A parede na ordem da fita -/

/-- As duas metades da palavra coincidem, letra a letra. -/
def igual (t : ℕ) : Fm :=
  (List.range t).flatMap fun i => [[(i, true), (t + i, false)], [(i, false), (t + i, true)]]

theorem le_igual (t : ℕ) (w : List Bool) :
    verificaNaFita (igual t) w = true ↔
      ∀ i, i < t → (w[i]? = some true ∨ w[t + i]? = some false) ∧
        (w[i]? = some false ∨ w[t + i]? = some true) := by
  unfold verificaNaFita igual
  simp only [List.all_eq_true, List.mem_flatMap, List.mem_range]
  constructor
  · intro h i hi
    have a := h [(i, true), (t + i, false)] ⟨i, hi, by simp⟩
    have b := h [(i, false), (t + i, true)] ⟨i, hi, by simp⟩
    constructor
    · simpa using a
    · simpa using b
  · rintro h C ⟨i, hi, hC⟩
    simp at hC
    rcases hC with rfl | rfl
    · simpa using (h i hi).1
    · simpa using (h i hi).2

theorem so_casa_consigo (t : ℕ) (u v : List Bool) (hu : u.length = t) (hv : v.length = t) :
    verificaNaFita (igual t) (u ++ v) = true ↔ u = v := by
  subst hu
  rw [le_igual]
  constructor
  · intro h
    apply List.ext_getElem?
    intro i
    by_cases hi : i < u.length
    · have q := h i hi
      rw [List.getElem?_append_left hi, List.getElem?_append_right (Nat.le_add_right _ _),
        Nat.add_sub_cancel_left] at q
      obtain ⟨a, ha⟩ : ∃ a, u[i]? = some a := ⟨u[i], List.getElem?_eq_getElem hi⟩
      obtain ⟨b, hb⟩ : ∃ b, v[i]? = some b := ⟨v[i]'(by omega), List.getElem?_eq_getElem (by omega)⟩
      rw [ha, hb] at q ⊢
      cases a <;> cases b <;> simp_all
    · rw [List.getElem?_eq_none (by omega), List.getElem?_eq_none (by omega)]
  · rintro rfl i hi
    rw [List.getElem?_append_left hi, List.getElem?_append_right (Nat.le_add_right _ _),
      Nat.add_sub_cancel_left]
    obtain ⟨a, ha⟩ : ∃ a, u[i]? = some a := ⟨u[i], List.getElem?_eq_getElem hi⟩
    rw [ha]
    cases a <;> simp

/-- ★ **PAREDE (ordem da fita).** No corte do meio, o `igual t` tem pelo menos `2ᵗ` restos distintos. -/
theorem os_restos_do_igual (t : ℕ) : 2 ^ t ≤ (camada (igual t) t).length := by
  have h := crossing (α := List.Vector Bool t) (igual t) t (fun u => u.1) (fun u => u.1)
    (fun u => u.2)
    (fun u v => (so_casa_consigo t u.1 v.1 u.2 v.2).trans Subtype.ext_iff.symm)
  rwa [card_vector, Fintype.card_bool] at h

theorem o_igual_e_curto (t : ℕ) : ∀ C ∈ igual t, C.length = 2 ∧ ∀ p ∈ C, p.1 < 2 * t := by
  intro C hC
  simp only [igual, List.mem_flatMap, List.mem_range] at hC
  obtain ⟨i, hi, hC⟩ := hC
  simp at hC
  rcases hC with rfl | rfl
  · refine ⟨rfl, fun p hp => ?_⟩
    simp at hp
    rcases hp with rfl | rfl <;> (dsimp only; omega)
  · refine ⟨rfl, fun p hp => ?_⟩
    simp at hp
    rcases hp with rfl | rfl <;> (dsimp only; omega)

/-- O leitor por camadas paga a parede. -/
theorem o_leitor_paga_no_igual (t : ℕ) (ht : 0 < t) : 2 * 2 ^ t ≤ (PaidCut418.solve (igual t)).2 := by
  have m : [(0, true), (t + 0, false)] ∈ igual t :=
    List.mem_flatMap.mpr ⟨0, List.mem_range.mpr ht, by simp⟩
  have s := enough_bits (igual t) _ m (t + 0, false) (by simp)
  have hk : t < size (igual t) := by
    dsimp only at s
    omega
  have h := pays_crossing (α := List.Vector Bool t) (igual t) t hk (fun u => u.1) (fun u => u.1)
    (fun u => u.2)
    (fun u v => (so_casa_consigo t u.1 v.1 u.2 v.2).trans Subtype.ext_iff.symm)
  rwa [card_vector, Fintype.card_bool] at h

end TGLExt.OAlvoDaCota

#print axioms TGLExt.OAlvoDaCota.do_alvo_ao_relogio
#print axioms TGLExt.OAlvoDaCota.a_ordem_da_fita_serve
#print axioms TGLExt.OAlvoDaCota.so_casa_consigo
#print axioms TGLExt.OAlvoDaCota.os_restos_do_igual
#print axioms TGLExt.OAlvoDaCota.o_igual_e_curto
#print axioms TGLExt.OAlvoDaCota.o_leitor_paga_no_igual
