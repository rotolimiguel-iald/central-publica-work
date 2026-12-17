import TGLExt.OFechoCompleto
import Mathlib.Tactic

/-!
# O peso do não ser e o gradiente negativo lido (candidato, 15/12/2026)

Palavras do operador (15/12/2026): «o espaço de busca (sonda) é justamente o bloqueio
(separação) do não ser - o que não pode ocupar o posto - gradiente negativo sendo lido».

Cada cláusula bloqueia as palavras que a negam. Sem letra repetida, uma cláusula de largura `l`
bloqueia a fração `2^(−l)` das palavras. O peso do não ser é a soma dessas frações, um número
racional lido só da fórmula:

* `w C = (1/2)^|C|`, `peso f = ∑_C w C`.
* `fixa i b f`: ocupar o posto `i` com a face `b` (a cláusula cumprida sai; a letra `i` sai das
  outras, que encurtam).
* `★ a_media_das_faces`: sem letra repetida nas cláusulas,
  `peso (fixa i true f) + peso (fixa i false f) = 2 · peso f`. A média das duas faces é o peso
  atual.
* `face i f`: a face de peso menor. `★ a_face_nao_sobe`: `peso (fixa i (face i f) f) ≤ peso f`.
  É o gradiente negativo lido: em todo posto há uma face que não sobe o peso.
* `ergue k i f`: as `k` faces escolhidas em ordem, a partir do posto `i`.
* `★ o_peso_menor_que_um_tem_nome`: letras abaixo de `n`, sem letra repetida, `peso f < 1`:
  a palavra `ergue n 0 f` cumpre a fórmula. O Nome se ergue em `n` escolhas, sem busca, e a
  palavra é conferida.

## A parede, em teorema

* `★ com_peso_um_o_sinal_nao_decide`: há uma fórmula de peso `1` com Nome e uma fórmula de peso
  `1` sem Nome. O peso, sozinho, não lê o sentido de toda fórmula.

O que isto não prova: nada para `peso f ≥ 1`; nenhum relógio de máquina (as `n` escolhas são
contadas em somas de racionais, não em passos de `FinTM2`). `AFronteira` segue [OPEN].
-/

namespace TGLExt.OPesoDoNaoSer

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica TGLExt.OFechoComoProjecao
open TGLExt.OFechoTruncado TGLExt.OFechoCompleto

abbrev Clau := List (ℕ × Bool)
abbrev Form := List Clau

/-- A fração das palavras que a cláusula bloqueia. -/
def w (C : Clau) : ℚ := (2 : ℚ)⁻¹ ^ C.length

/-- O peso do não ser. -/
def peso (f : Form) : ℚ := (f.map w).sum

/-- A cláusula sem a letra `i`. -/
def semLetra (i : ℕ) (C : Clau) : Clau := C.filter fun p => p.1 != i

/-- Ocupar o posto `i` com a face `b`. -/
def fixa (i : ℕ) (b : Bool) (f : Form) : Form :=
  (f.filter fun C => decide ((i, b) ∉ C)).map (semLetra i)

/-- O peso da cláusula depois da ocupação. -/
def pc (i : ℕ) (b : Bool) (C : Clau) : ℚ := if (i, b) ∈ C then 0 else w (semLetra i C)

theorem mem_semLetra (i : ℕ) (C : Clau) (p : ℕ × Bool) : p ∈ semLetra i C ↔ p ∈ C ∧ p.1 ≠ i := by
  unfold semLetra
  rw [List.mem_filter]
  simp

theorem semLetra_sem (i : ℕ) (C : Clau) (h : ∀ p ∈ C, p.1 ≠ i) : semLetra i C = C :=
  List.filter_eq_self.2 fun p hp => by simpa using h p hp

theorem pc_sem (i : ℕ) (b : Bool) (C : Clau) (h : ∀ p ∈ C, p.1 ≠ i) : pc i b C = w C := by
  have h1 : (i, b) ∉ C := fun hm => h _ hm rfl
  unfold pc
  rw [if_neg h1, semLetra_sem i C h]

