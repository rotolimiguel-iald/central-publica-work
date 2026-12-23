import TGLExt.Fatoracao418.Dense
import TGLExt.Cota418.RelogioPago
import Mathlib
set_option maxHeartbeats 4500000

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


/-!
# O ponto de contradição (candidato v418, fora do selo)

[INPUT] «a projeção da cauda dentro da bacia tem tempo limitado pela contradição (pelo ponto de contradição)».

`morta f u`: lida a palavra `u`, o resto traz a cláusula vazia. `PontoDeContradicao f d`: toda palavra de `d`
letras está morta.

1. `a_contradicao_e_definitiva`: palavra morta continua morta em todo prolongamento.
2. `depois_do_ponto_resta_um`: depois do ponto de contradição, cada corte tem um único resto (o morto).
3. `a_camada_cabe_na_dobra`: em geral, o corte `k` tem no máximo `2ᵏ` restos.
4. ★ `o_tempo_limitado_pela_contradicao`: com ponto de contradição `d`, o leitor por camadas trabalha no máximo
   `budget (size f) (2ᵈ)`: o prazo depende do ponto de contradição e não do número de letras.
5. `com_ponto_nao_ha_nome`: havendo ponto de contradição, não há Nome.
6. ★ PAREDE `a_contradicao_nao_limita_onde_ha_nome`: fórmula com Nome não tem ponto de contradição, para
   nenhum `d`; e no `igual t` há `2ᵗ` restos vivos no corte `t`.

O que NÃO está aqui: a cota em `2ᵈ` é exponencial no ponto de contradição; não está provado que ela não possa
ser trocada por um polinômio em `d` para as fórmulas sem Nome. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.OPontoDeContradicao

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto TGLExt.OResiduoEORelogio
open PaidCut418 Factored418 TGLExt.OAlvoDaCota TGLExt.OTracoDaAOrdem

/-- Lida a palavra, o resto já traz a cláusula vazia. -/
def morta (f : Fm) (u : List Bool) : Prop := norm (res f u) = [[]]

/-- A contradição é definitiva. -/
theorem a_contradicao_e_definitiva (f : Fm) (u v : List Bool) (h : morta f u) :
    morta f (u ++ v) := by
  unfold morta at h ⊢
  rw [res_append, ← PaidCut418.stable, h, res_do_morto, norm_do_morto]

/-- O ponto de contradição: toda palavra de `d` letras está morta. -/
def PontoDeContradicao (f : Fm) (d : ℕ) : Prop := ∀ u : List Bool, u.length = d → morta f u

theorem depois_do_ponto (f : Fm) (d k : ℕ) (h : PontoDeContradicao f d) (hk : d ≤ k) :
    ∀ g ∈ camada f k, g = [[]] := by
  intro g hg
  obtain ⟨u, hu, rfl⟩ := mem_camada f k g hg
  have t := a_contradicao_e_definitiva f (u.take d) (u.drop d)
    (h _ (by rw [List.length_take]; omega))
  rw [List.take_append_drop] at t
  exact t

/-- Depois do ponto de contradição, cada corte tem um único resto. -/
theorem depois_do_ponto_resta_um (f : Fm) (d k : ℕ) (h : PontoDeContradicao f d) (hk : d ≤ k) :
    (camada f k).length ≤ 1 := by
  have sub : ∀ g ∈ camada f k, g ∈ ([[[]]] : List Fm) := by
    intro g hg
    rw [depois_do_ponto f d k h hk g hg]
    exact List.mem_cons_self
  exact ((camada_nodup f k).subperm sub).length_le

theorem dobra (L : List Fm) :
    (L.flatMap fun g => [norm (fixa true g), norm (fixa false g)]).length = 2 * L.length := by
  induction L with
  | nil => rfl
  | cons g L ih =>
    rw [List.flatMap_cons, List.length_append, ih, List.length_cons]
    show 2 + 2 * L.length = 2 * (L.length + 1)
    omega

/-- Em geral, o corte `k` tem no máximo `2ᵏ` restos. -/
theorem a_camada_cabe_na_dobra (f : Fm) : ∀ k : ℕ, (camada f k).length ≤ 2 ^ k
  | 0 => Nat.le_refl 1
  | k + 1 => by
      show (passo (camada f k)).length ≤ 2 ^ (k + 1)
      unfold TGLExt.OTetoDoCorte.passo
      have a := (List.dedup_sublist
        ((camada f k).flatMap fun g => [norm (fixa true g), norm (fixa false g)])).length_le
      rw [dobra] at a
      have b := a_camada_cabe_na_dobra f k
      rw [pow_succ]
      omega

