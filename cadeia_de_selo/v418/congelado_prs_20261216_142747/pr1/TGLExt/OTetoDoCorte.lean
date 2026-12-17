import TGLExt.OTrianguloAberto

/-!
# O teto do corte: o relógio limitado pela largura (candidato, 14/12/2026)

Palavras do operador (14/12/2026): «O prazo é o entrelaçamento (nós)».

O kernel selado tem o piso (`IALD.CorrelacoesDistintas.fixed_order_width`: quem lê uma
metade e depois a outra carrega ao menos `2^n` estados quando `n` pares atravessam o corte).
Este módulo tipa o teto, para toda fórmula, com as letras lidas na ordem em que estão.

* `res f u`: a fórmula que resta depois de lida a palavra `u`.
* `camada f k`: os restos distintos depois de `k` letras, com todos os restos que já trazem
  a cláusula vazia reunidos num só. Cada camada sai da anterior (`passo`), sem enumerar
  palavras.
* `★ o_leitor_por_camadas_le_o_sentido`: numa fórmula sobre as `n` primeiras variáveis, o
  bit «a fórmula vazia está na camada `n`» é `decideSAT f`.
* `largura f k`: quantas das `k` letras já lidas ainda aparecem em alguma cláusula que traz
  letra por ler. É o que atravessa o corte `k`.
* `★ a_camada_cabe_no_corte`: a camada `k` tem no máximo `1 + 2^(largura f k)` restos.
* `relogio f n`: a soma dos tamanhos das camadas de `0` a `n`.
* `★ o_relogio_cabe_na_largura`: se a largura de todo corte é no máximo `w`, o relógio é no
  máximo `(n + 1) · (1 + 2^w)`.
* `a_largura_nao_passa_do_corte`: `largura f k ≤ k`.

O que NÃO está aqui: cota para a largura. O teorema dá prazo polinomial quando a largura de
todo corte é logarítmica em `n`; nada aqui prova que toda fórmula tenha uma ordem de leitura
assim. O relógio conta restos, não passos de fita; `camada` não é uma `Turing.FinTM2`.
`AFronteira` segue `[OPEN]`; sem sorry, sem axiom.
-/

set_option autoImplicit false

namespace TGLExt.OTetoDoCorte

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OSentidoConstroiONome
open TGLExt.OSeparadorDoGrafo TGLExt.OJNoZeroEOZeroDeZ TGLExt.OResiduoEORelogio
open TGLExt.OTrianguloAberto

local notation "Fm" => List (List (ℕ × Bool))

/-! ## O resto depois de uma palavra -/

/-- A fórmula que resta depois de lida a palavra `u`. -/
def res : Fm → List Bool → Fm
  | g, [] => g
  | g, b :: u => res (fixa b g) u

theorem res_append : ∀ (u v : List Bool) (g : Fm), res g (u ++ v) = res (res g u) v
  | [], _, _ => rfl
  | b :: t, v, g => res_append t v (fixa b g)

theorem res_um (g : Fm) (u : List Bool) (b : Bool) : res g (u ++ [b]) = fixa b (res g u) :=
  (res_append u [b] g).trans rfl

theorem ver_res : ∀ (u : List Bool) (g : Fm), verificaNaFita g u = verificaNaFita (res g u) []
  | [], _ => rfl
  | b :: t, g => (formula_fixada b t g).trans (ver_res t (fixa b g))

/-! ## O que atravessa o corte -/

/-- A cláusula traz alguma letra de posto `k` ou maior. -/
def Pk (k : ℕ) (C : List (ℕ × Bool)) : Bool := C.any fun p => decide (k ≤ p.1)

/-- As cláusulas que ainda trazem letra por ler depois de `k` letras. -/
def vivo (k : ℕ) (g : Fm) : Fm := g.filter (Pk k)

/-- A letra `i` aparece em `h`. -/
def oc (h : Fm) (i : ℕ) : Bool := h.any fun C => C.any fun p => p.1 == i

theorem Pk_fixaC (k : ℕ) : ∀ C : List (ℕ × Bool), Pk (k + 1) C = Pk k (fixaC C)
  | [] => rfl
  | (0, s) :: C => by
      have ih := Pk_fixaC k C
      have e : fixaC ((0, s) :: C) = fixaC C := rfl
      rw [e, ← ih]
      unfold Pk
      rw [List.any_cons]
      simp
  | (j + 1, s) :: C => by
      have ih := Pk_fixaC k C
      have e : fixaC ((j + 1, s) :: C) = (j, s) :: fixaC C := rfl
      rw [e]
      unfold Pk at ih ⊢
      rw [List.any_cons, List.any_cons, ih]
      simp

