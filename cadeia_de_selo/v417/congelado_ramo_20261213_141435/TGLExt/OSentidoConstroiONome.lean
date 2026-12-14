import Mathlib
import TGLExt.AFronteiraNaLinguaClassica

/-!
# O sentido constrói o Nome (oficina, 12/12/2026)

Cunhagem do operador [ONTO]: decidir toda CNF é só reconhecer o sentido, para onde a fita
corre; o sentido de um bit já carrega o Nome inteiro dobrado dentro dele.

Este módulo prova a face clássica dessa frase (a autoredutibilidade de SAT) sobre as
fórmulas da fronteira, sem axioma novo:

* `fixa b f`: a fórmula `f` depois de lida a primeira letra do Nome como `b`.
* `formula_fixada`: ler `b :: bs` em `f` é ler `bs` em `fixa b f`.
* `sentido_se_reparte`: `f` é satisfazível se e somente se uma das duas leituras da primeira
  letra deixa fórmula satisfazível.
* `oNome σ n f`: a palavra de `n` letras escrita perguntando o sentido `σ` uma vez por letra
  (`n` perguntas, cada uma sobre uma fórmula não maior que `f`).
* `★ o_sentido_constroi_o_nome`: com `σ = decideSAT`, se `f` usa só as `n` primeiras
  variáveis e é satisfazível, `oNome decideSAT n f` satisfaz `f`.
* `o_sentido_e_o_nome_se_equivalem`: nessas fórmulas, o bit do sentido vale `true` se e
  somente se o Nome construído é testemunha.

O que NÃO está aqui: máquina que compute `decideSAT`, nem cota de passos. O teorema diz que
quem tem o sentido tem o Nome com `n` perguntas; diz também, lido ao contrário, que o
sentido não é mais barato que o Nome. `AFronteira` segue `[OPEN]`.
-/

set_option autoImplicit false

namespace TGLExt.OSentidoConstroiONome

open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

/-- Uma cláusula depois de lida a primeira letra: caem os literais da variável 0 e as
demais variáveis descem um posto. -/
def fixaC : List (ℕ × Bool) → List (ℕ × Bool)
  | [] => []
  | (0, _) :: C => fixaC C
  | (k + 1, s) :: C => (k, s) :: fixaC C

/-- A fórmula depois de lida a primeira letra como `b`: saem as cláusulas que `b` já
cumpre; as outras perdem os literais da variável 0. -/
def fixa (b : Bool) : List (List (ℕ × Bool)) → List (List (ℕ × Bool))
  | [] => []
  | C :: f =>
      if (C.any fun p => p.1 == 0 && p.2 == b) = true then fixa b f
      else fixaC C :: fixa b f

theorem clausula_fixada (b : Bool) (bs : List Bool) :
    ∀ C : List (ℕ × Bool), (C.any fun p => p.1 == 0 && p.2 == b) = false →
      (C.any fun p => ((b :: bs)[p.1]? == some p.2)) =
        ((fixaC C).any fun p => (bs[p.1]? == some p.2))
  | [], _ => by simp [fixaC]
  | (0, s) :: C, h => by
      have h' : (s == b) = false ∧ (C.any fun p => p.1 == 0 && p.2 == b) = false := by
        simpa [List.any_cons, Bool.or_eq_false_iff] using h
      have ih := clausula_fixada b bs C h'.2
      have hsb : (b == s) = false := by
        have h1 := h'.1
        cases b <;> cases s <;> simp_all
      have e : fixaC ((0, s) :: C) = fixaC C := rfl
      rw [e, ← ih, List.any_cons]
      simp [hsb]
  | (k + 1, s) :: C, h => by
      have h' : (C.any fun p => p.1 == 0 && p.2 == b) = false := by
        simpa [List.any_cons, Bool.or_eq_false_iff] using h
      have ih := clausula_fixada b bs C h'
      have e : fixaC ((k + 1, s) :: C) = (k, s) :: fixaC C := rfl
      rw [e, List.any_cons, List.any_cons, ih]
      simp

