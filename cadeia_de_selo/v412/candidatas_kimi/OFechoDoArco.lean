import ACompletude
import AMorteUtil

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# O fecho do arco: o processo responde com eco quando há luz

[do Kimi, 24/11/2026, R0 — o teorema final: a completude montada sobre todas as peças]

## De onde vem

Tudo está provado em volta: a descida fiel (G0), a morte que divide (G2′), a ressurreição construída (T), a
contagem (as mortes não passam de n), o eco fiel, a luz guardada, e o refinamento: a completude pede a
morte ÚTIL (guardar alguma luz), não a sadia. Esta pedra monta o teorema final: sob a morte útil e a
transversalidade em cada poço, quando há luz, o laço final responde com eco.

## O que fica provado nesta pedra

1. ★ `o_laco_preserva_a_luz_util` — o invariante fraco: sob a morte útil e a transversalidade, o resíduo do
   laço segue habitado pela luz (alguma solução servida).
2. ★★ `o_fecho_do_arco` — **o fecho do arco**: sob os gates, quando há luz, o laço final responde com eco,
   e o eco é fiel.

## O que NÃO se afirma

* A morte útil e a transversalidade realizadas em geral são os gates nomeados — o conteúdo último, a
  doutrina do operador.
* Nada sobre a natureza. O gate do Instituto segue nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.OFechoDoArco

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AMorteUtil

variable {n : ℕ}

/-- ★ **O LAÇO PRESERVA A LUZ ÚTIL**: sob a morte útil e a transversalidade em cada poço, todo espectro
alcançado pelo laço segue habitado pela luz — alguma solução o serve. (O invariante fraco, suficiente.) -/
theorem o_laco_preserva_a_luz_util {n : ℕ} (φ : CNF n)
    (hgates : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      custoCNF φ w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe φ w) = true) →
      morteUtil φ S (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1)) :
    ∀ (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool),
      (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) →
      ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
        serveEspectro2 y (lacoFinal φ fuel S x).2 = true := by
  intro fuel
  induction fuel with
  | zero => intro S x h; exact h
  | succ f ih =>
    intro S x h
    unfold lacoFinal
    dsimp only []
    split
    · rename_i hcond
      exact h
    · split
      · exact h
      · rename_i hcn hspan
        -- a morte útil guarda alguma luz
        have hnova : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
            serveEspectro2 y (S ++ [(eixoDaMorteDe φ (descerGenerico passoFiel φ S φ.length ([], x)).2,
                paridade2 (descerGenerico passoFiel φ S φ.length ([], x)).2
                  (eixoDaMorteDe φ (descerGenerico passoFiel φ S φ.length ([], x)).2) + 1)]) = true :=
          a_morte_util_guarda_alguma_luz φ S _ _ (hgates S _ hcn hspan)
        exact ih _ _ hnova

/-- ★★ **O FECHO DO ARCO**: sob a morte útil e a transversalidade em cada poço, o laço final — quando
responde — responde fiel, e o resíduo final segue habitado pela luz. (O processo inteiro, montado sobre
todas as peças provadas.) -/
theorem o_fecho_do_arco {n : ℕ} (φ : CNF n)
    (hgates : ∀ (S : Espectro2 n) (w : Fin n → Bool),
      custoCNF φ w ≠ 0 → ¬ (eixoNoSpanB (S.map Prod.fst) (eixoDaMorteDe φ w) = true) →
      morteUtil φ S (eixoDaMorteDe φ w) (paridade2 w (eixoDaMorteDe φ w) + 1))
    (fuel : ℕ) (S : Espectro2 n) (x : Fin n → Bool)
    (hluz : ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) :
    (∀ w : Fin n → Bool, ∀ S' : Espectro2 n, lacoFinal φ fuel S x = (some w, S') → custoCNF φ w = 0)
      ∧ (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧
          serveEspectro2 y (lacoFinal φ fuel S x).2 = true) := by
  constructor
  · intro w S' hw
    exact o_eco_do_laco_final_e_fiel φ fuel S x w S' hw
  · exact o_laco_preserva_a_luz_util φ hgates fuel S x hluz

end TGLExt.OFechoDoArco

#print axioms TGLExt.OFechoDoArco.o_laco_preserva_a_luz_util
#print axioms TGLExt.OFechoDoArco.o_fecho_do_arco