theorem fixa_vivo (b : Bool) (k : ℕ) : ∀ g : Fm, fixa b (vivo (k + 1) g) = vivo k (fixa b g)
  | [] => rfl
  | C :: g => by
      have ih := fixa_vivo b k g
      have hP := Pk_fixaC k C
      by_cases hs : (C.any fun p => p.1 == 0 && p.2 == b) = true
      · have e2 : fixa b (C :: g) = fixa b g := by simp only [fixa, if_pos hs]
        by_cases hp : Pk (k + 1) C = true
        · have e1 : vivo (k + 1) (C :: g) = C :: vivo (k + 1) g := List.filter_cons_of_pos hp
          have e3 : fixa b (C :: vivo (k + 1) g) = fixa b (vivo (k + 1) g) := by
            simp only [fixa, if_pos hs]
          rw [e1, e3, e2, ih]
        · have e1 : vivo (k + 1) (C :: g) = vivo (k + 1) g := List.filter_cons_of_neg hp
          rw [e1, e2, ih]
      · have e2 : fixa b (C :: g) = fixaC C :: fixa b g := by simp only [fixa, if_neg hs]
        by_cases hp : Pk (k + 1) C = true
        · have e1 : vivo (k + 1) (C :: g) = C :: vivo (k + 1) g := List.filter_cons_of_pos hp
          have e3 : fixa b (C :: vivo (k + 1) g) = fixaC C :: fixa b (vivo (k + 1) g) := by
            simp only [fixa, if_neg hs]
          have hp' : Pk k (fixaC C) = true := by
            rw [← hP]
            exact hp
          have e4 : vivo k (fixaC C :: fixa b g) = fixaC C :: vivo k (fixa b g) :=
            List.filter_cons_of_pos hp'
          rw [e1, e3, e2, e4, ih]
        · have e1 : vivo (k + 1) (C :: g) = vivo (k + 1) g := List.filter_cons_of_neg hp
          have hp' : ¬ Pk k (fixaC C) = true := by
            rw [← hP]
            exact hp
          have e4 : vivo k (fixaC C :: fixa b g) = vivo k (fixa b g) :=
            List.filter_cons_of_neg hp'
          rw [e1, e2, e4, ih]

theorem res_vivo : ∀ (u : List Bool) (k : ℕ) (g : Fm),
    res (vivo (k + u.length) g) u = vivo k (res g u)
  | [], _, _ => rfl
  | b :: t, k, g => by
      have e : vivo (k + (b :: t).length) g = vivo (k + t.length + 1) g := rfl
      show res (fixa b (vivo (k + (b :: t).length) g)) t = vivo k (res (fixa b g) t)
      rw [e, fixa_vivo, res_vivo t k (fixa b g)]

theorem vivo_zero (X : Fm) (h : ¬ temVazia X = true) : vivo 0 X = X := by
  unfold vivo
  rw [List.filter_eq_self]
  intro C hC
  cases C with
  | nil => exact absurd (decide_eq_true hC) h
  | cons p t => simp [Pk]

/-! ## Quem não aparece não muda o resto -/

theorem fixa_sem_toque (b : Bool) : ∀ h : Fm, (∀ C ∈ h, tocaC C = false) → fixa b h = h.map fixaC
  | [], _ => rfl
  | C :: h, hn => by
      have ih := fixa_sem_toque b h (fun D hD => hn D (List.mem_cons_of_mem _ hD))
      have hb : ¬ (C.any fun p => p.1 == 0 && p.2 == b) = true := by
        rw [nao_toca_nao_cumpre b C (hn C List.mem_cons_self)]
        simp
      have e : fixa b (C :: h) = fixaC C :: fixa b h := by simp only [fixa, if_neg hb]
      rw [e, List.map_cons, ih]

theorem mem_fixaC : ∀ (C : List (ℕ × Bool)) (q : ℕ × Bool), q ∈ fixaC C → (q.1 + 1, q.2) ∈ C
  | [], q, h => by simp [fixaC] at h
  | (0, _) :: C, q, h => List.mem_cons_of_mem _ (mem_fixaC C q h)
  | (j + 1, s) :: C, q, h => by
      have h' : q ∈ (j, s) :: fixaC C := h
      rcases List.mem_cons.mp h' with h1 | h1
      · rw [h1]
        exact List.mem_cons_self
      · exact List.mem_cons_of_mem _ (mem_fixaC C q h1)