/-- Ler `b :: bs` em `f` é ler `bs` na fórmula fixada. -/
theorem formula_fixada (b : Bool) (bs : List Bool) :
    ∀ f : List (List (ℕ × Bool)), verificaNaFita f (b :: bs) = verificaNaFita (fixa b f) bs
  | [] => by simp [verificaNaFita, fixa]
  | C :: f => by
      have ih := formula_fixada b bs f
      unfold verificaNaFita at ih ⊢
      by_cases hC : (C.any fun p => p.1 == 0 && p.2 == b) = true
      · have e : fixa b (C :: f) = fixa b f := by simp only [fixa, if_pos hC]
        have hs : (C.any fun p => ((b :: bs)[p.1]? == some p.2)) = true := by
          obtain ⟨p, hp, hpb⟩ := List.any_eq_true.mp hC
          refine List.any_eq_true.mpr ⟨p, hp, ?_⟩
          obtain ⟨k, s⟩ := p
          simp at hpb
          obtain ⟨h0, hb⟩ := hpb
          subst h0
          subst hb
          simp
        rw [e, List.all_cons, hs, Bool.true_and]
        exact ih
      · have hC' : (C.any fun p => p.1 == 0 && p.2 == b) = false := Bool.eq_false_iff.mpr hC
        have e : fixa b (C :: f) = fixaC C :: fixa b f := by simp only [fixa, if_neg hC]
        rw [e, List.all_cons, List.all_cons, clausula_fixada b bs C hC', ih]

theorem palavra_vazia_so_le_formula_vazia (f : List (List (ℕ × Bool)))
    (h : verificaNaFita f [] = true) : f = [] := by
  cases f with
  | nil => rfl
  | cons C f => simp [verificaNaFita] at h

/-- O sentido se reparte pela primeira letra. -/
theorem sentido_se_reparte (f : List (List (ℕ × Bool))) :
    satisfazivel f ↔ satisfazivel (fixa true f) ∨ satisfazivel (fixa false f) := by
  constructor
  · rintro ⟨bs, h⟩
    cases bs with
    | nil =>
        have hf := palavra_vazia_so_le_formula_vazia f h
        subst hf
        exact Or.inl ⟨[], by simp [fixa, verificaNaFita]⟩
    | cons b t =>
        rw [formula_fixada] at h
        cases b with
        | true => exact Or.inl ⟨t, h⟩
        | false => exact Or.inr ⟨t, h⟩
  · rintro (⟨bs, h⟩ | ⟨bs, h⟩)
    · exact ⟨true :: bs, by rw [formula_fixada]; exact h⟩
    · exact ⟨false :: bs, by rw [formula_fixada]; exact h⟩

theorem lim_fixaC (n : ℕ) :
    ∀ C : List (ℕ × Bool), (∀ p ∈ C, p.1 < n + 1) → ∀ q ∈ fixaC C, q.1 < n
  | [], _, q, hq => by simp [fixaC] at hq
  | (0, s) :: C, h, q, hq => by
      have hq' : q ∈ fixaC C := hq
      exact lim_fixaC n C (fun p hp => h p (List.mem_cons_of_mem _ hp)) q hq'
  | (k + 1, s) :: C, h, q, hq => by
      have hq' : q ∈ (k, s) :: fixaC C := hq
      rcases List.mem_cons.mp hq' with rfl | hq''
      · have h1 : k + 1 < n + 1 := h (k + 1, s) (by simp)
        exact Nat.lt_of_succ_lt_succ h1
      · exact lim_fixaC n C (fun p hp => h p (List.mem_cons_of_mem _ hp)) q hq''

/-- Lida uma letra, sobra uma variável a menos. -/
theorem lim_fixa (n : ℕ) (b : Bool) :
    ∀ f : List (List (ℕ × Bool)), (∀ C ∈ f, ∀ p ∈ C, p.1 < n + 1) →
      ∀ D ∈ fixa b f, ∀ q ∈ D, q.1 < n
  | [], _, D, hD => by simp [fixa] at hD
  | C :: f, h, D, hD => by
      have hf := lim_fixa n b f (fun C' hC' => h C' (List.mem_cons_of_mem _ hC'))
      by_cases hC : (C.any fun p => p.1 == 0 && p.2 == b) = true
      · have e : fixa b (C :: f) = fixa b f := by simp only [fixa, if_pos hC]
        rw [e] at hD
        exact hf D hD
      · have e : fixa b (C :: f) = fixaC C :: fixa b f := by simp only [fixa, if_neg hC]
        rw [e] at hD
        rcases List.mem_cons.mp hD with rfl | hD'
        · exact lim_fixaC n C (h C (by simp))
        · exact hf D hD'