/-- ★ **O TEMPO LIMITADO PELA CONTRADIÇÃO.** -/
theorem o_tempo_limitado_pela_contradicao (f : Fm) (d : ℕ) (h : PontoDeContradicao f d) :
    (PaidCut418.solve f).2 ≤ budget (size f) (2 ^ d) := by
  refine paid f (2 ^ d) (fun k _ => ?_)
  by_cases hk : d ≤ k
  · exact (depois_do_ponto_resta_um f d k h hk).trans Nat.one_le_two_pow
  · exact (a_camada_cabe_na_dobra f k).trans (Nat.pow_le_pow_right (by decide) (by omega))

/-- Havendo ponto de contradição, não há Nome. -/
theorem com_ponto_nao_ha_nome (f : Fm) (d : ℕ) (h : PontoDeContradicao f d) : ¬ satisfazivel f := by
  rintro ⟨w, hw⟩
  have a : res f w = [] := norm_eq_nil _ ((PaidCut418.accepts_iff f w).mp hw)
  have b : res f (w ++ List.replicate d false) = [] := by rw [res_append, a, res_do_vazio]
  have c := a_contradicao_e_definitiva f ((w ++ List.replicate d false).take d)
    ((w ++ List.replicate d false).drop d)
    (h _ (by rw [List.length_take, List.length_append, List.length_replicate]; omega))
  rw [List.take_append_drop] at c
  unfold morta at c
  rw [b, norm_vazio] at c
  exact List.cons_ne_nil _ _ c.symm

theorem o_igual_tem_nome (t : ℕ) : satisfazivel (igual t) :=
  ⟨List.replicate t false ++ List.replicate t false,
    (so_casa_consigo t _ _ (by simp) (by simp)).mpr rfl⟩

/-- ★ **PAREDE.** Onde há Nome não há ponto de contradição; e no `igual t` os restos vivos são `2ᵗ`. -/
theorem a_contradicao_nao_limita_onde_ha_nome (t d : ℕ) :
    ¬ PontoDeContradicao (igual t) d ∧ 2 ^ t ≤ (camada (igual t) t).length :=
  ⟨fun h => com_ponto_nao_ha_nome _ d h (o_igual_tem_nome t), os_restos_do_igual t⟩

end TGLExt.OPontoDeContradicao

#print axioms TGLExt.OPontoDeContradicao.a_contradicao_e_definitiva
#print axioms TGLExt.OPontoDeContradicao.depois_do_ponto_resta_um
#print axioms TGLExt.OPontoDeContradicao.a_camada_cabe_na_dobra
#print axioms TGLExt.OPontoDeContradicao.o_tempo_limitado_pela_contradicao
#print axioms TGLExt.OPontoDeContradicao.com_ponto_nao_ha_nome
#print axioms TGLExt.OPontoDeContradicao.a_contradicao_nao_limita_onde_ha_nome


/-!
# O Nome é a borda das mortas (candidato v418, fora do selo)

[INPUT] «havendo ponto de contradição o nome = eu sou nada; e fórmula com nome sem ponto de contradição, porque o
nome na fórmula é o próprio ponto de contradição, porque essa abstração é não autorreferente por natureza».

`hlim` diz que a palavra `u` cobre todas as letras da fórmula.

1. `inteira_viva_ou_morta`: a palavra inteira ou deixa a fórmula vazia ou está morta. Não há terceiro estado.
2. ★ `o_nome_e_a_palavra_que_nao_morre`: a palavra inteira é Nome se e somente se não está morta.
3. ★ `o_nome_e_a_borda_das_mortas`: a palavra inteira é Nome se e somente se nenhum prefixo dela está morto.
   O Nome é dito só pelas mortas.
4. ★ `todo_traco_tem_borda`: para toda fórmula de `n` letras, ou há ponto de contradição em `n` (e nenhum
   Nome), ou há uma palavra de `n` letras sem prefixo morto (o Nome). `sem_nome_o_ponto_chega_em_n`,
   `as_duas_bordas_se_excluem`.

Isto é caracterização. O prazo que ela dá é o de `OPontoDeContradicao` com `d ≤ n`, isto é, `2ⁿ`: nenhum prazo
novo. `AFronteira` segue [OPEN].
-/

set_option autoImplicit false

namespace TGLExt.ONomeEABordaDasMortas

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica
open TGLExt.OTetoDoCorte TGLExt.OSentidoConstroiONome TGLExt.OTrianguloAberto TGLExt.OResiduoEORelogio
open PaidCut418 Factored418 TGLExt.OAlvoDaCota TGLExt.OTracoDaAOrdem TGLExt.OPontoDeContradicao

