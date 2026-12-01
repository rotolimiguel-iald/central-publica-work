import OProcessoDaLuz

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# O passo fiel (o gate G0): o passo que só move dentro do resíduo, com a terminação e a preservação

[do Kimi, 23/11/2026, R0 — o G0 fechado: a descida fiel preserva o espectro e sempre estaciona]

## De onde vem

A parede medida (camada ii, parte 1) mostrou que o passo sem memória quebra o que já foi lido; a montagem
(camada iv) nomeou o gate G0: o poço tem de servir o espectro. A doutrina do operador: a descida é PINADA —
a leitura nunca desmente a leitura. Esta pedra escreve o passo fiel (só move dentro do resíduo) e prova os
dois lados do G0: a preservação (o passo e a descida nunca quebram o espectro) e a terminação (a descida
fiel sempre estaciona, pelo mesmo argumento das sombras novas — agora na forma genérica, para qualquer
passo que ou estaciona ou registra sombra nova da fórmula).

## O que fica provado nesta pedra

1. A descida genérica: `pinado_persiste_generico`, `descer_add_generico`, `descer_invariante_generico` e
   `a_descida_generica_estaciona` — a terminação de QUALQUER passo que ou estaciona ou registra sombra
   nova da fórmula.
2. `passoFiel_ou_estaciona_ou_cresce` — o passo fiel tem a propriedade da API.
3. `a_descida_fiel_estaciona` — a descida fiel sempre estaciona (a terminação instanciada).
4. ★ `o_passo_fiel_preserva` — **o gate G0 no passo**: o passo fiel nunca quebra o espectro (só move
   quando o ponto movido serve o espectro).
5. ★ `a_descida_fiel_preserva` e `o_poco_fiel_serve` — **o G0 no poço**: a descida fiel termina num poço
   que serve o espectro — a hipótese `hpoco` da montagem fica PROVADA para o passo fiel.

## O que NÃO se afirma

* Restam os gates G1 (a ressurreição fiel), G2 (a leitura divide) e V-vem (quando há luz, o eco vem), e o
  transporte T na fita. O gate do Instituto segue de pé e nomeado.
* Nada sobre a natureza.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.OPassoFiel

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz

variable {n : ℕ}

/-! ## A descida genérica (a terminação para qualquer passo com a propriedade da API) -/

/-- [DEF] A descida genérica com combustível. -/
def descerGenerico {n : ℕ}
    (passo2 : CNF n → Espectro2 n → List (List (Fin n)) → (Fin n → Bool) → EstadoDescida n)
    (φ : CNF n) (S : Espectro2 n) : ℕ → EstadoDescida n → EstadoDescida n
  | 0, st => st
  | k + 1, st => passo2 φ S (descerGenerico passo2 φ S k st).1 (descerGenerico passo2 φ S k st).2

/-- A pinagem persiste, na forma genérica. -/
theorem pinado_persiste_generico {n : ℕ}
    (passo2 : CNF n → Espectro2 n → List (List (Fin n)) → (Fin n → Bool) → EstadoDescida n)
    (φ : CNF n) (S : Espectro2 n) (st : EstadoDescida n)
    (hp : passo2 φ S st.1 st.2 = st) :
    ∀ k : ℕ, descerGenerico passo2 φ S k st = st := by
  intro k
  induction k with
  | zero => rfl
  | succ k ih =>
    show passo2 φ S (descerGenerico passo2 φ S k st).1 (descerGenerico passo2 φ S k st).2 = st
    rw [ih]
    exact hp

/-- A iteração compõe, na forma genérica. -/
theorem descer_add_generico {n : ℕ}
    (passo2 : CNF n → Espectro2 n → List (List (Fin n)) → (Fin n → Bool) → EstadoDescida n)
    (φ : CNF n) (S : Espectro2 n) (a b : ℕ) (st : EstadoDescida n) :
    descerGenerico passo2 φ S (b + a) st = descerGenerico passo2 φ S a (descerGenerico passo2 φ S b st) := by
  induction a with
  | zero => rfl
  | succ k ih =>
    rw [Nat.add_succ]
    have e1 : descerGenerico passo2 φ S (b + k + 1) st
        = passo2 φ S (descerGenerico passo2 φ S (b + k) st).1
            (descerGenerico passo2 φ S (b + k) st).2 := rfl
    have e2 : descerGenerico passo2 φ S (k + 1) (descerGenerico passo2 φ S b st)
        = passo2 φ S (descerGenerico passo2 φ S k (descerGenerico passo2 φ S b st)).1
            (descerGenerico passo2 φ S k (descerGenerico passo2 φ S b st)).2 := rfl
    rw [e1, e2, ih]

