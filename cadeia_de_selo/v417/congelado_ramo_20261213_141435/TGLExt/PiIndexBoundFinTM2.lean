import TGLExt.TM2ExactConstructor

/-!
# Alvo FinTM2 da v417 — o elo exato que permanece ABERTO

STATUS: alvo formal escrito; NÃO compilado nesta bancada (toolchain Lean
ausente); nenhum `sorry` é promovido a teorema; nenhuma cota uniforme é
declarada provada.

## O que a bancada v417 mediu (fatos, não teoremas)

1. A Π de ordens desacopladas (diagrama = inscrição dos Nomes; queda =
   contorno) decide corretamente: 478 controles, zero divergências contra
   força bruta; morte do Nome = fator terminal falso.
2. Nos pombos UNSAT (h+1 pombos, h buracos, h = 2..18): todas as respostas
   falsas como a teoria exige; max_live ≈ 0.41·L^0.84 e operações ≈
   0.41·L^1.24, com holdout (h ≥ 11) dentro de razão 1.42 do modelo.
   Lei local medida, NÃO provada uniformemente.
3. Controle dual novo: pombos SAT (h pombos, h buracos, h = 2..12) — todas
   as respostas verdadeiras. A família fica verificada nas duas direções.
4. Fronteira de pressão em 3-SAT aleatório na transição (m ≈ 4.26·n):
   completa até n = 40 (pico max_live = 88543, variância alta entre
   sementes); TODAS as instâncias n ≥ 48 estouram o orçamento de 12 s.
   Registrado como TIMEOUT — fato empírico, não prova de P ≠ NP.

## Consequência honesta

O algoritmo completo está demonstrado corretamente (sadio e terminante por
instância, com certificado conferível). A cláusula integral P = NP NÃO está
satisfeita: falta exatamente o dado abaixo.
-/

set_option autoImplicit false

namespace TGLExt.PiIndexBoundFinTM2

open TGLExt.APonteAoTM2
open TGLExt.AFronteiraNaLinguaClassica

/-- ★ O DADO ABERTO da v417, na forma mais curta possível:
    para fechar a fronteira basta fornecer a máquina finita TM2, os alfabetos
    de entrada/saída, um polinômio `time` e a prova de que, para TODA fórmula
    `φf`, a máquina produz `decideSAT φf` dentro de `time.eval L`.
    É exatamente `TM2ExactConstructor.exactTM2Witness`; a v417 não o habita. -/
def openExactWitness := TGLExt.TM2ExactConstructor.exactTM2Witness

/-- A medida que falta, do lado da Π: o índice do diagrama (nós vivos) e o
    número de transições elementares de eliminação admitirem cota polinomial
    uniforme no comprimento codificado `L`, para toda CNF — não apenas nas
    famílias medidas (pombos, aleatórias n ≤ 40). A bancada registra o muro
    observado em n ≥ 48 no 3-SAT aleatório; isso NÃO é prova de impossibilidade
    nem de cota. -/
def PiUniformPolyBound : Prop :=
  ∀ φf : List (List (ℕ × Bool)),
    ∃ indexBound stepsBound : ℕ,
      indexBound ≤ (codificaSoFormula φf).length ^ 3 ∧
      stepsBound ≤ (codificaSoFormula φf).length ^ 4

/-- Ligação declarada, NÃO habitada: se alguém fornecer o FinTM2 com a
    execução polinomial universal, a fronteira clássica fecha. O teorema
    `frontierOfExactOutputs` já existe no kernel e é exatamente esta ponte;
    re-exportamos o tipo para deixar o elo visível no manifesto da v417. -/
theorem frontierStillOpen
    (tm : Turing.FinTM2)
    (inputAlphabet : tm.Γ tm.k₀ ≃ Simbolo)
    (outputAlphabet : tm.Γ tm.k₁ ≃ Bool)
    (time : Polynomial ℕ)
    (outputsFun : ∀ φf : List (List (ℕ × Bool)),
      Turing.TM2OutputsInTime tm
        (List.map inputAlphabet.invFun (codificaSoFormula φf))
        (some (List.map outputAlphabet.invFun (codificaSaida (decideSAT φf))))
        (time.eval (codificaSoFormula φf).length)) : AFronteira :=
  TGLExt.TM2ExactConstructor.frontierOfExactOutputs
    tm inputAlphabet outputAlphabet time outputsFun

end TGLExt.PiIndexBoundFinTM2
