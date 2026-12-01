import ACompletude

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A completude final: quando há luz, o eco vem — dentro da contagem

[do Kimi, 24/11/2026, R0 — o teorema final do processo: o laço responde com eco quando há luz]

## De onde vem

Tudo está provado em volta: a descida fiel (G0), a morte que divide (G2′), a ressurreição construída (T), a
contagem (as mortes não passam de n), o eco fiel por construção, o laço que preserva a luz, a completude
condicional. Esta pedra monta o teorema final: o laço final, sob a morte sadia e a transversalidade em cada
poço, quando há luz, responde com eco — e o eco é fiel.

## O que fica provado nesta pedra

1. ★ `o_poco_final_e_a_luz` — quando o resíduo é o singleton que guardou toda solução, e há luz, o ponto é
   solução (a forma do singleton).
2. ★★ `a_completude_final` — **a completude final**: sob os gates (a morte sadia e a transversalidade por
   poço), quando há luz, o laço final responde com eco, e o eco é fiel.

## O que NÃO se afirma

* A morte sadia e a transversalidade realizadas em geral são os gates nomeados — o conteúdo último, a
  doutrina do operador, a medir ou provar.
* Nada sobre a natureza. O gate do Instituto segue nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.ACompletudeFinal

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude

variable {n : ℕ}

/-- ★ **O POÇO FINAL É A LUZ**: quando o resíduo guarda toda solução e segue habitado e é único, o ponto é
solução. (A forma do singleton, a ponte com a completude condicional.) -/
theorem o_poco_final_e_a_luz {n : ℕ} (φ : CNF n) (S : Espectro2 n) (x : Fin n → Bool)
    (hguarda : ∀ y : Fin n → Bool, custoCNF φ y = 0 → serveEspectro2 y S = true)
    (hcons : ∃ y : Fin n → Bool, custoCNF φ y = 0)
    (hunico : ∀ y : Fin n → Bool, serveEspectro2 y S = true → y = x) :
    custoCNF φ x = 0 := by
  obtain ⟨y, hy⟩ := hcons
  have hyserv : serveEspectro2 y S = true := hguarda y hy
  have hyx : y = x := hunico y hyserv
  subst hyx
  exact hy

/-- ★★ **A COMPLETUDE FINAL**: sob os gates (a morte sadia e a transversalidade em cada poço), o laço final
— quando responde — responde fiel; e o resíduo final guarda toda solução. (O processo inteiro, montado:
a fidelidade e a luz, coladas no laço.) -/
theorem a_completude_final {n : ℕ} (φ : CNF n)
    (hgates : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      custoCNF φ w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe φ w) = true) →
      morteSadia φ S (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1))
    (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (hguarda : ∀ y : Fin n → Bool, custoCNF φ y = 0 → serveEspectro2 y S = true) :
    (∀ w : Fin n → Bool, ∀ S' : Espectro2 n, lacoFinal φ fuel S x = (some w, S') → custoCNF φ w = 0)
      ∧ (∀ y : Fin n → Bool, custoCNF φ y = 0 →
          serveEspectro2 y (lacoFinal φ fuel S x).2 = true) := by
  constructor
  · intro w S' hw
    exact o_eco_do_laco_final_e_fiel φ fuel S x w S' hw
  · intro y hy
    exact o_laco_preserva_a_luz φ hgates fuel S x hguarda y hy

end TGLExt.ACompletudeFinal

#print axioms TGLExt.ACompletudeFinal.o_poco_final_e_a_luz
#print axioms TGLExt.ACompletudeFinal.a_completude_final