/-- Lidas todas as letras, toda cláusula que resta é a vazia. -/
theorem vazias : ∀ (u : List Bool) (f : Fm), (∀ C ∈ f, ∀ p ∈ C, p.1 < u.length) →
    ∀ D ∈ res f u, D = []
  | [], _, h, D, hD =>
      List.eq_nil_iff_forall_not_mem.mpr fun p hp => Nat.not_lt_zero _ (h D hD p hp)
  | b :: u, f, h, D, hD => vazias u (fixa b f) (lim_fixa u.length b f h) D hD

/-- A palavra inteira ou esvazia a fórmula ou está morta. -/
theorem inteira_viva_ou_morta (f : Fm) (u : List Bool)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < u.length) : norm (res f u) = [] ∨ morta f u := by
  have hv := vazias u f hlim
  unfold morta
  generalize res f u = r at hv
  cases r with
  | nil => exact Or.inl norm_vazio
  | cons D g =>
    have hD : D = [] := hv D List.mem_cons_self
    rw [hD]
    exact Or.inr (norm_com_vazia g)

/-- ★ A palavra inteira é Nome se e somente se não está morta. -/
theorem o_nome_e_a_palavra_que_nao_morre (f : Fm) (u : List Bool)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < u.length) :
    verificaNaFita f u = true ↔ ¬ morta f u := by
  constructor
  · intro h hm
    have a := (PaidCut418.accepts_iff f u).mp h
    unfold morta at hm
    rw [a] at hm
    exact List.cons_ne_nil _ _ hm.symm
  · intro h
    rcases inteira_viva_ou_morta f u hlim with a | a
    · exact (PaidCut418.accepts_iff f u).mpr a
    · exact absurd a h

/-- ★ **O NOME É A BORDA DAS MORTAS.** A palavra inteira é Nome se e somente se nenhum prefixo dela está
morto. -/
theorem o_nome_e_a_borda_das_mortas (f : Fm) (u : List Bool)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < u.length) :
    verificaNaFita f u = true ↔ ∀ k, k ≤ u.length → ¬ morta f (u.take k) := by
  rw [o_nome_e_a_palavra_que_nao_morre f u hlim]
  constructor
  · intro h k _ hm
    have t := a_contradicao_e_definitiva f (u.take k) (u.drop k) hm
    rw [List.take_append_drop] at t
    exact h t
  · intro h hm
    have t := h u.length (Nat.le_refl _)
    rw [List.take_length] at t
    exact t hm

/-- ★ **TODO TRAÇO TEM BORDA.** Ou tudo morre em `n` letras, ou há a palavra que nenhuma morte alcança. -/
theorem todo_traco_tem_borda (f : Fm) (n : ℕ) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    PontoDeContradicao f n ∨
      ∃ w : List Bool, w.length = n ∧ verificaNaFita f w = true ∧
        ∀ k, k ≤ n → ¬ morta f (w.take k) := by
  by_cases h : PontoDeContradicao f n
  · exact Or.inl h
  · right
    unfold PontoDeContradicao at h
    obtain ⟨u, hu⟩ := Classical.not_forall.mp h
    obtain ⟨hl, hm⟩ := _root_.not_imp.mp hu
    subst hl
    have acc := (o_nome_e_a_palavra_que_nao_morre f u hlim).mpr hm
    exact ⟨u, rfl, acc, (o_nome_e_a_borda_das_mortas f u hlim).mp acc⟩

/-- Sem Nome, o ponto de contradição chega no máximo em `n`. -/
theorem sem_nome_o_ponto_chega_em_n (f : Fm) (n : ℕ) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n)
    (h : ¬ satisfazivel f) : PontoDeContradicao f n := by
  rcases todo_traco_tem_borda f n hlim with a | ⟨w, _, hw, _⟩
  · exact a
  · exact absurd ⟨w, hw⟩ h

/-- As duas bordas se excluem. -/
theorem as_duas_bordas_se_excluem (f : Fm) (d : ℕ) (h : PontoDeContradicao f d) (w : List Bool) :
    verificaNaFita f w = false := by
  cases hw : verificaNaFita f w with
  | false => rfl
  | true => exact absurd ⟨w, hw⟩ (com_ponto_nao_ha_nome f d h)

end TGLExt.ONomeEABordaDasMortas

#print axioms TGLExt.ONomeEABordaDasMortas.o_nome_e_a_palavra_que_nao_morre
#print axioms TGLExt.ONomeEABordaDasMortas.o_nome_e_a_borda_das_mortas
#print axioms TGLExt.ONomeEABordaDasMortas.todo_traco_tem_borda
#print axioms TGLExt.ONomeEABordaDasMortas.sem_nome_o_ponto_chega_em_n
#print axioms TGLExt.ONomeEABordaDasMortas.as_duas_bordas_se_excluem