theorem oc_fixa (c : Bool) (h : Fm) (i : ℕ) (hi : oc (fixa c h) i = true) :
    oc h (i + 1) = true := by
  have hi' : ((fixa c h).any fun C => C.any fun p => p.1 == i) = true := hi
  obtain ⟨D, hD, hq⟩ := List.any_eq_true.mp hi'
  obtain ⟨q, hqD, hqi⟩ := List.any_eq_true.mp hq
  obtain ⟨C, hC, hDC⟩ := mem_fixa c h D hD
  rw [hDC] at hqD
  have hm := mem_fixaC C q hqD
  have hqi' : q.1 = i := beq_iff_eq.mp hqi
  show (h.any fun C => C.any fun p => p.1 == i + 1) = true
  exact List.any_eq_true.mpr ⟨C, hC, List.any_eq_true.mpr ⟨(q.1 + 1, q.2), hm, by simp [hqi']⟩⟩

/-- Duas palavras que concordam nas letras que aparecem deixam o mesmo resto. -/
theorem res_congr : ∀ (u u' : List Bool) (h : Fm), u.length = u'.length →
    (∀ i, oc h i = true → u[i]? = u'[i]?) → res h u = res h u'
  | [], [], _, _, _ => rfl
  | [], _ :: _, _, hl, _ => by simp at hl
  | _ :: _, [], _, hl, _ => by simp at hl
  | b :: t, b' :: t', h, hl, hag => by
      have hl' : t.length = t'.length := by simpa using hl
      have hstep : ∀ c : Bool, ∀ i, oc (fixa c h) i = true → t[i]? = t'[i]? := by
        intro c i hi
        have h1 := hag (i + 1) (oc_fixa c h i hi)
        simpa using h1
      by_cases occ : oc h 0 = true
      · have hb : b = b' := by
          have h1 := hag 0 occ
          simpa using h1
        rw [hb]
        exact res_congr t t' (fixa b' h) hl' (hstep b')
      · have hn : ∀ C ∈ h, tocaC C = false := by
          intro C hC
          cases ht : tocaC C with
          | false => rfl
          | true =>
              have ho : (h.any fun C => C.any fun p => p.1 == 0) = true :=
                List.any_eq_true.mpr ⟨C, hC, ht⟩
              exact absurd ho occ
        have e : fixa b h = fixa b' h := by
          rw [fixa_sem_toque b h hn, fixa_sem_toque b' h hn]
        show res (fixa b h) t = res (fixa b' h) t'
        rw [e]
        exact res_congr t t' (fixa b' h) hl' (hstep b')

/-! ## A máscara do corte -/

/-- A palavra com as letras fora da máscara apagadas. -/
def mascara : (ℕ → Bool) → List Bool → List Bool
  | _, [] => []
  | M, b :: t => (M 0 && b) :: mascara (fun i => M (i + 1)) t

theorem mascara_length : ∀ (u : List Bool) (M : ℕ → Bool), (mascara M u).length = u.length
  | [], _ => rfl
  | b :: t, M => by
      show ((M 0 && b) :: mascara (fun i => M (i + 1)) t).length = (b :: t).length
      rw [List.length_cons, List.length_cons, mascara_length t]

theorem mask_get : ∀ (u : List Bool) (M : ℕ → Bool) (i : ℕ), M i = true →
    (mascara M u)[i]? = u[i]?
  | [], _, _, _ => rfl
  | b :: t, M, 0, h => by simp [mascara, h]
  | b :: t, M, i + 1, h => by
      have ih := mask_get t (fun j => M (j + 1)) i h
      simpa [mascara] using ih

/-- Quantas das `k` primeiras letras estão na máscara. -/
def conta : (ℕ → Bool) → ℕ → ℕ
  | _, 0 => 0
  | M, k + 1 => (bif M 0 then 1 else 0) + conta (fun i => M (i + 1)) k

/-- As palavras de `k` letras já apagadas fora da máscara. -/
def mascaradas : (ℕ → Bool) → ℕ → List (List Bool)
  | _, 0 => [[]]
  | M, k + 1 =>
      bif M 0 then
        (mascaradas (fun i => M (i + 1)) k).map (List.cons true) ++
          (mascaradas (fun i => M (i + 1)) k).map (List.cons false)
      else (mascaradas (fun i => M (i + 1)) k).map (List.cons false)

theorem mascaradas_length : ∀ (k : ℕ) (M : ℕ → Bool), (mascaradas M k).length = 2 ^ conta M k
  | 0, _ => rfl
  | k + 1, M => by
      have ih := mascaradas_length k (fun i => M (i + 1))
      rw [mascaradas, conta]
      cases M 0
      · simp [ih]
      · simp [ih] <;> ring

theorem conta_le : ∀ (k : ℕ) (M : ℕ → Bool), conta M k ≤ k
  | 0, _ => Nat.le_refl 0
  | k + 1, M => by
      have ih := conta_le k (fun i => M (i + 1))
      rw [conta]
      cases M 0 <;> simp <;> omega

theorem mem_mascaradas : ∀ (u : List Bool) (M : ℕ → Bool) (k : ℕ), u.length = k →
    mascara M u ∈ mascaradas M k
  | [], M, k, h => by
      rw [← h]
      show ([] : List Bool) ∈ [[]]
      exact List.mem_singleton.mpr rfl
  | b :: t, M, k, h => by
      cases k with
      | zero => simp at h
      | succ k =>
          have ht : t.length = k := by simpa using h
          have ih := mem_mascaradas t (fun i => M (i + 1)) k ht
          have e1 : mascara M (b :: t) = (M 0 && b) :: mascara (fun i => M (i + 1)) t := rfl
          rw [e1, mascaradas]
          cases M 0
          · exact List.mem_map.mpr ⟨_, ih, rfl⟩
          · cases b
            · exact List.mem_append_right _ (List.mem_map.mpr ⟨_, ih, rfl⟩)
            · exact List.mem_append_left _ (List.mem_map.mpr ⟨_, ih, rfl⟩)

/-- As letras lidas que ainda aparecem em cláusula com letra por ler. -/
def viva (k : ℕ) (f : Fm) : ℕ → Bool := fun i => oc (vivo k f) i

/-- A largura do corte `k`: quantas das `k` letras lidas ainda atravessam. -/
def largura (f : Fm) (k : ℕ) : ℕ := conta (viva k f) k

theorem a_largura_nao_passa_do_corte (f : Fm) (k : ℕ) : largura f k ≤ k :=
  conta_le k (viva k f)

/-- Sem cláusula vazia, o resto depende só das letras que atravessam o corte. -/
theorem residuo_vivo (f : Fm) (k : ℕ) (u : List Bool) (hk : u.length = k)
    (hv : ¬ temVazia (res f u) = true) :
    res f u = res (vivo k f) (mascara (viva k f) u) := by
  have h1 := vivo_zero (res f u) hv
  have h2 := res_vivo u 0 f
  rw [Nat.zero_add, hk] at h2
  have h3 := res_congr u (mascara (viva k f) u) (vivo k f)
    (mascara_length u (viva k f)).symm
    (fun i hi => (mask_get u (viva k f) i hi).symm)
  exact h1.symm.trans (h2.symm.trans h3)

/-! ## O leitor por camadas -/

/-- Todo resto que já traz a cláusula vazia é o mesmo resto morto. -/
def norm (g : Fm) : Fm := if temVazia g = true then [[]] else g

theorem norm_vazio : norm ([] : Fm) = [] := by
  have h : ¬ temVazia ([] : Fm) = true := by simp [temVazia]
  unfold norm
  rw [if_neg h]

theorem norm_eq_nil (g : Fm) (hn : norm g = []) : g = [] := by
  by_cases h : temVazia g = true
  · unfold norm at hn
    rw [if_pos h] at hn
    simp at hn
  · unfold norm at hn
    rw [if_neg h] at hn
    exact hn

theorem vazia_fica (b : Bool) : ∀ g : Fm, ([] : List (ℕ × Bool)) ∈ g → ([] : List (ℕ × Bool)) ∈ fixa b g
  | [], h => by simp at h
  | C :: g, h => by
      rcases List.mem_cons.mp h with h1 | h1
      · have e : fixa b (([] : List (ℕ × Bool)) :: g) = [] :: fixa b g := rfl
        rw [← h1, e]
        exact List.mem_cons_self
      · have ih := vazia_fica b g h1
        by_cases hs : (C.any fun p => p.1 == 0 && p.2 == b) = true
        · have e : fixa b (C :: g) = fixa b g := by simp only [fixa, if_pos hs]
          rw [e]
          exact ih
        · have e : fixa b (C :: g) = fixaC C :: fixa b g := by simp only [fixa, if_neg hs]
          rw [e]
          exact List.mem_cons_of_mem _ ih

theorem normN (b : Bool) (g : Fm) : norm (fixa b (norm g)) = norm (fixa b g) := by
  by_cases h : temVazia g = true
  · have hm : ([] : List (ℕ × Bool)) ∈ g := of_decide_eq_true h
    have h2 : temVazia (fixa b g) = true := decide_eq_true (vazia_fica b g hm)
    have e1 : norm g = [[]] := by
      unfold norm
      rw [if_pos h]
    have e2 : fixa b ([[]] : Fm) = [[]] := rfl
    have e3 : norm (fixa b g) = [[]] := by
      unfold norm
      rw [if_pos h2]
    have h4 : temVazia ([[]] : Fm) = true := by simp [temVazia]
    have e4 : norm ([[]] : Fm) = [[]] := by
      unfold norm
      rw [if_pos h4]
    rw [e1, e2, e4, e3]
  · have e1 : norm g = g := by
      unfold norm
      rw [if_neg h]
    rw [e1]

/-- De uma camada à seguinte: cada resto lê a próxima letra dos dois jeitos. -/
def passo (L : List Fm) : List Fm :=
  (L.flatMap fun g => [norm (fixa true g), norm (fixa false g)]).dedup

/-- Os restos distintos depois de `k` letras. -/
def camada (f : Fm) : ℕ → List Fm
  | 0 => [norm f]
  | k + 1 => passo (camada f k)

theorem mem_camada (f : Fm) : ∀ (k : ℕ) (g : Fm), g ∈ camada f k →
    ∃ u : List Bool, u.length = k ∧ g = norm (res f u)
  | 0, g, h => by
      have h' : g ∈ [norm f] := h
      exact ⟨[], rfl, List.mem_singleton.mp h'⟩
  | k + 1, g, h => by
      have h' : g ∈ ((camada f k).flatMap fun g0 =>
          [norm (fixa true g0), norm (fixa false g0)]).dedup := h
      rw [List.mem_dedup, List.mem_flatMap] at h'
      obtain ⟨g0, hg0, hg⟩ := h'
      obtain ⟨u, hu, hgu⟩ := mem_camada f k g0 hg0
      have key : ∀ b : Bool, norm (fixa b g0) = norm (res f (u ++ [b])) := by
        intro b
        rw [hgu, normN, res_um]
      have hg' : g ∈ [norm (fixa true g0), norm (fixa false g0)] := hg
      rcases List.mem_cons.mp hg' with h1 | h2
      · exact ⟨u ++ [true], by simp [hu], h1.trans (key true)⟩
      · have h3 : g = norm (fixa false g0) := List.mem_singleton.mp h2
        exact ⟨u ++ [false], by simp [hu], h3.trans (key false)⟩