/-- Sem letra repetida, a letra `i` aparece uma só vez, com uma só face. -/
theorem uma_so (i : ℕ) : ∀ (C : Clau), (C.map Prod.fst).Nodup → ∀ c : Bool, (i, c) ∈ C →
    (i, !c) ∉ C ∧ (semLetra i C).length + 1 = C.length
  | [], _, c, h => by simp at h
  | q :: C, hn, c, h => by
      rw [List.map_cons, List.nodup_cons] at hn
      obtain ⟨hq, hn'⟩ := hn
      by_cases e : q.1 = i
      · have hC : ∀ p ∈ C, p.1 ≠ i := fun p hp hpi =>
          hq (List.mem_map.2 ⟨p, hp, hpi.trans e.symm⟩)
        have hq' : q = (i, c) := by
          rcases List.mem_cons.1 h with h1 | h1
          · exact h1.symm
          · exact absurd rfl (hC _ h1)
        have ht : semLetra i (q :: C) = C := by
          have e1 : semLetra i (q :: C) = semLetra i C := by
            unfold semLetra
            exact List.filter_cons_of_neg (by simp [e])
          rw [e1, semLetra_sem i C hC]
        refine ⟨?_, by rw [ht]; rfl⟩
        intro hm
        rcases List.mem_cons.1 hm with h1 | h1
        · rw [hq'] at h1
          have h2 := (Prod.mk.inj h1).2
          cases c <;> simp at h2
        · exact hC _ h1 rfl
      · have hin : (i, c) ∈ C := by
          rcases List.mem_cons.1 h with h1 | h1
          · exact absurd (by subst h1; rfl) e
          · exact h1
        obtain ⟨ih1, ih2⟩ := uma_so i C hn' c hin
        have ht : semLetra i (q :: C) = q :: semLetra i C := by
          unfold semLetra
          exact List.filter_cons_of_pos (by simpa using e)
        refine ⟨?_, by rw [ht, List.length_cons, List.length_cons, ih2]⟩
        intro hm
        rcases List.mem_cons.1 hm with h1 | h1
        · exact e (by subst h1; rfl)
        · exact ih1 h1

/-- Na cláusula, a média das duas faces é o peso atual. -/
theorem media (i : ℕ) (C : Clau) (hn : (C.map Prod.fst).Nodup) :
    pc i true C + pc i false C = 2 * w C := by
  by_cases h : ∀ p ∈ C, p.1 ≠ i
  · rw [pc_sem i true C h, pc_sem i false C h]
    ring
  · push_neg at h
    obtain ⟨p, hp, hpi⟩ := h
    have hpe : p = (i, p.2) := Prod.ext hpi rfl
    rw [hpe] at hp
    obtain ⟨h1, h2⟩ := uma_so i C hn p.2 hp
    have hw : w (semLetra i C) = 2 * w C := by
      unfold w
      rw [← h2, pow_succ]
      ring
    cases hc : p.2
    · rw [hc] at hp h1
      have e1 : pc i false C = 0 := by unfold pc; exact if_pos hp
      have e2 : pc i true C = w (semLetra i C) := by unfold pc; exact if_neg h1
      rw [e1, e2, hw]
      ring
    · rw [hc] at hp h1
      have e1 : pc i true C = 0 := by unfold pc; exact if_pos hp
      have e2 : pc i false C = w (semLetra i C) := by unfold pc; exact if_neg h1
      rw [e1, e2, hw]
      ring

theorem mem_fixa (i : ℕ) (b : Bool) (f : Form) (D : Clau) (h : D ∈ fixa i b f) :
    ∃ C ∈ f, (i, b) ∉ C ∧ D = semLetra i C := by
  unfold fixa at h
  obtain ⟨C, hC, rfl⟩ := List.mem_map.1 h
  obtain ⟨h1, h2⟩ := List.mem_filter.1 hC
  exact ⟨C, h1, by simpa using h2, rfl⟩

theorem mem_fixa_intro (i : ℕ) (b : Bool) (f : Form) (C : Clau) (hC : C ∈ f)
    (hm : (i, b) ∉ C) : semLetra i C ∈ fixa i b f := by
  unfold fixa
  exact List.mem_map.2 ⟨C, List.mem_filter.2 ⟨hC, by simpa using hm⟩, rfl⟩

theorem peso_cons (C : Clau) (f : Form) : peso (C :: f) = w C + peso f := by
  unfold peso
  rw [List.map_cons, List.sum_cons]

theorem fixa_cons_pos (i : ℕ) (b : Bool) (C : Clau) (f : Form) (h : (i, b) ∈ C) :
    fixa i b (C :: f) = fixa i b f := by
  have e : (C :: f).filter (fun C => decide ((i, b) ∉ C))
      = f.filter (fun C => decide ((i, b) ∉ C)) :=
    List.filter_cons_of_neg (by simpa using h)
  unfold fixa
  rw [e]

theorem fixa_cons_neg (i : ℕ) (b : Bool) (C : Clau) (f : Form) (h : (i, b) ∉ C) :
    fixa i b (C :: f) = semLetra i C :: fixa i b f := by
  have e : (C :: f).filter (fun C => decide ((i, b) ∉ C))
      = C :: f.filter (fun C => decide ((i, b) ∉ C)) :=
    List.filter_cons_of_pos (by simpa using h)
  unfold fixa
  rw [e, List.map_cons]

theorem peso_fixa (i : ℕ) (b : Bool) (f : Form) :
    peso (fixa i b f) = (f.map (pc i b)).sum := by
  induction f with
  | nil => rfl
  | cons C f ih =>
    rw [List.map_cons, List.sum_cons, ← ih]
    by_cases h : (i, b) ∈ C
    · have e : pc i b C = 0 := by unfold pc; exact if_pos h
      rw [fixa_cons_pos i b C f h, e, zero_add]
    · have e : pc i b C = w (semLetra i C) := by unfold pc; exact if_neg h
      rw [fixa_cons_neg i b C f h, peso_cons, e]

/-- ★ A média das duas faces é o peso atual. -/
theorem a_media_das_faces (i : ℕ) (f : Form) (hn : ∀ C ∈ f, (C.map Prod.fst).Nodup) :
    peso (fixa i true f) + peso (fixa i false f) = 2 * peso f := by
  rw [peso_fixa, peso_fixa]
  induction f with
  | nil => simp [peso]
  | cons C f ih =>
    rw [List.map_cons, List.sum_cons, List.map_cons, List.sum_cons, peso_cons]
    have h1 := media i C (hn C (by simp))
    have h2 := ih fun D hD => hn D (by simp [hD])
    linarith

/-- A face de peso menor. -/
def face (i : ℕ) (f : Form) : Bool := decide (peso (fixa i true f) ≤ peso (fixa i false f))

/-- ★ O gradiente negativo lido: em todo posto há uma face que não sobe o peso. -/
theorem a_face_nao_sobe (i : ℕ) (f : Form) (hn : ∀ C ∈ f, (C.map Prod.fst).Nodup) :
    peso (fixa i (face i f) f) ≤ peso f := by
  have h := a_media_das_faces i f hn
  by_cases c : peso (fixa i true f) ≤ peso (fixa i false f)
  · have e : face i f = true := by unfold face; exact decide_eq_true c
    rw [e]
    linarith
  · have e : face i f = false := by unfold face; exact decide_eq_false c
    rw [e]
    linarith

theorem w_nonneg (C : Clau) : 0 ≤ w C := by
  unfold w
  positivity

theorem peso_nonneg (f : Form) : 0 ≤ peso f := by
  induction f with
  | nil => simp [peso]
  | cons C f ih =>
    rw [peso_cons]
    have := w_nonneg C
    linarith

/-- A cláusula vazia bloqueia tudo. -/
theorem peso_vazia (f : Form) (h : ([] : Clau) ∈ f) : 1 ≤ peso f := by
  induction f with
  | nil => simp at h
  | cons C f ih =>
    rw [peso_cons]
    rcases List.mem_cons.1 h with h1 | h1
    · have e : w C = 1 := by rw [← h1]; simp [w]
      have := peso_nonneg f
      linarith
    · have := ih h1
      have := w_nonneg C
      linarith

/-- A palavra lê a fórmula: em toda cláusula há uma letra cumprida. -/
def cumpreTudo (u : List Bool) (f : Form) : Prop := ∀ C ∈ f, ∃ p ∈ C, u[p.1]? = some p.2

theorem a_volta (u : List Bool) (i : ℕ) (b : Bool) (f : Form) (hu : u[i]? = some b)
    (h : cumpreTudo u (fixa i b f)) : cumpreTudo u f := by
  intro C hC
  by_cases hm : (i, b) ∈ C
  · exact ⟨(i, b), hm, hu⟩
  · obtain ⟨p, hp, hpu⟩ := h (semLetra i C) (mem_fixa_intro i b f C hC hm)
    exact ⟨p, ((mem_semLetra i C p).1 hp).1, hpu⟩

/-- As faces escolhidas em ordem, a partir do posto `i`. -/
def ergue : ℕ → ℕ → Form → List Bool
  | 0, _, _ => []
  | k + 1, i, f => face i f :: ergue k (i + 1) (fixa i (face i f) f)

theorem no_posto (u : List Bool) (b : Bool) (r : List Bool) :
    ((u ++ [b]) ++ r)[u.length]? = some b := by
  rw [List.append_assoc, List.getElem?_append_right (Nat.le_refl _)]
  simp

theorem ergue_le : ∀ (k i : ℕ) (f : Form) (u : List Bool), u.length = i →
    (∀ C ∈ f, (C.map Prod.fst).Nodup) → (∀ C ∈ f, ∀ p ∈ C, i ≤ p.1 ∧ p.1 < i + k) →
    peso f < 1 → cumpreTudo (u ++ ergue k i f) f
  | 0, i, f, u, _, _, hl, hp => by
      intro C hC
      exfalso
      have hCnil : C = [] := by
        cases C with
        | nil => rfl
        | cons p C' =>
          have := hl _ hC p (by simp)
          omega
      subst hCnil
      have := peso_vazia f hC
      linarith
  | k + 1, i, f, u, hu, hn, hl, hp => by
      subst hu
      have h1 := a_face_nao_sobe u.length f hn
      have hn' : ∀ D ∈ fixa u.length (face u.length f) f, (D.map Prod.fst).Nodup := by
        intro D hD
        obtain ⟨C, hC, _, rfl⟩ := mem_fixa _ _ _ _ hD
        have hs : List.Sublist (semLetra u.length C) C := by
          unfold semLetra
          first
            | exact List.filter_sublist
            | exact List.filter_sublist _
            | simp
        exact (hn C hC).sublist (hs.map Prod.fst)
      have hl' : ∀ D ∈ fixa u.length (face u.length f) f, ∀ p ∈ D,
          u.length + 1 ≤ p.1 ∧ p.1 < u.length + 1 + k := by
        intro D hD p hp
        obtain ⟨C, hC, _, rfl⟩ := mem_fixa _ _ _ _ hD
        obtain ⟨hpC, hpi⟩ := (mem_semLetra _ _ _).1 hp
        have := hl C hC p hpC
        omega
      have ih := ergue_le k (u.length + 1) (fixa u.length (face u.length f) f)
        (u ++ [face u.length f]) (by simp) hn' hl' (lt_of_le_of_lt h1 hp)
      have e : u ++ ergue (k + 1) u.length f
          = (u ++ [face u.length f]) ++ ergue k (u.length + 1)
              (fixa u.length (face u.length f) f) := by
        show u ++ (face u.length f :: ergue k (u.length + 1)
          (fixa u.length (face u.length f) f)) = _
        simp
      rw [e]
      exact a_volta _ u.length _ f (no_posto u _ _) ih

/-- ★ Com peso menor que um, o Nome se ergue em `n` escolhas e a palavra é conferida. -/
theorem o_peso_menor_que_um_tem_nome (n : ℕ) (f : Form)
    (hn : ∀ C ∈ f, (C.map Prod.fst).Nodup) (hl : ∀ C ∈ f, ∀ p ∈ C, p.1 < n)
    (hp : peso f < 1) :
    verificaNaFita f (ergue n 0 f) = true ∧ satisfazivel f := by
  have h := ergue_le n 0 f [] rfl hn
    (fun C hC p hpC => ⟨Nat.zero_le _, by have := hl C hC p hpC; omega⟩) hp
  have hv : verificaNaFita f (ergue n 0 f) = true := by
    rw [ver_sse]
    intro C hC
    obtain ⟨p, hpC, hpu⟩ := h C hC
    exact cumpre_de_letra _ C p hpC (by simpa using hpu)
  exact ⟨hv, ⟨_, hv⟩⟩

/-- Peso um, com Nome. -/
def comNome : Form := [[(0, true)], [(1, true)]]

/-- Peso um, sem Nome. -/
def semNome : Form := [[(0, true)], [(0, false)]]

theorem peso_com_nome : peso comNome = 1 := by
  unfold peso comNome w
  norm_num

theorem peso_sem_nome : peso semNome = 1 := by
  unfold peso semNome w
  norm_num

theorem com_nome_tem_nome : satisfazivel comNome := ⟨[true, true], by decide⟩

theorem sem_nome_nao_tem : ¬ satisfazivel semNome := by
  rintro ⟨bs, h⟩
  rw [ver_sse] at h
  obtain ⟨p, hp, h1⟩ := letra_de_cumpre bs _ (h [(0, true)] (by simp [semNome]))
  obtain ⟨q, hq, h2⟩ := letra_de_cumpre bs _ (h [(0, false)] (by simp [semNome]))
  rw [List.mem_singleton] at hp hq
  subst hp
  subst hq
  rw [h1] at h2
  cases h2

/-- ★ A parede: com peso um, o sinal não decide. -/
theorem com_peso_um_o_sinal_nao_decide :
    ∃ f g : Form, peso f = 1 ∧ peso g = 1 ∧ satisfazivel f ∧ ¬ satisfazivel g :=
  ⟨comNome, semNome, peso_com_nome, peso_sem_nome, com_nome_tem_nome, sem_nome_nao_tem⟩

end TGLExt.OPesoDoNaoSer
