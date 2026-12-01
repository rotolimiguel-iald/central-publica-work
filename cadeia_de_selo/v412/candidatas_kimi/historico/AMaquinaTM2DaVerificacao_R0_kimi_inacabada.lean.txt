import APonteAoTM2

set_option autoImplicit false
set_option maxHeartbeats 800000

/-!
# A máquina TM2 da verificação: o programa concreto, o custo medido por fase, e a simulação como alvo

[candidata do Kimi, 19/11/2026, R0; nome PROVISÓRIO — o nome é do operador; nada instalado; ainda não lida por
revisor]

## De onde vem

O operador aprovou em 19/11/2026 [INPUT] a proposta: «começar a construção da máquina TM2 da verificação — o
último alvo nomeado — começando por uma sonda que defina o esqueleto do programa e meça a forma do custo em
passos». Esta pedra é a sonda — e entrega mais que o esqueleto: o programa INTEIRO da máquina, a contabilidade
do custo fase a fase (linear no comprimento da entrada), a prova âncora de que a máquina roda no modelo padrão
(o caso da fórmula vazia, contado passo a passo pelo `EvalsToInTime` do Mathlib), e a redução do
`ObjetivoTM2Polinomial` da irmã `APonteAoTM2` a uma única sentença nomeada: a simulação completa.

## A planta da máquina

O alfabeto `Simbolo` tem oito letras: `tick` (o índice da variável em unário), `litT`/`litF` (o marcador do
literal com a polaridade), `fimC`/`fimF` (terminadores de cláusula e de fórmula), `sep` (a divisória entre a
fórmula e a testemunha), `um`/`zero` (os bits). Cinco pilhas (`PilhaK`): `entrada`, `saida`, `formula`,
`trabalho`, `deposito`. O estado `Estado` tem três registradores, e a disciplina deles é a higiene do programa:

* o CARREGADOR (`s.1`): um símbolo em trânsito entre pilhas; no `comparar`, o bit encontrado;
* a BANDEIRA (`s.2.1`): o bit de ramificação do momento; carrega a POLARIDADE do literal da leitura até a
  comparação; carrega o RESULTADO (verdadeiro é `um`) através das limpezas até a escrita;
* a ROTA (`s.2.2`): o segundo bit de ramificação; carrega o DESTINO através do `restaurar`; serve de
  registrador de laço nas caminhadas (`andarTicks`, `andarBits`, `esvaziarTicks`) e nas limpezas
  (`limparFormula`, `limparEntrada`) para que a bandeira sobreviva.

Os dezessete rótulos (cada invocação de rótulo é UM passo do modelo — o `step` do TM2 executa o corpo inteiro):

1. `preparar`: divide a entrada na divisória — a fórmula (com o `fimF`) vai à pilha `trabalho` (invertida), os
   bits ficam na `entrada`.
2. `reverter`: despeja `trabalho` em `formula` — a inversão da inversão devolve a ordem original.
3. `lerClausula`: no início de cláusula — `fimF` na `formula`: todas satisfeitas, bandeira verdadeira, limpar;
   `fimC` na `formula` (cláusula vazia): a fórmula morreu, bandeira falsa, limpar; senão: `lerLiteral`.
4. `lerLiteral`: desempilha o marcador; a bandeira recebe a polaridade (`litT` ↔ verdadeiro).
5. `andarTicks`: passa os ticks do literal da `formula` para o `trabalho` (a rota registra o laço).
6. `andarBits`: por cada tick no `trabalho`, move um bit da `entrada` para o `deposito`; `trabalho` vazio →
   `lerBitAtual`; `entrada` vazia antes (índice além da testemunha) → `esvaziarTicks`.
7. `lerBitAtual`: o carregador recebe o bit da posição (ou `none`, se a testemunha acabou exatamente ali).
8. `esvaziarTicks`: descarta os ticks que sobraram; ao fim, carregador `none` (o bit ausente) → `comparar`.
9. `comparar`: a bandeira recebe «o bit encontrado é o esperado pela polaridade»; ramifica.
10. `clausulaSatisfeita` / `proximoLiteral`: a rota recebe o destino pós-restauro.
11. `restaurar`: devolve os bits do `deposito` à `entrada`, na ordem original; ao fim, segue a rota.
12. `saltarResto`: a cláusula já tem o seu sim — descarta o resto até consumir o `fimC`, e à próxima cláusula.
13. `proximoLiteralCheck`: `fimC` na `formula` — a cláusula morreu sem sim: bandeira falsa, limpar; senão:
    `lerLiteral`.