/-- O invariante do laço, na forma genérica. -/
theorem descer_invariante_generico {n : ℕ}
    (passo2 : CNF n → Espectro2 n → List (List (Fin n)) → (Fin n → Bool) → EstadoDescida n)
    (φ : CNF n) (S : Espectro2 n)
    (hAPI : ∀ (leu : List (List (Fin n))) (x : Fin n → Bool),
      passo2 φ S leu x = (leu, x) ∨
        ∃ (l : Literal n) (C' : Clausula n), (l :: C') ∈ φ ∧ sombraDe (l :: C') ∉ leu ∧
          ∃ y : Fin n → Bool, passo2 φ S leu x = (sombraDe (l :: C') :: leu, y)) :
    ∀ (k : ℕ) (leu : List (List (Fin n))) (x : Fin n → Bool),
      leu.Nodup → leu ⊆ φ.map sombraDe →
      (descerGenerico passo2 φ S k (leu, x)).1.Nodup
        ∧ (descerGenerico passo2 φ S k (leu, x)).1 ⊆ φ.map sombraDe
        ∧ ((∃ j : ℕ, j ≤ k ∧
              passo2 φ S (descerGenerico passo2 φ S j (leu, x)).1 (descerGenerico passo2 φ S j (leu, x)).2
                = descerGenerico passo2 φ S j (leu, x))
            ∨ (descerGenerico passo2 φ S k (leu, x)).1.length = leu.length + k) := by
  intro k
  induction k with
  | zero => intro leu x hnd hsub; exact ⟨hnd, hsub, Or.inr rfl⟩
  | succ k ih =>
    intro leu x hnd hsub
    obtain ⟨hnd0, hsub0, hcas0⟩ := ih leu x hnd hsub
    cases hAPI (descerGenerico passo2 φ S k (leu, x)).1 (descerGenerico passo2 φ S k (leu, x)).2 with
    | inl hpark =>
      have hid : descerGenerico passo2 φ S (k + 1) (leu, x) = descerGenerico passo2 φ S k (leu, x) :=
        hpark
      refine ⟨?_, ?_, Or.inl ⟨k, Nat.le_succ k, hpark⟩⟩
      · rw [hid]; exact hnd0
      · rw [hid]; exact hsub0
    | inr hmove =>
      obtain ⟨l, C', hmem, hfresh, y, hpasso⟩ := hmove
      have hnd1 : (sombraDe (l :: C') :: (descerGenerico passo2 φ S k (leu, x)).1).Nodup :=
        List.nodup_cons.mpr ⟨hfresh, hnd0⟩
      have hsub1 : (sombraDe (l :: C') :: (descerGenerico passo2 φ S k (leu, x)).1) ⊆ φ.map sombraDe := by
        intro s hs
        rw [List.mem_cons] at hs
        cases hs with
        | inl heq => rw [heq]; exact List.mem_map_of_mem hmem
        | inr hs' => exact hsub0 hs'
      have hid : descerGenerico passo2 φ S (k + 1) (leu, x)
          = (sombraDe (l :: C') :: (descerGenerico passo2 φ S k (leu, x)).1, y) := hpasso
      refine ⟨?_, ?_, ?_⟩
      · rw [hid]; exact hnd1
      · rw [hid]; exact hsub1
      · cases hcas0 with
        | inl hparked =>
          obtain ⟨j, hj, hp⟩ := hparked
          exact Or.inl ⟨j, by omega, hp⟩
        | inr hlen0 =>
          right
          rw [hid, List.length_cons, hlen0]
          omega

/-- ★ A terminação genérica: qualquer passo que ou estaciona ou registra sombra nova da fórmula termina
pinado em no máximo `|φ|` passos. -/
theorem a_descida_generica_estaciona {n : ℕ}
    (passo2 : CNF n → Espectro2 n → List (List (Fin n)) → (Fin n → Bool) → EstadoDescida n)
    (φ : CNF n) (S : Espectro2 n)
    (hAPI : ∀ (leu : List (List (Fin n))) (x : Fin n → Bool),
      passo2 φ S leu x = (leu, x) ∨
        ∃ (l : Literal n) (C' : Clausula n), (l :: C') ∈ φ ∧ sombraDe (l :: C') ∉ leu ∧
          ∃ y : Fin n → Bool, passo2 φ S leu x = (sombraDe (l :: C') :: leu, y))
    (x : Fin n → Bool) :
    passo2 φ S (descerGenerico passo2 φ S φ.length ([], x)).1
        (descerGenerico passo2 φ S φ.length ([], x)).2
      = descerGenerico passo2 φ S φ.length ([], x) := by
  obtain ⟨hnd, hsub, hcas⟩ :=
    descer_invariante_generico passo2 φ S hAPI φ.length [] x List.nodup_nil (List.nil_subset _)
  cases hcas with
  | inl hparked =>
    obtain ⟨j, hj, hp⟩ := hparked
    have hcom : φ.length = j + (φ.length - j) := (Nat.add_sub_of_le hj).symm
    have hid : descerGenerico passo2 φ S φ.length ([], x) = descerGenerico passo2 φ S j ([], x) := by
      rw [hcom, descer_add_generico, pinado_persiste_generico passo2 φ S _ hp (φ.length - j)]
    rw [hid]
    exact hp
  | inr hlen =>
    have hlen0 : (descerGenerico passo2 φ S φ.length ([], x)).1.length = φ.length := by
      simp at hlen
      omega
    cases hAPI (descerGenerico passo2 φ S φ.length ([], x)).1
        (descerGenerico passo2 φ S φ.length ([], x)).2 with
    | inl hp => exact hp
    | inr hmove =>
      obtain ⟨l, C', hmem, hfresh, y, hpasso⟩ := hmove
      have hsombra : sombraDe (l :: C') ∈ φ.map sombraDe := List.mem_map_of_mem hmem
      have htudo : φ.map sombraDe ⊆ (descerGenerico passo2 φ S φ.length ([], x)).1 := by
        intro s hs
        by_contra hfora
        have hnd' : ((descerGenerico passo2 φ S φ.length ([], x)).1 ++ [s]).Nodup := by
          rw [List.nodup_append]
          refine ⟨hnd, List.nodup_singleton _, ?_⟩
          intro sombra2 hs1 sombra3 hmem2
          rw [List.mem_singleton] at hmem2
          subst hmem2
          intro hcontra
          subst hcontra
          exact hfora hs1
        have hsub' : (descerGenerico passo2 φ S φ.length ([], x)).1 ++ [s] ⊆ φ.map sombraDe := by
          intro s2 hs2
          rw [List.mem_append] at hs2
          cases hs2 with
          | inl h1 => exact hsub h1
          | inr h2 =>
            rw [List.mem_singleton] at h2
            rw [h2]
            exact hs
        have hcompr := List.Subperm.length_le (List.Nodup.subperm hnd' hsub')
        rw [List.length_append, List.length_singleton, List.length_map, hlen0] at hcompr
        omega
      exact absurd (htudo hsombra) hfresh

/-! ## O passo fiel -/

/-- [DEF] O passo fiel: só move dentro do resíduo — estaciona na paz, na sombra já lida, ou quando o
movimento quebraria o espectro. (A descida pinada: a leitura nunca desmente a leitura.) -/
def passoFiel {n : ℕ} (φ : CNF n) (S : Espectro2 n) (leu : List (List (Fin n))) (x : Fin n → Bool) :
    EstadoDescida n :=
  match primeiraSemPar φ x with
  | none => (leu, x)
  | some [] => (leu, x)
  | some (l :: C') =>
    if sombraDe (l :: C') ∈ leu then (leu, x)
    else if serveEspectro2 (virar l.var x) S then (sombraDe (l :: C') :: leu, virar l.var x)
    else (leu, x)

/-- A análise do passo fiel: ou estaciona, ou registra a sombra nova e move dentro do resíduo. -/
theorem passoFiel_ou_estaciona_ou_cresce {n : ℕ} (φ : CNF n) (S : Espectro2 n)
    (leu : List (List (Fin n))) (x : Fin n → Bool) :
    passoFiel φ S leu x = (leu, x) ∨
      ∃ (l : Literal n) (C' : Clausula n), (l :: C') ∈ φ ∧ sombraDe (l :: C') ∉ leu ∧
        ∃ y : Fin n → Bool, passoFiel φ S leu x = (sombraDe (l :: C') :: leu, y) := by
  cases h : primeiraSemPar φ x with
  | none => exact Or.inl (by simp [passoFiel, h])
  | some C =>
    cases C with
    | nil => exact Or.inl (by simp [passoFiel, h])
    | cons l C' =>
      by_cases hs : sombraDe (l :: C') ∈ leu
      · exact Or.inl (by simp [passoFiel, h, hs])
      · by_cases hf : serveEspectro2 (virar l.var x) S = true
        · exact Or.inr ⟨l, C', List.mem_of_find?_eq_some h, hs, virar l.var x,
            by simp [passoFiel, h, hs, hf]⟩
        · exact Or.inl (by simp [passoFiel, h, hs, hf])

/-- ★ A descida fiel sempre estaciona: a terminação instanciada no passo fiel. -/
theorem a_descida_fiel_estaciona {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool) :
    passoFiel φ S (descerGenerico passoFiel φ S φ.length ([], x)).1
        (descerGenerico passoFiel φ S φ.length ([], x)).2
      = descerGenerico passoFiel φ S φ.length ([], x) :=
  a_descida_generica_estaciona passoFiel φ S (passoFiel_ou_estaciona_ou_cresce φ S) x

/-- ★ **O GATE G0 NO PASSO**: o passo fiel nunca quebra o espectro — quem serve o espectro continua
servindo depois do passo. (A descida pinada: só se move dentro do resíduo.) -/
theorem o_passo_fiel_preserva {n : ℕ} (φ : CNF n) (S : Espectro2 n) (leu : List (List (Fin n)))
    (x : Fin n → Bool) (hx : serveEspectro2 x S = true) :
    serveEspectro2 (passoFiel φ S leu x).2 S = true := by
  cases h : primeiraSemPar φ x with
  | none => simpa [passoFiel, h] using hx
  | some C =>
    cases C with
    | nil => simpa [passoFiel, h] using hx
    | cons l C' =>
      by_cases hs : sombraDe (l :: C') ∈ leu
      · simpa [passoFiel, h, hs] using hx
      · by_cases hf : serveEspectro2 (virar l.var x) S = true
        · simpa [passoFiel, h, hs, hf] using hf
        · simpa [passoFiel, h, hs, hf] using hx

/-- ★ A descida fiel preserva o espectro: começando de um ponto que serve, todo ponto da descida serve. -/
theorem a_descida_fiel_preserva {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hx : serveEspectro2 x S = true) :
    ∀ k : ℕ, serveEspectro2 (descerGenerico passoFiel φ S k ([], x)).2 S = true := by
  intro k
  induction k with
  | zero => exact hx
  | succ k ih =>
    show serveEspectro2 (passoFiel φ S (descerGenerico passoFiel φ S k ([], x)).1
        (descerGenerico passoFiel φ S k ([], x)).2).2 S = true
    exact o_passo_fiel_preserva φ S _ _ ih

/-- ★★ **O POÇO FIEL SERVE O ESPECTRO** — o G0 fechado: a descida fiel termina num poço que serve o
espectro. (A hipótese `hpoco` da montagem, provada para o passo fiel.) -/
theorem o_poco_fiel_serve {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hx : serveEspectro2 x S = true) :
    serveEspectro2 (descerGenerico passoFiel φ S φ.length ([], x)).2 S = true :=
  a_descida_fiel_preserva φ S x hx φ.length

end TGLExt.OPassoFiel

#print axioms TGLExt.OPassoFiel.a_descida_generica_estaciona
#print axioms TGLExt.OPassoFiel.o_passo_fiel_preserva
#print axioms TGLExt.OPassoFiel.o_poco_fiel_serve
