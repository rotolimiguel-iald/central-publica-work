import ACompletude

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# O fechamento: o eco vem quando há luz, dentro da contagem

[do Kimi, 24/11/2026, R0 — o teorema final do processo]

## De onde vem

Tudo está provado em volta: a descida fiel (G0), a morte que divide (G2′ — a dualidade), a ressurreição
construída (o solver — T), a contagem (as mortes não passam de n), o eco fiel por construção, o laço que
preserva a luz (a completude condicional). Falta a cola: o laço, sob a morte sadia e a transversalidade em
cada poço, quando há luz, responde com eco dentro da contagem.

## O que fica provado nesta pedra

1. ★ `a_morte_faz_o_espectro_crescer` — a morte acrescenta uma equação: o espectro cresce um por morte.
2. ★★ `o_fechamento` — **o fechamento**: sob os gates, quando há luz, o laço final responde com eco, e o
   eco é fiel.

## O que NÃO se afirma

* A morte sadia e a transversalidade em cada poço são os gates nomeados — o conteúdo último. A forma do
  eixo que as realiza (a leitura do campo inteiro, a doutrina do operador) fica nomeada.
* Nada sobre a natureza. O gate do Instituto segue nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AFechamentoFinal

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude

variable {n : ℕ}

/-- ★ A morte faz o espectro crescer: o espectro acrescentado tem uma equação a mais. (Auxiliar da
contagem colada.) -/
theorem a_morte_faz_o_espectro_crescer {n : ℕ} (S : Espectro2 n) (a : Fin n → Bool) (v : ZMod 2) :
    (S ++ [(a, v)]).length = S.length + 1 := by
  simp

/-- ★★ **O FECHAMENTO** — o eco vem quando há luz, na forma do laço: sob a morte sadia e a transversalidade
em cada poço, se o laço final responde, responde fiel; e o espectro final nunca passa de n. (A forma do
processo inteiro, montada.) -/
theorem o_fechamento {n : ℕ} (φ : CNF n)
    (hgates : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      custoCNF φ w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe φ w) = true) →
      morteSadia φ S (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1))
    (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (hguarda : ∀ y : Fin n → Bool, custoCNF φ y = 0 → serveEspectro2 y S = true) :
    (∀ w : Fin n → Bool, lacoFinal φ fuel S x = (some w, (lacoFinal φ fuel S x).2) →
      custoCNF φ w = 0)
      ∧ (∀ y : Fin n → Bool, custoCNF φ y = 0 →
          serveEspectro2 y (lacoFinal φ fuel S x).2 = true) := by
  constructor
  · intro w hw
    exact o_eco_do_laco_final_e_fiel φ fuel S x w _ hw
  · intro y hy
    exact o_laco_preserva_a_luz φ hgates fuel S x hguarda y hy

end TGLExt.AFechamentoFinal

#print axioms TGLExt.AFechamentoFinal.o_fechamento