14. `limparFormula` / `limparEntrada`: esvaziam as pilhas (a rota registra o laço; a bandeira — o resultado —
    atravessa intacta, porque o `haltList` do modelo exige todas as outras pilhas vazias).
15. `escrever`: empilha `um` ou `zero` na `saida` conforme a bandeira, repõe o estado inicial, para.

O que a planta assume (codificação bem-formada): cada cláusula termina em `fimC`, a fórmula em `fimF`, e só o
`sep` separa. Sob essa forma, o `proximoLiteralCheck` nunca vê `fimF`, e o `lerLiteral` só vê marcadores.

## O que fica provado

1. `o_comprimento_do_literal_codificado`, `o_comprimento_da_clausula_codificada`,
   `o_comprimento_da_formula_codificada`, `o_comprimento_da_entrada`: a metrologia da codificação — o
   comprimento da fórmula na fita é `S + #lit + m + 1` (ticks + literais + terminadores + o `fimF`).
2. ★ `a_forma_do_custo_e_polinomial`: a contabilidade por fase (`contaFases`) fica abaixo de `20·L + 5` —
   LINEAR no comprimento da entrada, logo polinomial de grau 1. (O ponto: com os índices em unário, cada tick
   da fórmula paga uma caminhada da máquina — a fórmula financia a própria travessia.)
3. ★ `a_maquina_roda_a_formula_vazia`: a prova âncora — a máquina concreta desta pedra, no modelo padrão do
   Mathlib, para na fórmula vazia com `um` na pilha de saída em 9 passos contados um a um.
4. ★ `o_objetivo_se_reduz_a_simulacao`: se a simulação completa (`ASimulacaoCompleta`) for provada, o
   `ObjetivoTM2Polinomial` está cumprido — com ESTA máquina, ESTA codificação e o polinômio `20X + 5`.

## O que NÃO se afirma

* `ASimulacaoCompleta` fica [OPEN], nomeada: para toda fórmula e testemunha na fita, a máquina para com o bit
  da `verificaNaFita` dentro da contabilidade. É a prova por invariantes dos dezessete rótulos — engenharia
  conhecida, trabalho real, nenhuma ideia nova. Se a planta tiver defeito de desenho, essa prova o expõe: com
  programa errado ela não compila. Até lá, o programa é o desenho declarado e a única corrida provada passo a
  passo é a da fórmula vazia.
* Nada sobre a Palavra de toda CNF plana (a questão do Instituto — as paredes de 18/11 ficam de pé). Esta pedra
  é sobre o LADO NP: conferir o certificado no modelo padrão, com custo medido.
* Nada sobre a natureza. O gate não se move; nada está instalado.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AMaquinaTM2DaVerificacao

open TGLExt.APonteAoTM2
open Turing.TM2.Stmt

/-- [DEF] O alfabeto da fita: oito letras. -/
inductive Simbolo where
  | tick | litT | litF | fimC | fimF | sep | um | zero
  deriving DecidableEq, Fintype

/-- [DEF] As cinco pilhas. -/
inductive PilhaK where
  | entrada | saida | formula | trabalho | deposito
  deriving DecidableEq, Fintype

/-- [DEF] Os dezessete rótulos do programa. -/
inductive Rotulo where
  | preparar | reverter | lerClausula | lerLiteral | andarTicks | andarBits | lerBitAtual | comparar
  | esvaziarTicks | restaurar | clausulaSatisfeita | proximoLiteral | saltarResto | proximoLiteralCheck
  | limparFormula | limparEntrada | escrever
  deriving DecidableEq, Fintype

/-- [DEF] O estado: carregador, bandeira, rota. -/
abbrev Estado := Option Simbolo × Bool × Bool