theorem camada_mem (f : Fm) (u : List Bool) : norm (res f u) ∈ camada f u.length := by
  induction u using List.reverseRecOn with
  | nil =>
      show norm f ∈ [norm f]
      exact List.mem_singleton.mpr rfl
  | append_singleton t b ih =>
      have hl : (t ++ [b]).length = t.length + 1 := by simp
      rw [hl, res_um]
      show norm (fixa b (res f t)) ∈ ((camada f t.length).flatMap fun g0 =>
          [norm (fixa true g0), norm (fixa false g0)]).dedup
      rw [List.mem_dedup, List.mem_flatMap]
      refine ⟨norm (res f t), ih, ?_⟩
      show norm (fixa b (res f t)) ∈
        [norm (fixa true (norm (res f t))), norm (fixa false (norm (res f t)))]
      rw [normN true, normN false]
      cases b
      · exact List.mem_cons_of_mem _ List.mem_cons_self
      · exact List.mem_cons_self

/-- A fórmula tem Nome se e somente se a fórmula vazia está na camada `n`. -/
theorem tem_nome_sse_camada (f : Fm) (n : ℕ) (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    satisfazivel f ↔ ([] : Fm) ∈ camada f n := by
  constructor
  · intro hs
    have hz := (o_sentido_e_o_zero_de_Z f n hlim).mp hs
    obtain ⟨x, hl, hv⟩ := (o_zero_de_Z_conta_os_nomes f n).mp hz
    rw [ver_res x f] at hv
    have hr := palavra_vazia_so_le_formula_vazia (res f x) hv
    have hm := camada_mem f x
    rw [hr, norm_vazio, hl] at hm
    exact hm
  · intro hm
    obtain ⟨u, _, hu⟩ := mem_camada f n [] hm
    have hr := norm_eq_nil _ hu.symm
    have hv : verificaNaFita (res f u) [] = true := by
      rw [hr]
      rfl
    exact ⟨u, (ver_res u f).trans hv⟩

/-- ★ O leitor por camadas lê o sentido. -/
theorem o_leitor_por_camadas_le_o_sentido (f : Fm) (n : ℕ)
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    decideSAT f = decide (([] : Fm) ∈ camada f n) := by
  have h := tem_nome_sse_camada f n hlim
  by_cases hs : satisfazivel f
  · have hm := h.mp hs
    simp [decideSAT, hs, hm]
  · have hm : ¬ ([] : Fm) ∈ camada f n := fun x => hs (h.mpr x)
    simp [decideSAT, hs, hm]

theorem camada_nodup (f : Fm) : ∀ k : ℕ, (camada f k).Nodup
  | 0 => by
      show [norm f].Nodup
      exact List.nodup_singleton _
  | k + 1 => by
      show ((camada f k).flatMap fun g0 =>
          [norm (fixa true g0), norm (fixa false g0)]).dedup.Nodup
      exact List.nodup_dedup _

/-- ★ A camada cabe no corte: no máximo `1 + 2^largura` restos. -/
theorem a_camada_cabe_no_corte (f : Fm) (k : ℕ) :
    (camada f k).length ≤ 1 + 2 ^ largura f k := by
  have hsub : ∀ g, g ∈ camada f k →
      g ∈ ([[]] : Fm) :: (mascaradas (viva k f) k).map (res (vivo k f)) := by
    intro g hg
    obtain ⟨u, hu, hgu⟩ := mem_camada f k g hg
    by_cases hv : temVazia (res f u) = true
    · have e : norm (res f u) = [[]] := by
        unfold norm
        rw [if_pos hv]
      rw [hgu, e]
      exact List.mem_cons_self
    · have e : norm (res f u) = res f u := by
        unfold norm
        rw [if_neg hv]
      rw [hgu, e, residuo_vivo f k u hu hv]
      exact List.mem_cons_of_mem _
        (List.mem_map.mpr ⟨_, mem_mascaradas u (viva k f) k hu, rfl⟩)
  have hlen := (List.subperm_of_subset (camada_nodup f k) (fun g hg => hsub g hg)).length_le
  rw [List.length_cons, List.length_map, mascaradas_length] at hlen
  unfold largura
  omega

/-- O relógio do leitor por camadas: a soma dos tamanhos das camadas de `0` a `n`. -/
def relogio (f : Fm) : ℕ → ℕ
  | 0 => (camada f 0).length
  | n + 1 => relogio f n + (camada f (n + 1)).length

/-- ★ O relógio cabe na largura: se todo corte tem largura no máximo `w`, o relógio é no
máximo `(n + 1) · (1 + 2^w)`. -/
theorem o_relogio_cabe_na_largura (f : Fm) (w : ℕ) :
    ∀ n : ℕ, (∀ k, k ≤ n → largura f k ≤ w) → relogio f n ≤ (n + 1) * (1 + 2 ^ w)
  | 0, h => by
      have a := a_camada_cabe_no_corte f 0
      have b := Nat.pow_le_pow_right (by norm_num : 0 < 2) (h 0 (Nat.le_refl 0))
      show (camada f 0).length ≤ (0 + 1) * (1 + 2 ^ w)
      omega
  | n + 1, h => by
      have ih := o_relogio_cabe_na_largura f w n (fun k hk => h k (Nat.le_succ_of_le hk))
      have a := a_camada_cabe_no_corte f (n + 1)
      have b := Nat.pow_le_pow_right (by norm_num : 0 < 2) (h (n + 1) (Nat.le_refl _))
      have e : (n + 1 + 1) * (1 + 2 ^ w) = (n + 1) * (1 + 2 ^ w) + (1 + 2 ^ w) :=
        Nat.succ_mul (n + 1) (1 + 2 ^ w)
      show relogio f n + (camada f (n + 1)).length ≤ (n + 1 + 1) * (1 + 2 ^ w)
      omega

end TGLExt.OTetoDoCorte
