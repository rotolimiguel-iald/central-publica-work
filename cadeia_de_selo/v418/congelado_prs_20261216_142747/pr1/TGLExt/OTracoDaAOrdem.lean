import TGLExt.OAlvoDaCota

/-!
# O traço dá a ordem (candidato v418, fora do selo)

A mesma fórmula em duas ordens: `igual t` na ordem da fita tem pelo menos `2ᵗ` restos no corte do meio
(`OAlvoDaCota.os_restos_do_igual`); renomeada pela permutação `alterna t`, que põe cada letra ao lado da sua
parceira, tem no máximo `3` restos em todo corte.

1. `alterna t : ℕ ≃ ℕ` e `o_par_e_o_igual_em_outra_ordem`: `renameAll (alterna t) (igual t) = par t`.
2. ★ `os_restos_do_par`: `(camada (par t) k).length ≤ 3` para todo `k`.
3. ★ `a_ordem_vem_do_traco`: as duas cotas lado a lado, para a mesma fórmula.
4. `a_parede_do_conjunto_enganador`: forma geral da parede dos restos, para qualquer fórmula em qualquer ordem:
   uma família de pares (prefixo, complemento) aceitos na diagonal e nunca aceitos nos dois cruzamentos dá
   um resto distinto por membro.
5. `ParedeEmTodaOrdem`: o enunciado da parede em toda ordem. NÃO está provado aqui para nenhuma família.

`AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OTracoDaAOrdem

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto TGLExt.OResiduoEORelogio
open PaidCut418 Factored418 TGLExt.OAlvoDaCota

/-! ## 1. A forma geral da parede dos restos -/

/-- ★ A parede pelo conjunto enganador, para qualquer fórmula e qualquer corte. -/
theorem a_parede_do_conjunto_enganador {α : Type} [Fintype α] (f : Fm) (k : ℕ)
    (left right : α → List Bool) (len : ∀ i, (left i).length = k)
    (diag : ∀ i, verificaNaFita f (left i ++ right i) = true)
    (engana : ∀ i j, verificaNaFita f (left i ++ right j) = true →
      verificaNaFita f (left j ++ right i) = true → i = j) :
    Fintype.card α ≤ (camada f k).length := by
  classical
  let states := (camada f k).toFinset
  let code : α → ↥states := fun i => ⟨norm (res f (left i)), by
    have mem := camada_mem f (left i)
    rw [len i] at mem
    exact List.mem_toFinset.mpr mem⟩
  have key : ∀ a b : α, norm (res f (left a)) = norm (res f (left b)) →
      verificaNaFita f (left a ++ right b) = true := by
    intro a b e
    have t := diag b
    rw [accepts_iff, res_append] at t ⊢
    rw [← PaidCut418.stable (res f (left a)), e, PaidCut418.stable]
    exact t
  have inj : Function.Injective code := by
    intro i j h
    have e : norm (res f (left i)) = norm (res f (left j)) := congrArg Subtype.val h
    exact engana i j (key i j e) (key j i e.symm)
  have h := Fintype.card_le_of_injective code inj
  rw [Fintype.card_coe] at h
  exact h.trans (List.toFinset_card_le _)

/-- O enunciado da parede em toda ordem das `n` primeiras letras. Não provado aqui. -/
def ParedeEmTodaOrdem (n : ℕ) (f : Fm) (N : ℕ) : Prop :=
  ∀ e : ℕ ≃ ℕ, (∀ i, i < n → e i < n) → ∃ k, N ≤ (camada (renameAll e f) k).length

/-! ## 2. A ordem que alterna -/

/-- Põe a letra `i` em `2i` e a sua parceira `t + i` em `2i + 1`. -/
def alterna (t : ℕ) : ℕ ≃ ℕ where
  toFun n := if n < t then 2 * n else if n < 2 * t then 2 * (n - t) + 1 else n
  invFun m := if m < 2 * t then (if m % 2 = 0 then m / 2 else t + m / 2) else m
  left_inv n := by
    dsimp only
    split_ifs <;> omega
  right_inv m := by
    dsimp only
    split_ifs <;> omega

theorem alterna_apply (t n : ℕ) :
    alterna t n = if n < t then 2 * n else if n < 2 * t then 2 * (n - t) + 1 else n := rfl

def sobe (d : ℕ) (g : Fm) : Fm := g.map fun C => C.map fun p => (p.1 + d, p.2)

/-- As parceiras lado a lado. -/
def par : ℕ → Fm
  | 0 => []
  | t + 1 => [(0, true), (1, false)] :: [(0, false), (1, true)] :: sobe 2 (par t)

def parL (t : ℕ) : Fm :=
  (List.range t).flatMap fun i =>
    [[(2 * i, true), (2 * i + 1, false)], [(2 * i, false), (2 * i + 1, true)]]

theorem parL_succ (t : ℕ) :
    parL (t + 1) = [(0, true), (1, false)] :: [(0, false), (1, true)] :: sobe 2 (parL t) := by
  unfold parL sobe
  rw [List.range_succ_eq_map, List.flatMap_cons, List.flatMap_map, List.map_flatMap]
  rfl

theorem parL_eq : ∀ t : ℕ, parL t = par t
  | 0 => rfl
  | t + 1 => by rw [parL_succ, parL_eq t]; rfl

theorem o_par_e_o_igual_em_outra_ordem (t : ℕ) : renameAll (alterna t) (igual t) = par t := by
  rw [← parL_eq]
  unfold renameAll igual parL
  rw [List.map_flatMap]
  apply List.flatMap_congr
  intro i hi
  have hi' : i < t := List.mem_range.mp hi
  have a : alterna t i = 2 * i := by rw [alterna_apply, if_pos hi']
  have b : alterna t (t + i) = 2 * i + 1 := by
    rw [alterna_apply, if_neg (show ¬ t + i < t by omega), if_pos (show t + i < 2 * t by omega)]
    omega
  simp [a, b]

/-! ## 3. Os restos do par -/

theorem sem_zero (b : Bool) (d : ℕ) (C : Cl) :
    ((C.map fun p => (p.1 + (d + 1), p.2)).any fun p => p.1 == 0 && p.2 == b) = false := by
  rw [List.any_eq_false]
  intro p hp
  obtain ⟨q, _, rfl⟩ := List.mem_map.mp hp
  simp

theorem fixaC_sobe (d : ℕ) : ∀ C : Cl,
    fixaC (C.map fun p => (p.1 + (d + 1), p.2)) = C.map fun p => (p.1 + d, p.2)
  | [] => rfl
  | (k, s) :: C => by
      show fixaC ((k + d + 1, s) :: C.map fun p => (p.1 + (d + 1), p.2)) =
        (k + d, s) :: C.map fun p => (p.1 + d, p.2)
      rw [fixaC, fixaC_sobe d C]

theorem fixa_sobe (b : Bool) (d : ℕ) : ∀ g : Fm, fixa b (sobe (d + 1) g) = sobe d g
  | [] => rfl
  | C :: g => by
      show fixa b ((C.map fun p => (p.1 + (d + 1), p.2)) :: sobe (d + 1) g) =
        (C.map fun p => (p.1 + d, p.2)) :: sobe d g
      rw [fixa, sem_zero b d C, if_neg Bool.false_ne_true, fixaC_sobe, fixa_sobe b d g]

theorem sobe_zero (g : Fm) : sobe 0 g = g := by
  unfold sobe
  have e : (fun C : Cl => C.map fun p => (p.1 + 0, p.2)) = id := by
    funext C
    exact List.map_id C
  rw [e, List.map_id]

theorem fixa_sobe_dois (b : Bool) (g : Fm) : fixa b (sobe 2 g) = sobe 1 g := fixa_sobe b 1 g

theorem fixa_sobe_um (b : Bool) (g : Fm) : fixa b (sobe 1 g) = g :=
  (fixa_sobe b 0 g).trans (sobe_zero g)

theorem fixa_par_t (t : ℕ) : fixa true (par (t + 1)) = [(0, true)] :: sobe 1 (par t) := by
  show fixa true ([(0, true), (1, false)] :: [(0, false), (1, true)] :: sobe 2 (par t)) = _
  simp [fixa, fixaC, fixa_sobe_dois]

theorem fixa_par_f (t : ℕ) : fixa false (par (t + 1)) = [(0, false)] :: sobe 1 (par t) := by
  show fixa false ([(0, true), (1, false)] :: [(0, false), (1, true)] :: sobe 2 (par t)) = _
  simp [fixa, fixaC, fixa_sobe_dois]

theorem meio_tt (g : Fm) : fixa true ([(0, true)] :: sobe 1 g) = g := by
  simp [fixa, fixa_sobe_um]

theorem meio_ff (g : Fm) : fixa false ([(0, false)] :: sobe 1 g) = g := by
  simp [fixa, fixa_sobe_um]

theorem meio_tf (g : Fm) : fixa false ([(0, true)] :: sobe 1 g) = [] :: g := by
  simp [fixa, fixaC, fixa_sobe_um]

theorem meio_ft (g : Fm) : fixa true ([(0, false)] :: sobe 1 g) = [] :: g := by
  simp [fixa, fixaC, fixa_sobe_um]

theorem res_do_vazio : ∀ u : List Bool, res ([] : Fm) u = []
  | [] => rfl
  | _ :: u => res_do_vazio u

theorem res_do_morto : ∀ u : List Bool, res ([[]] : Fm) u = [[]]
  | [] => rfl
  | _ :: u => res_do_morto u

theorem norm_do_morto : norm ([[]] : Fm) = [[]] := by
  unfold TGLExt.OTetoDoCorte.norm
  split <;> rfl

theorem norm_com_vazia (g : Fm) : norm ([] :: g) = [[]] := by
  have h : temVazia ([] :: g) = true := decide_eq_true List.mem_cons_self
  unfold TGLExt.OTetoDoCorte.norm
  rw [if_pos h]

theorem morre (g : Fm) (u : List Bool) : norm (res ([] :: g) u) = [[]] := by
  rw [← PaidCut418.stable, norm_com_vazia, res_do_morto, norm_do_morto]

theorem norm_ou (g : Fm) : norm g = g ∨ norm g = [[]] := by
  unfold TGLExt.OTetoDoCorte.norm
  split
  · exact Or.inr rfl
  · exact Or.inl rfl

/-- Os estados possíveis depois de `k` letras lidas do `par t`. -/
def est : ℕ → ℕ → List Fm
  | 0, _ => [[], [[]]]
  | t + 1, 0 => [par (t + 1), [[]]]
  | t + 1, 1 => [[(0, true)] :: sobe 1 (par t), [(0, false)] :: sobe 1 (par t), [[]]]
  | t + 1, k + 2 => est t k

theorem est_curto : ∀ t k : ℕ, (est t k).length ≤ 3
  | 0, _ => by simp [est]
  | _ + 1, 0 => by simp [est]
  | _ + 1, 1 => by simp [est]
  | t + 1, k + 2 => by
      rw [est]
      exact est_curto t k

theorem morto_em_est : ∀ t k : ℕ, ([[]] : Fm) ∈ est t k
  | 0, _ => by simp [est]
  | _ + 1, 0 => by simp [est]
  | _ + 1, 1 => by simp [est]
  | t + 1, k + 2 => by
      rw [est]
      exact morto_em_est t k

theorem resto_em_est : ∀ (t : ℕ) (u : List Bool), norm (res (par t) u) ∈ est t u.length
  | 0, u => by
      show norm (res ([] : Fm) u) ∈ est 0 u.length
      rw [res_do_vazio, norm_vazio]
      simp [est]
  | t + 1, [] => by
      show norm (par (t + 1)) ∈ est (t + 1) 0
      rcases norm_ou (par (t + 1)) with h | h <;> rw [h] <;> simp [est]
  | t + 1, [b] => by
      show norm (fixa b (par (t + 1))) ∈ est (t + 1) 1
      cases b
      · rw [fixa_par_f]
        rcases norm_ou ([(0, false)] :: sobe 1 (par t)) with h | h <;> rw [h] <;> simp [est]
      · rw [fixa_par_t]
        rcases norm_ou ([(0, true)] :: sobe 1 (par t)) with h | h <;> rw [h] <;> simp [est]
  | t + 1, b :: c :: u => by
      show norm (res (fixa c (fixa b (par (t + 1)))) u) ∈ est (t + 1) (u.length + 2)
      rw [est]
      cases b <;> cases c
      · rw [fixa_par_f, meio_ff]
        exact resto_em_est t u
      · rw [fixa_par_f, meio_ft, morre]
        exact morto_em_est t _
      · rw [fixa_par_t, meio_tf, morre]
        exact morto_em_est t _
      · rw [fixa_par_t, meio_tt]
        exact resto_em_est t u

/-- ★ **O LADO BOM.** Com as parceiras lado a lado, todo corte tem no máximo três restos. -/
theorem os_restos_do_par (t k : ℕ) : (camada (par t) k).length ≤ 3 := by
  have sub : ∀ g ∈ camada (par t) k, g ∈ est t k := by
    intro g hg
    obtain ⟨u, hu, rfl⟩ := mem_camada (par t) k g hg
    rw [← hu]
    exact resto_em_est t u
  exact ((camada_nodup (par t) k).subperm sub).length_le.trans (est_curto t k)

/-- ★ **A ORDEM VEM DO TRAÇO.** A mesma fórmula: `2ᵗ` restos na ordem da fita, no máximo `3` na ordem que
alterna as parceiras. -/
theorem a_ordem_vem_do_traco (t : ℕ) :
    2 ^ t ≤ (camada (igual t) t).length ∧
    ∀ k, (camada (renameAll (alterna t) (igual t)) k).length ≤ 3 := by
  refine ⟨os_restos_do_igual t, fun k => ?_⟩
  rw [o_par_e_o_igual_em_outra_ordem]
  exact os_restos_do_par t k

end TGLExt.OTracoDaAOrdem

#print axioms TGLExt.OTracoDaAOrdem.a_parede_do_conjunto_enganador
#print axioms TGLExt.OTracoDaAOrdem.o_par_e_o_igual_em_outra_ordem
#print axioms TGLExt.OTracoDaAOrdem.os_restos_do_par
#print axioms TGLExt.OTracoDaAOrdem.a_ordem_vem_do_traco