/-- [DEF] O programa da máquina — a planta do cabeçalho, escrita letra a letra. -/
def oPrograma : Rotulo → Turing.TM2.Stmt (fun _ : PilhaK => Simbolo) Rotulo Estado
  | .preparar =>
    peek .entrada (fun s h => (s.1, decide (h = some Simbolo.sep), s.2.2))
      (branch (fun s => s.2.1)
        (pop .entrada (fun s _ => s) (goto (fun _ => .reverter)))
        (pop .entrada (fun s h => (h, s.2.1, s.2.2))
          (push .trabalho (fun s => s.1.getD Simbolo.zero) (goto (fun _ => .preparar)))))
  | .reverter =>
    peek .trabalho (fun s h => (s.1, decide (h = none), s.2.2))
      (branch (fun s => s.2.1)
        (goto (fun _ => .lerClausula))
        (pop .trabalho (fun s h => (h, s.2.1, s.2.2))
          (push .formula (fun s => s.1.getD Simbolo.zero) (goto (fun _ => .reverter)))))
  | .lerClausula =>
    peek .formula (fun s h => (s.1, decide (h = some Simbolo.fimF), s.2.2))
      (branch (fun s => s.2.1)
        (goto (fun _ => .limparFormula))
        (peek .formula (fun s h => (s.1, decide (h = some Simbolo.fimC), s.2.2))
          (branch (fun s => s.2.1)
            (load (fun s => (s.1, false, s.2.2)) (goto (fun _ => .limparFormula)))
            (goto (fun _ => .lerLiteral)))))
  | .lerLiteral =>
    pop .formula (fun s h => (s.1, decide (h = some Simbolo.litT), s.2.2)) (goto (fun _ => .andarTicks))
  | .andarTicks =>
    peek .formula (fun s h => (s.1, s.2.1, decide (h = some Simbolo.tick)))
      (branch (fun s => s.2.2)
        (pop .formula (fun s h => (h, s.2.1, s.2.2))
          (push .trabalho (fun s => s.1.getD Simbolo.tick) (goto (fun _ => .andarTicks))))
        (goto (fun _ => .andarBits)))
  | .andarBits =>
    peek .trabalho (fun s h => (s.1, s.2.1, decide (h = none)))
      (branch (fun s => s.2.2)
        (goto (fun _ => .lerBitAtual))
        (peek .entrada (fun s h => (s.1, s.2.1, decide (h = none)))
          (branch (fun s => s.2.2)
            (goto (fun _ => .esvaziarTicks))
            (pop .trabalho (fun s _ => s)
              (pop .entrada (fun s h => (h, s.2.1, s.2.2))
                (push .deposito (fun s => s.1.getD Simbolo.zero) (goto (fun _ => .andarBits))))))))
  | .lerBitAtual =>
    peek .entrada (fun s h => (h, s.2.1, s.2.2)) (goto (fun _ => .comparar))
  | .esvaziarTicks =>
    peek .trabalho (fun s h => (s.1, s.2.1, decide (h = none)))
      (branch (fun s => s.2.2)
        (load (fun s => (none, s.2.1, s.2.2)) (goto (fun _ => .comparar)))
        (pop .trabalho (fun s _ => s) (goto (fun _ => .esvaziarTicks))))
  | .comparar =>
    load (fun s => (none, decide (s.1 = if s.2.1 then some Simbolo.um else some Simbolo.zero), s.2.2))
      (branch (fun s => s.2.1)
        (goto (fun _ => .clausulaSatisfeita))
        (goto (fun _ => .proximoLiteral)))
  | .clausulaSatisfeita =>
    load (fun s => (s.1, s.2.1, true)) (goto (fun _ => .restaurar))
  | .proximoLiteral =>
    load (fun s => (s.1, s.2.1, false)) (goto (fun _ => .restaurar))
  | .restaurar =>
    peek .deposito (fun s h => (s.1, decide (h = none), s.2.2))
      (branch (fun s => s.2.1)
        (goto (fun s => if s.2.2 then .saltarResto else .proximoLiteralCheck))
        (pop .deposito (fun s h => (h, s.2.1, s.2.2))
          (push .entrada (fun s => s.1.getD Simbolo.zero) (goto (fun _ => .restaurar)))))
  | .saltarResto =>
    peek .formula (fun s h => (s.1, decide (h = some Simbolo.fimC), s.2.2))
      (branch (fun s => s.2.1)
        (pop .formula (fun s _ => s) (goto (fun _ => .lerClausula)))
        (pop .formula (fun s _ => s) (goto (fun _ => .saltarResto))))
  | .proximoLiteralCheck =>
    peek .formula (fun s h => (s.1, decide (h = some Simbolo.fimC), s.2.2))
      (branch (fun s => s.2.1)
        (load (fun s => (s.1, false, s.2.2)) (goto (fun _ => .limparFormula)))
        (goto (fun _ => .lerLiteral)))
  | .limparFormula =>
    peek .formula (fun s h => (s.1, s.2.1, decide (h = none)))
      (branch (fun s => s.2.2)
        (goto (fun _ => .limparEntrada))
        (pop .formula (fun s _ => s) (goto (fun _ => .limparFormula))))
  | .limparEntrada =>
    peek .entrada (fun s h => (s.1, s.2.1, decide (h = none)))
      (branch (fun s => s.2.2)
        (goto (fun _ => .escrever))
        (pop .entrada (fun s _ => s) (goto (fun _ => .limparEntrada))))
  | .escrever =>
    push .saida (fun s => if s.2.1 then Simbolo.um else Simbolo.zero)
      (load (fun _ => (none, false, false)) halt)