theorem sem_variaveis_so_a_formula_vazia (f : List (List (ℕ × Bool)))
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < 0) (hs : satisfazivel f) : f = [] := by
  cases f with
  | nil => rfl
  | cons C f =>
      obtain ⟨bs, hb⟩ := hs
      cases C with
      | nil => simp [verificaNaFita] at hb
      | cons p C => exact absurd (hlim (p :: C) (by simp) p (by simp)) (Nat.not_lt_zero _)

/-- O Nome escrito pelo sentido: uma pergunta a `σ` por letra. -/
def oNome (σ : List (List (ℕ × Bool)) → Bool) : ℕ → List (List (ℕ × Bool)) → List Bool
  | 0, _ => []
  | n + 1, f => σ (fixa true f) :: oNome σ n (fixa (σ (fixa true f)) f)

/-- O Nome tem exatamente `n` letras: `n` perguntas ao sentido. -/
theorem o_nome_tem_n_letras (σ : List (List (ℕ × Bool)) → Bool) :
    ∀ (n : ℕ) (f : List (List (ℕ × Bool))), (oNome σ n f).length = n
  | 0, _ => rfl
  | n + 1, f => by
      show (oNome σ n (fixa (σ (fixa true f)) f)).length + 1 = n + 1
      rw [o_nome_tem_n_letras σ n]

/-- ★ O sentido constrói o Nome: numa fórmula satisfazível sobre as `n` primeiras
variáveis, a palavra escrita por `n` perguntas ao sentido é testemunha. -/
theorem o_sentido_constroi_o_nome :
    ∀ (n : ℕ) (f : List (List (ℕ × Bool))), (∀ C ∈ f, ∀ p ∈ C, p.1 < n) →
      decideSAT f = true → verificaNaFita f (oNome decideSAT n f) = true
  | 0, f, hlim, hsat => by
      have hs : satisfazivel f := by simpa [decideSAT] using hsat
      rw [sem_variaveis_so_a_formula_vazia f hlim hs]
      rfl
  | n + 1, f, hlim, hsat => by
      have hs : satisfazivel f := by simpa [decideSAT] using hsat
      have hrep := (sentido_se_reparte f).mp hs
      show verificaNaFita f
        (decideSAT (fixa true f) :: oNome decideSAT n (fixa (decideSAT (fixa true f)) f)) = true
      rw [formula_fixada]
      cases hb : decideSAT (fixa true f) with
      | true => exact o_sentido_constroi_o_nome n (fixa true f) (lim_fixa n true f hlim) hb
      | false =>
          have hnt : ¬ satisfazivel (fixa true f) := by simpa [decideSAT] using hb
          have hf : satisfazivel (fixa false f) := hrep.resolve_left hnt
          exact o_sentido_constroi_o_nome n (fixa false f) (lim_fixa n false f hlim)
            (by simpa [decideSAT] using hf)

/-- O bit do sentido e o Nome construído se equivalem. -/
theorem o_sentido_e_o_nome_se_equivalem (n : ℕ) (f : List (List (ℕ × Bool)))
    (hlim : ∀ C ∈ f, ∀ p ∈ C, p.1 < n) :
    decideSAT f = true ↔ verificaNaFita f (oNome decideSAT n f) = true := by
  constructor
  · exact o_sentido_constroi_o_nome n f hlim
  · intro h
    have hs : satisfazivel f := ⟨_, h⟩
    simpa [decideSAT] using hs

end TGLExt.OSentidoConstroiONome
