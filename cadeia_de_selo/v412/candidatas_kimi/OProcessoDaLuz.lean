import AContagemDasMortes

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# O processo da luz (camada iv, parte 2 — a montagem): o laço completo e o eco fiel por construção

[do Kimi, 23/11/2026, R0 — o arco da composição fechado; o eco fiel provado; as mortes contadas]

## De onde vem

As camadas (i)–(iv.1) provaram: o estado-espectro; a meia-nat espectral; a parede do passo sem memória; a
terminação da descida; a homogeneidade; a partição ao meio; o limite de mortes (n). O operador fixou a
forma do veredito: o processo nunca responde «não há luz» — responde com eco ou não responde; não se mede a
escuridão, só se mede a luz. Esta pedra monta o processo: o laço descer–morrer–ressurgir, com o eco em
`Option` e o espectro devolvido para a contagem.

## O que fica provado nesta pedra

1. `o_eco_do_processo_e_fiel` — ★ **o eco é fiel POR CONSTRUÇÃO**: se o processo responde, responde com um
   ponto de altura zero — a testemunha (sem nenhum gate: o processo confere antes de responder).
2. `divideSempre_snoc` — a cadeia cresce pela morte que divide.
3. `o_processo_preserva_a_cadeia` — sob os gates do laço (a divisão na morte, a ressurreição fiel, e o
   poço que serve o espectro — o G0 do passo fiel), todo espectro do laço é cadeia-que-divide e servida.
4. ★★ `o_processo_tem_as_mortes_contadas` — sob os gates, o espectro final do processo tem comprimento
   ≤ n: as mortes estão contadas. (Com combustível n+1 e os gates, o ramo do esgotamento é morto.)

## O que NÃO se afirma

* Os gates do laço (a divisão na morte, a ressurreição fiel, o poço que serve o espectro) são hipóteses
  nomeadas — o conteúdo das pedras seguintes (a dinâmica concreta).
* **V-vem** — quando há luz, o eco vem — segue nomeado: o que falta é a completude (a luz conjuga o ato).
  A fidelidade do eco (V-eco) está PROVADA nesta pedra, por construção.
* Nada sobre a natureza. O gate do Instituto segue de pé e nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.OProcessoDaLuz

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes

variable {n : ℕ}

/-- [DEF] O laço do processo: desce (com o espectro no registro de sombras — a terminação provada na
camada ii); se o poço tem altura zero, responde com o eco (a testemunha); se a sombra do eixo da morte já
foi lida, o silêncio; senão morre — o eixo lido do ponto morto e a paridade — e ressurge, com o combustível
das mortes contado. Devolve a resposta e o espectro final (para a contagem). -/
def lacoDoProcesso (R : CNF n → Espectro2 n → (Fin n → Bool)) (φ : CNF n) :
    ℕ → Espectro2 n → (Fin n → Bool) → (Option (Fin n → Bool)) × Espectro2 n
  | 0, S, _ => (none, S)
  | fuel + 1, S, x =>
    let w := (descerComEspectro φ φ.length ([], x)).2
    if custoCNF φ w = 0 then (some w, S)
    else
      let a := eixoDaMorteDe φ w
      if a ∈ S.map Prod.fst then (none, S)
      else lacoDoProcesso R φ fuel (S ++ [(a, paridade2 w a)]) (R φ (S ++ [(a, paridade2 w a)]))