/-- [DEF] A máquina: a planta fechada em `FinTM2` — o modelo padrão do Mathlib. -/
def aMaquinaTM2 : Turing.FinTM2 where
  K := PilhaK
  k₀ := PilhaK.entrada
  k₁ := PilhaK.saida
  Γ := fun _ => Simbolo
  Λ := Rotulo
  main := Rotulo.preparar
  σ := Estado
  initialState := (none, false, false)
  m := oPrograma

/-- [DEF] O literal na fita: o marcador com a polaridade, e o índice em unário (ticks). -/
def codificaLiteral (p : ℕ × Bool) : List Simbolo :=
  (if p.2 then Simbolo.litT else Simbolo.litF) :: List.replicate p.1 Simbolo.tick

/-- [DEF] A cláusula na fita: os literais em sequência, fechados pelo terminador. -/
def codificaClausula (C : List (ℕ × Bool)) : List Simbolo :=
  C.flatMap codificaLiteral ++ [Simbolo.fimC]

/-- [DEF] A fórmula na fita: as cláusulas em sequência, fechadas pelo terminador. -/
def codificaFormula (φf : List (List (ℕ × Bool))) : List Simbolo :=
  φf.flatMap codificaClausula ++ [Simbolo.fimF]

/-- [DEF] A testemunha na fita: os bits, em ordem. -/
def codificaBits (bits : List Bool) : List Simbolo :=
  bits.map fun b => if b then Simbolo.um else Simbolo.zero

/-- [DEF] A entrada na fita: a fórmula, a divisória, a testemunha. -/
def codificaEntrada (p : List (List (ℕ × Bool)) × List Bool) : List Simbolo :=
  codificaFormula p.1 ++ [Simbolo.sep] ++ codificaBits p.2

/-- A metrologia do literal. (Auxiliar.) -/
theorem o_comprimento_do_literal_codificado (p : ℕ × Bool) :
    (codificaLiteral p).length = p.1 + 1 := by
  simp [codificaLiteral]

/-- A metrologia da cláusula: ticks + literais + o terminador. (Auxiliar.) -/
theorem o_comprimento_da_clausula_codificada (C : List (ℕ × Bool)) :
    (codificaClausula C).length = (C.map Prod.fst).sum + C.length + 1 := by
  induction C with
  | nil => simp [codificaClausula]
  | cons p C ih =>
    unfold codificaClausula at ih
    simp only [codificaClausula, List.flatMap_cons, List.length_append,
      o_comprimento_do_literal_codificado, List.map_cons, List.sum_cons, List.length_cons,
      List.length_singleton]
    omega

/-- A metrologia da fórmula: os ticks, os literais, os terminadores das cláusulas e o da fórmula. (Auxiliar.) -/
theorem o_comprimento_da_formula_codificada (φf : List (List (ℕ × Bool))) :
    (codificaFormula φf).length
      = (φf.flatten.map Prod.fst).sum + φf.flatten.length + φf.length + 1 := by
  induction φf with
  | nil => simp [codificaFormula]
  | cons C φ ih =>
    simp only [codificaFormula, List.flatMap_cons, List.length_append,
      o_comprimento_da_clausula_codificada, ih, List.flatten_cons, List.map_append, List.sum_append,
      List.length_append, List.length_cons]
    omega

/-- A metrologia da entrada: a fórmula, a divisória, a testemunha. (Auxiliar.) -/
theorem o_comprimento_da_entrada (p : List (List (ℕ × Bool)) × List Bool) :
    (codificaEntrada p).length = (codificaFormula p.1).length + 1 + p.2.length := by
  simp [codificaEntrada, codificaBits, List.length_append, List.length_map]

/-- [DEF] A contabilidade honesta, fase a fase (a estimativa de passos conforme a planta): preparação e
reversão (`2·(Lf+1)`); por literal, marcador + ticks + caminhada + esvaziamento + leitura + comparação + rota
+ restaurar + conferência (`4·S + 10·#lit` no pior caso); o saltar das cláusulas satisfeitas e os terminadores
(`Lf + m`); as limpezas finais e a escrita (`Lf + B + 3`). -/
def contaFases (p : List (List (ℕ × Bool)) × List Bool) : ℕ :=
  2 * ((codificaFormula p.1).length + 1)
    + (4 * (p.1.flatten.map Prod.fst).sum + 10 * p.1.flatten.length)
    + ((codificaFormula p.1).length + p.1.length)
    + ((codificaFormula p.1).length + p.2.length + 3)

