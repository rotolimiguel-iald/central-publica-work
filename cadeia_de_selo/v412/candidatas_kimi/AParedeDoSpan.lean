import ARessurreicao

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A parede do span (a medida do G2): o eixo ingênuo pode estar no span sem estar na lista

[do Kimi, 23/11/2026, R0 — a medida que refina o gate G2: a sombra certa é o span, não a lista]

## De onde vem

O gate G2 (a leitura divide: o eixo da morte toma os dois valores dentro do resíduo) é o conteúdo profundo
que resta. Antes de prová-lo, a casa mede: o eixo concreto da morte (a máscara da primeira cláusula sem
par) divide sempre? A resposta medida: NÃO — o eixo pode estar no **span** dos eixos já lidos sem estar na
lista deles, e aí a leitura é redundante: não divide. A parede força a forma certa do G2 e do silêncio do
processo: a checagem é a pertença ao **span**, não à lista.

## O que fica provado nesta pedra

1. `xorComb` e `eixoNoSpan` — o span dos eixos por xor (a combinação linear do cubo).
2. ★ `a_parede_do_eixo_no_span` — por `decide`, num contraexemplo de duas variáveis: com o espectro
   `[x₀ ↦ 1, x₁ ↦ 0]`, o eixo `{x₀, x₁}` está no span (é o xor dos dois) sem estar na lista, e dentro do
   resíduo a paridade nele é constante — **a leitura não divide**.
3. ★ `o_eixo_no_span_nao_esta_na_lista` — o mesmo eixo não está na lista dos eixos lidos: a checagem do
   processo por pertença à lista é insuficiente.
4. A forma refinada, nomeada: **G2′** — a morte lê um eixo TRANSVERSAL (fora do span do espectro), e o
   silêncio do processo checa o span. O lema que falta: o eixo transversal divide o resíduo (a dualidade —
   o conteúdo de álgebra linear da camada seguinte).

## O que NÃO se afirma

* Parede medida, não falsificação: o que falha é a checagem pela lista; a forma do gate se refina.
* Nada sobre a natureza. O gate do Instituto segue de pé e nomeado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AparedeDoSpan

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao

variable {n : ℕ}

/-! ## O span dos eixos -/

/-- [DEF] A combinação por xor de uma lista de eixos (a soma GF(2) da sub-lista). -/
def xorComb {n : ℕ} (l : List (Fin n → Bool)) : Fin n → Bool := l.foldl xorPonto (fun _ => false)

/-- [DEF] O eixo no span do espectro: é combinação por xor de uma sub-lista dos eixos lidos. -/
def eixoNoSpan {n : ℕ} (axes : List (Fin n → Bool)) (a : Fin n → Bool) : Prop :=
  ∃ sub : List (Fin n → Bool), sub ⊆ axes ∧ xorComb sub = a

/-! ## O contraexemplo medido -/

/-- O eixo da variável 0. -/
def eixo0 : Fin 2 → Bool := fun i => if i = 0 then true else false

/-- O eixo da variável 1. -/
def eixo1 : Fin 2 → Bool := fun i => if i = 0 then false else true

/-- O eixo das duas variáveis — o xor dos dois. -/
def eixo01 : Fin 2 → Bool := fun _ => true

/-- O espectro do contraexemplo: `x₀ ↦ 1`, `x₁ ↦ 0` — o resíduo é o ponto único (verdadeiro, falso). -/
def S2 : Espectro2 2 := [(eixo0, 1), (eixo1, 0)]

/-- ★ **A PAREDE DO EIXO NO SPAN**: dentro do resíduo de `S2`, a paridade no eixo `{x₀, x₁}` é constante
`1` — a leitura do eixo novo NÃO divide: o gate G2 na forma ingênua é falso para o eixo concreto da
morte. (Medido por `decide`.) -/
theorem a_parede_do_eixo_no_span :
    ∀ x : Fin 2 → Bool, serveEspectro2 x S2 = true → paridade2 x eixo01 = 1 := by
  decide

/-- O eixo das duas variáveis está no span dos dois eixos unitários: `eixo01 = eixo0 ⊞ eixo1`. (Auxiliar
da parede.) -/
theorem o_eixo01_esta_no_span : eixoNoSpan [eixo0, eixo1] eixo01 := by
  refine ⟨[eixo0, eixo1], ?_, ?_⟩
  · intro s hs; exact hs
  · ext i
    fin_cases i <;> decide

/-- ★ **A CHECAGEM PELA LISTA É INSUFICIENTE**: o eixo no span NÃO está na lista dos eixos lidos — o
silêncio do processo, checando a lista, deixaria a morte redundante passar. (Medido por `decide`.) -/
theorem o_eixo_no_span_nao_esta_na_lista : eixo01 ∉ [eixo0, eixo1] := by
  decide

/-! ## A forma refinada do gate -/

/-- [DEF] **G2′ (a leitura divide, refinada pela parede)**: a morte lê um eixo transversal — fora do span
do espectro acumulado. E o silêncio do processo checa o SPAN, não a lista. O lema que a camada seguinte
ataca: o eixo fora do span toma os dois valores dentro do resíduo (a dualidade — a aniquilação do núcleo
é o span das linhas). -/
def gateG2linha {n : ℕ} (eixoDaMorte : CNF n → (Fin n → Bool) → (Fin n → Bool)) : Prop :=
  ∀ (φ : CNF n) (S : Espectro2 n) (w : Fin n → Bool),
    serveEspectro2 w S = true → ¬ eixoNoSpan (S.map Prod.fst) (eixoDaMorte φ w)

end TGLExt.AparedeDoSpan

#print axioms TGLExt.AparedeDoSpan.a_parede_do_eixo_no_span
#print axioms TGLExt.AparedeDoSpan.o_eixo01_esta_no_span
#print axioms TGLExt.AparedeDoSpan.o_eixo_no_span_nao_esta_na_lista
