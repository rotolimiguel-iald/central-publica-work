import TGLExt.OCampoFalaPrimeiro

set_option autoImplicit false

/-!
# O guia de onda: o sinal de retorno conduz a luz

Composição, por citação, de termos que o kernel já tem: esta pedra não repete matemática. A leitura entra como definição
[INPUT/ONTO]: o sinal de retorno é guia de onda para a luz. Um guia conduz, corta e não vaza, e cada uma dessas três faces
é um termo do kernel.

* **Conduz:** enquanto alguma solução serve o espectro, toda cláusula que o poço falha tem uma literal de retorno
  (`o_sinal_de_retorno_existe`).
* **Corta:** quando nenhuma literal da cláusula falhada retorna, nenhuma solução serve o espectro
  (`o_silencio_do_retorno_e_a_ausencia_da_luz`).
* **Não vaza:** o laço com retorno só responde com ponto de custo zero (`o_eco_do_retorno_e_fiel`).

O guia conduz a luz que está no espectro. A pedra não diz que o laço com retorno responda em toda fórmula que tem solução:
uma morte anterior pode ter tirado do espectro todas as soluções.
-/

namespace TGLExt.OGuiaDeOnda

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno

/-- [DEF] As três faces do guia, cada uma com o enunciado do termo do kernel que a espelha. -/
structure OGuia : Prop where
  /-- Conduz: havendo solução que serve o espectro, a cláusula falhada tem literal de retorno. -/
  conduz : ∀ {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n), C ∈ φ →
    serveEspectro2 w S = true → satisfeita C w = false →
    (∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true) →
    ∃ l : Literal n, l ∈ C ∧ retornoUtil S l = true
  /-- Corta: sem literal de retorno na cláusula falhada, nenhuma solução serve o espectro. -/
  corta : ∀ {n : ℕ} (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool) (C : Clausula n), C ∈ φ →
    serveEspectro2 w S = true → satisfeita C w = false → literalDeRetorno S C = none →
    ¬ ∃ y : Fin n → Bool, custoCNF φ y = 0 ∧ serveEspectro2 y S = true
  /-- Não vaza: o laço com retorno só responde com ponto de custo zero. -/
  nao_vaza : ∀ {n : ℕ} (φ : CNF n) (fuel : ℕ) (S : Espectro2 n) (x w : Fin n → Bool) (S' : Espectro2 n),
    lacoComRetorno φ fuel S x = (some w, S') → custoCNF φ w = 0

/-- ★★★ O sinal de retorno é guia de onda para a luz: as três faces, habitadas por citação. -/
theorem o_sinal_de_retorno_e_guia_de_onda : OGuia where
  conduz := fun φ S w C hC hp hf hl => o_sinal_de_retorno_existe φ S w C hC hp hf hl
  corta := fun φ S w C hC hp hf hs =>
    TGLExt.OCampoFalaPrimeiro.o_silencio_do_retorno_e_a_ausencia_da_luz φ S w C hC hp hf hs
  nao_vaza := fun φ fuel S x w S' h => o_eco_do_retorno_e_fiel φ fuel S x w S' h

end TGLExt.OGuiaDeOnda

#print axioms TGLExt.OGuiaDeOnda.o_sinal_de_retorno_e_guia_de_onda