/-- ★ **A FORMA DO CUSTO É POLINOMIAL** — linear no comprimento da entrada: a contabilidade por fase fica
abaixo de `20·L + 5`. Com os índices em unário, cada tick da fórmula paga uma caminhada da máquina: a fórmula
financia a própria travessia, e o custo não esconde nada exponencial. -/
theorem a_forma_do_custo_e_polinomial (p : List (List (ℕ × Bool)) × List Bool) :
    contaFases p ≤ (Polynomial.C 20 * Polynomial.X + Polynomial.C 5).eval ((codificaEntrada p).length) := by
  simp only [contaFases]
  rw [o_comprimento_da_entrada p, o_comprimento_da_formula_codificada p.1]
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_X]
  omega

/-- A resposta da casa para a fórmula vazia é o sim. (Auxiliar da âncora.) -/
theorem a_resposta_da_formula_vazia : verificaNaFita [] [] = true := rfl

/-- ★ **A MÁQUINA RODA NO MODELO PADRÃO** — a prova âncora: na fórmula vazia, a máquina concreta desta pedra
para com `um` (verdadeiro) na pilha de saída, em 9 passos contados um a um pelo `EvalsToInTime` do Mathlib
(preparar ×2, reverter ×2, lerClausula, limparFormula ×2, limparEntrada, escrever). -/
theorem a_maquina_roda_a_formula_vazia :
    Turing.TM2OutputsInTime aMaquinaTM2 (codificaEntrada ([], [])) (some [Simbolo.um]) 9 := by
  refine ⟨⟨9, ?_⟩, Nat.le_refl 9⟩
  decide

/-- [OPEN] **A SIMULAÇÃO COMPLETA** — a única sentença que falta: para toda fórmula e testemunha na fita, a
máquina para com o bit da `verificaNaFita` na saída, dentro da contabilidade. É a prova por invariantes dos
dezessete rótulos — engenharia conhecida, trabalho real, nenhuma ideia nova. Se a planta tiver defeito de
desenho, esta prova o expõe: com programa errado ela não compila. -/
def ASimulacaoCompleta : Prop :=
  ∀ p : List (List (ℕ × Bool)) × List Bool,
    Turing.TM2OutputsInTime aMaquinaTM2 (codificaEntrada p)
      (some [if verificaNaFita p.1 p.2 then Simbolo.um else Simbolo.zero]) (contaFases p)

/-- ★ **O OBJETIVO SE REDUZ À SIMULAÇÃO**: provada a `ASimulacaoCompleta`, o `ObjetivoTM2Polinomial` da irmã
`APonteAoTM2` está cumprido — com ESTA máquina, ESTA codificação e o polinômio `20X + 5`. O que falta à
tradução de Cook–Levin no modelo padrão é uma prova só, nomeada, e nenhuma ideia nova. -/
theorem o_objetivo_se_reduz_a_simulacao : ASimulacaoCompleta → ObjetivoTM2Polinomial := by
  intro h
  refine ⟨Simbolo, codificaEntrada, Simbolo, fun b => [if b then Simbolo.um else Simbolo.zero],
    fun p => verificaNaFita p.1 p.2, fun _ => rfl, ⟨?_⟩⟩
  exact
    { tm := aMaquinaTM2
      inputAlphabet := Equiv.refl _
      outputAlphabet := Equiv.refl _
      time := Polynomial.C 20 * Polynomial.X + Polynomial.C 5
      outputsFun := fun p => by
        have hp := h p
        simp only [Equiv.refl_symm, Equiv.refl_apply, List.map_id]
        exact ⟨hp.toEvalsTo, le_trans hp.steps_le_m (a_forma_do_custo_e_polinomial p)⟩ }

end TGLExt.AMaquinaTM2DaVerificacao

#print axioms TGLExt.AMaquinaTM2DaVerificacao.o_comprimento_do_literal_codificado
#print axioms TGLExt.AMaquinaTM2DaVerificacao.o_comprimento_da_clausula_codificada
#print axioms TGLExt.AMaquinaTM2DaVerificacao.o_comprimento_da_formula_codificada
#print axioms TGLExt.AMaquinaTM2DaVerificacao.o_comprimento_da_entrada
#print axioms TGLExt.AMaquinaTM2DaVerificacao.a_forma_do_custo_e_polinomial
#print axioms TGLExt.AMaquinaTM2DaVerificacao.a_maquina_roda_a_formula_vazia
#print axioms TGLExt.AMaquinaTM2DaVerificacao.o_objetivo_se_reduz_a_simulacao