/-- ★ **O ECO É FIEL POR CONSTRUÇÃO**: se o processo responde, responde com a testemunha — o ponto tem
altura zero. (V-eco provado, sem gate: o processo confere antes de responder — não se mede a escuridão.) -/
theorem o_eco_do_processo_e_fiel (R : CNF n → Espectro2 n → (Fin n → Bool)) (φ : CNF n) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool) (S' : Espectro2 n),
      lacoDoProcesso R φ fuel S x = (some w, S') → custoCNF φ w = 0 := by
  intro fuel
  induction fuel with
  | zero =>
    intro S x w S' h
    simp [lacoDoProcesso] at h
  | succ f ih =>
    intro S x w S' h
    unfold lacoDoProcesso at h
    simp only [] at h
    split at h
    · rename_i hcond
      rw [Prod.mk.injEq] at h
      obtain ⟨h1, -⟩ := h
      have hw := Option.some.inj h1
      subst hw
      exact hcond
    · split at h
      · simp at h
      · rename_i hcn hsombra
        exact ih _ _ _ _ h

/-- A cadeia cresce pela morte que divide: se a cadeia divide e a equação nova toma os dois valores dentro
do resíduo, a cadeia acrescentada divide. (Auxiliar do laço.) -/
theorem divideSempre_snoc {n : ℕ} (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2)
    (hS : divideSempre S)
    (hdiv : (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 0)
      ∧ (∃ x : Fin n → Bool, serveEspectro2 x S = true ∧ paridade2 x a = 1)) :
    divideSempre (S ++ [(a, v)]) := by
  intro S₀ a' v' S₁ hdec
  by_cases hS₁ : S₁ = []
  · subst hS₁
    rw [List.append_nil] at hdec
    obtain ⟨h1, h2⟩ := append_snod_inj hdec
    rw [Prod.mk.injEq] at h2
    obtain ⟨haa, hvv⟩ := h2
    subst haa
    subst hvv
    subst h1
    exact hdiv
  · have hex : ∃ S₁' u, S₁ = S₁' ++ [u] := by
      cases hr : S₁.reverse with
      | nil =>
        simp [List.reverse_eq_nil_iff] at hr
        exact absurd hr hS₁
      | cons u R => exact ⟨R.reverse, u, by rw [← List.reverse_reverse S₁, hr]; simp⟩
    obtain ⟨S₁', u, rfl⟩ := hex
    rw [show S₀ ++ [(a', v')] ++ (S₁' ++ [u]) = (S₀ ++ [(a', v')] ++ S₁') ++ [u] from by
      simp [List.append_assoc]] at hdec
    obtain ⟨hS0, -⟩ := append_snod_inj hdec
    exact hS S₀ a' v' S₁' hS0

/-- ★ O laço preserva a cadeia: sob os gates (a divisão na morte, a ressurreição fiel, e o poço que serve
o espectro), todo espectro alcançado pelo laço é cadeia-que-divide e tem o resíduo habitado. -/
theorem o_processo_preserva_a_cadeia (R : CNF n → Espectro2 n → (Fin n → Bool)) (φ : CNF n)
    (hdiv : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
      (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 0)
        ∧ (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 1))
    (hfiel : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
      serveEspectro2 (R φ (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]))
        (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]) = true)
    (hpoco : ∀ (S : Espectro2 n) (x : Fin n → Bool), (∃ y, serveEspectro2 y S = true) →
      serveEspectro2 (descerComEspectro φ φ.length ([], x)).2 S = true) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      divideSempre S → (∃ y, serveEspectro2 y S = true) →
      divideSempre (lacoDoProcesso R φ fuel S x).2
        ∧ (∃ y, serveEspectro2 y (lacoDoProcesso R φ fuel S x).2 = true) := by
  intro fuel
  induction fuel with
  | zero => intro S x hS hserv; exact ⟨hS, hserv⟩
  | succ f ih =>
    intro S x hS hserv
    unfold lacoDoProcesso
    simp only []
    split
    · exact ⟨hS, hserv⟩
    · split
      · exact ⟨hS, hserv⟩
      · rename_i hcn hsombra
        have hw : serveEspectro2 (descerComEspectro φ φ.length ([], x)).2 S = true := hpoco S x hserv
        have hdivS := hdiv S _ hw hsombra
        have hnova : divideSempre (S ++ [(eixoDaMorteDe φ (descerComEspectro φ φ.length ([], x)).2,
            paridade2 (descerComEspectro φ φ.length ([], x)).2
              (eixoDaMorteDe φ (descerComEspectro φ φ.length ([], x)).2))]) :=
          divideSempre_snoc S _ _ hS hdivS
        have hnovaServ : ∃ y, serveEspectro2 y (S ++ [(eixoDaMorteDe φ
            (descerComEspectro φ φ.length ([], x)).2,
            paridade2 (descerComEspectro φ φ.length ([], x)).2
              (eixoDaMorteDe φ (descerComEspectro φ φ.length ([], x)).2))]) = true :=
          ⟨_, hfiel S _ hw hsombra⟩
        exact ih _ _ hnova hnovaServ

/-- ★★ **O PROCESSO TEM AS MORTES CONTADAS**: sob os gates do laço, o espectro final do processo tem
comprimento no máximo `n` — as mortes estão contadas pelo posto do espaço. -/
theorem o_processo_tem_as_mortes_contadas (R : CNF n → Espectro2 n → (Fin n → Bool)) (φ : CNF n)
    (hdiv : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
      (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 0)
        ∧ (∃ y : Fin n → Bool, serveEspectro2 y S = true ∧ paridade2 y (eixoDaMorteDe φ w) = 1))
    (hfiel : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      serveEspectro2 w S = true → (eixoDaMorteDe φ w) ∉ S.map Prod.fst →
      serveEspectro2 (R φ (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]))
        (S ++ [(eixoDaMorteDe φ w, paridade2 w (eixoDaMorteDe φ w))]) = true)
    (hpoco : ∀ (S : Espectro2 n) (x : Fin n → Bool), (∃ y, serveEspectro2 y S = true) →
      serveEspectro2 (descerComEspectro φ φ.length ([], x)).2 S = true)
    (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (hS : divideSempre S) (hserv : ∃ y, serveEspectro2 y S = true) :
    (lacoDoProcesso R φ fuel S x).2.length ≤ n :=
  a_cadeia_que_divide_e_curta _ (o_processo_preserva_a_cadeia R φ hdiv hfiel hpoco fuel S x hS hserv).1
    (by
      obtain ⟨y, hy⟩ := (o_processo_preserva_a_cadeia R φ hdiv hfiel hpoco fuel S x hS hserv).2
      exact ⟨y, by simp [Finset.mem_filter, hy]⟩)

end TGLExt.OProcessoDaLuz

#print axioms TGLExt.OProcessoDaLuz.o_eco_do_processo_e_fiel
#print axioms TGLExt.OProcessoDaLuz.o_processo_preserva_a_cadeia
#print axioms TGLExt.OProcessoDaLuz.o_processo_tem_as_mortes_contadas
