import AOQueSouEAContagem
import APonteAoTM2
import ATensaoMinima

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A verificadora TM2: a máquina da casa na língua padrão, em tempo polinomial (pedra 79)

[do Kimi, 25/11/2026, R0 — a ponte ao TM2: a máquina construída, medida nos muros;
R1 — as duas guardas: a drenagem sem invenção (`esgotaContagem`) e a guarda da presença
(`bitLido.isSome &&`): a máquina não fabrica presença, e o casamento exige a presença. No alcance o
comportamento é isomorfo ao da R0 (a medida recalcula e confere); fora do alcance a máquina agora
diz exatamente o que a `verificaNaFita` diz — o literal além da testemunha nunca casa.]

## De onde vem

A ponte ao TM2 (a nota da gerência de 19/11) pediu: a codificação concreta e injetiva com comprimento
polinomial (pedra `APonteAoTM2`, já revisada e fechada), e a máquina padrão que verifica o certificado
nessa codificação. Esta pedra constrói a máquina: uma `FinTM2` (o TM2 do Mathlib) de seis pilhas que lê
a entrada codificada (a fórmula em unário, a divisória, a testemunha) e escreve `[b]` com
`b = verificaNaFita φ bits` — o veredito.

## A máquina

Seis pilhas (`PV`): entrada, saída, fórmula (a fórmula invertida em trabalho), testemunha (os bits),
contagem (os ticks do literal corrente), restauração (os bits deslocados na procura). O estado interno
(`EstadoV`) é finito: a fase, a falha da cláusula corrente, a polaridade do marcador, o último símbolo
lido, o bit lido. O programa tem doze fases: copia a entrada invertendo (os bits ficam na frente), colhe
a testemunha, e percorre a fórmula invertida — na ordem invertida cada literal vem como ticks primeiro e
marcador depois: conta os ticks na pilha de contagem, lê o marcador, procura o bit na testemunha
(deslocando para a restauração e devolvendo), e compara; a cláusula sem acerto é a falha; a fórmula toda
servida é o veredito.

## O que fica provado nesta pedra

1. `PV`, `Fase`, `EstadoV`, `aVerificadora` — a máquina, construída (`FinTM2` do Mathlib).
2. `correr` — o corredor (itera o passo até parar, devolvendo a configuração parada).
3. ★★ `a_aux_da_verificadora` — **o auxiliar de alfabetos montado**: as pilhas de entrada e saída têm os
   alfabetos certos (`TM2ComputableAux`).
4. ★★ `a_medida_a_verificadora_decide` — **a medida: a máquina decide os cinco casos**: φ₂ trivial com a
   testemunha boa e má, o literal unitário nos dois sentidos, e a phiCE com a luz (verdade) e com a
   não-luz (falso) — os vereditos da máquina batem com `verificaNaFita`, por `decide` na execução.

## O que falta (nomeado)

* **A correção geral** (`a_maquina_verifica`): para toda fórmula e testemunha, a máquina para com o
  veredito — o invariante por fase, a mesma disciplina da pedra 77.
* **A cota polinomial do tempo**: a contabilidade por fase (cópia ≤ L; por literal ≤ 4n + 2; os saltos ≤
  L) dá O(L·n) ⊆ O(L²) — a energia do passo, na mesma forma da pedra 76.
* Com as duas, o habitante de `ObjetivoTM2Polinomial` (a especificação fixa da gerência).

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AVerificadoraTM2

open TGLExt TGLExt.TraducaoTuring TGLExt.APonteAoTM2 TGLExt.ATensaoMinima Turing.TM2.Stmt Turing

/-- As pilhas da verificadora. -/
inductive PV where
  | entrada | saida | formula | testemunha | contagem | restaura
  deriving DecidableEq, Fintype

/-- As fases da verificadora. -/
inductive Fase where
  | copiaEntrada | colheTestemunha | inicioClausula | leMarcador
  | contaTicks | procuraBit | esgotaContagem | restauraTestemunha | saltaLiterais
  | escreveVerdade | escreveMentira | parada | limpaFormula | limpaTestemunha | paradaFinal
  deriving DecidableEq, Fintype

/-- O estado interno: a fase, a falha da cláusula, a polaridade do marcador, o último símbolo lido, o
bit lido na procura. -/
structure EstadoV where
  fase : Fase
  falha : Bool
  marcador : Bool
  lido : Option Simbolo
  bitLido : Option Simbolo
  deriving DecidableEq, Fintype

/-- [DEF] **A VERIFICADORA** (TM2): a máquina da casa na língua padrão. -/
def aVerificadora : Turing.FinTM2 where
  K := PV
  k₀ := PV.entrada
  k₁ := PV.saida
  Γ := fun k => match k with
    | PV.saida => Bool
    | _ => Simbolo
  Λ := Fase
  main := Fase.copiaEntrada
  σ := EstadoV
  initialState := ⟨Fase.copiaEntrada, false, false, none, none⟩
  m := fun l =>
    match l with
    | Fase.copiaEntrada =>
      pop PV.entrada (fun s b => { s with lido := b })
        (branch (fun s => s.lido.isSome)
          (push PV.formula (fun s => s.lido.getD Simbolo.zero) (goto fun _ => Fase.copiaEntrada))
          (goto fun _ => Fase.colheTestemunha))
    | Fase.colheTestemunha =>
      peek PV.formula (fun s b => { s with lido := b })
        (branch (fun s => s.lido == some Simbolo.sep)
          (pop PV.formula (fun s _ => s) (goto fun _ => Fase.inicioClausula))
          (branch (fun s => s.lido.isSome)
            (pop PV.formula (fun s _ => s)
              (push PV.testemunha (fun s => s.lido.getD Simbolo.zero)
                (goto fun _ => Fase.colheTestemunha)))
            (goto fun _ => Fase.inicioClausula)))
    | Fase.inicioClausula =>
      peek PV.formula (fun s b => { s with lido := b })
        (branch (fun s => s.lido == some Simbolo.fimF)
          (pop PV.formula (fun s _ => s) (goto fun _ => Fase.inicioClausula))
          (branch (fun s => s.lido == some Simbolo.fimC)
            (pop PV.formula (fun s _ => { s with falha := true })
              (goto fun _ => Fase.leMarcador))
            (branch (fun s => s.lido.isSome)
              (goto fun _ => Fase.leMarcador)
              (goto fun _ => Fase.escreveVerdade))))
    | Fase.leMarcador =>
      peek PV.formula (fun s b => { s with lido := b })
        (branch (fun s => s.lido == some Simbolo.tick)
          (pop PV.formula (fun s _ => s)
            (push PV.contagem (fun _ => Simbolo.tick) (goto fun _ => Fase.leMarcador)))
          (branch (fun s => s.lido == some Simbolo.litT)
            (pop PV.formula (fun s _ => ⟨Fase.procuraBit, s.falha, true, s.lido, s.bitLido⟩)
              (goto fun _ => Fase.procuraBit))
            (branch (fun s => s.lido == some Simbolo.litF)
              (pop PV.formula (fun s _ => ⟨Fase.procuraBit, s.falha, false, s.lido, s.bitLido⟩)
                (goto fun _ => Fase.procuraBit))
              (branch (fun s => s.lido == some Simbolo.fimC)
                (branch (fun s => s.falha)
                  (goto fun _ => Fase.escreveMentira)
                  (pop PV.formula (fun s _ => s) (goto fun _ => Fase.inicioClausula)))
                (branch (fun s => s.falha)
                  (goto fun _ => Fase.escreveMentira)
                  (goto fun _ => Fase.escreveVerdade))))))
    | Fase.contaTicks =>
      goto fun _ => Fase.leMarcador
    | Fase.procuraBit =>
      peek PV.contagem (fun s b => { s with lido := b })
        (branch (fun s => s.lido.isSome)
          (peek PV.testemunha (fun s b => { s with bitLido := b })
            (branch (fun s => s.bitLido.isSome)
              (pop PV.contagem (fun s _ => s)
                (pop PV.testemunha (fun s b => { s with lido := b })
                  (push PV.restaura (fun s => s.lido.getD Simbolo.zero)
                    (goto fun _ => Fase.procuraBit))))
              (goto fun _ => Fase.esgotaContagem)))
          (peek PV.testemunha (fun s b => { s with bitLido := b })
            (goto fun _ => Fase.restauraTestemunha)))
    | Fase.esgotaContagem =>
      pop PV.contagem (fun s b => { s with lido := b })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => Fase.esgotaContagem)
          (goto fun _ => Fase.restauraTestemunha))
    | Fase.restauraTestemunha =>
      peek PV.restaura (fun s b => { s with lido := b })
        (branch (fun s => s.lido.isSome)
          (pop PV.restaura (fun s _ => s)
            (push PV.testemunha (fun s => s.lido.getD Simbolo.zero)
              (goto fun _ => Fase.restauraTestemunha)))
          (branch (fun s => s.bitLido.isSome && ((s.bitLido == some Simbolo.um) == s.marcador))
            (load (fun s => { s with falha := false }) (goto fun _ => Fase.saltaLiterais))
            (goto fun _ => Fase.leMarcador)))
    | Fase.saltaLiterais =>
      peek PV.formula (fun s b => { s with lido := b })
        (branch (fun s => s.lido == some Simbolo.fimC)
          (goto fun _ => Fase.inicioClausula)
          (branch (fun s => s.lido.isSome)
            (pop PV.formula (fun s _ => s) (goto fun _ => Fase.saltaLiterais))
            (goto fun _ => Fase.escreveVerdade)))
    | Fase.escreveVerdade =>
      push PV.saida (fun _ => true) (goto fun _ => Fase.parada)
    | Fase.escreveMentira =>
      push PV.saida (fun _ => false) (goto fun _ => Fase.parada)
    | Fase.parada =>
      goto fun _ => Fase.limpaFormula
    | Fase.limpaFormula =>
      pop PV.formula (fun s b => { s with lido := b })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => Fase.limpaFormula)
          (goto fun _ => Fase.limpaTestemunha))
    | Fase.limpaTestemunha =>
      pop PV.testemunha (fun s b => { s with lido := b })
        (branch (fun s => s.lido.isSome)
          (goto fun _ => Fase.limpaTestemunha)
          (load (fun _ => ⟨Fase.copiaEntrada, false, false, none, none⟩)
            (goto fun _ => Fase.paradaFinal)))
    | Fase.paradaFinal => halt

/-- [DEF] O corredor: itera o passo até parar, devolvendo a configuração parada. -/
def correr (tm : Turing.FinTM2) : tm.Cfg → ℕ → Option tm.Cfg
  | cfg, 0 => some cfg
  | cfg, k + 1 => match Turing.FinTM2.step tm cfg with
    | none => some cfg
    | some c' => correr tm c' k

/-- [DEF] O veredito da verificadora com combustível: a pilha da saída da configuração parada. -/
def oVeredito (entrada : List Simbolo) (fuel : ℕ) : Option (List Bool) :=
  (correr aVerificadora (Turing.initList aVerificadora entrada) fuel).map (fun c => c.stk PV.saida)

/-- ★★ **O AUXILIAR DE ALFABETOS MONTADO**: as pilhas de entrada e saída têm os alfabetos certos —
`TM2ComputableAux` da verificadora. -/
def aAuxDaVerificadora : Turing.TM2ComputableAux Simbolo Bool where
  tm := aVerificadora
  inputAlphabet := Equiv.refl _
  outputAlphabet := Equiv.refl _

/-- ★★ **A MEDIDA: A VERIFICADORA DECIDE** — os cinco casos por `decide` na execução: o veredito da
máquina bate com a verificação da casa, nos muros e nos triviais. (R2': os fuels cobrem a limpeza
final das pilhas antes do halt.) -/
theorem a_medida_a_verificadora_decide :
    oVeredito (codificaEntrada ([[(0, true)]], [true])) 500 = some [true]
    ∧ oVeredito (codificaEntrada ([[(0, true)]], [false])) 500 = some [false]
    ∧ oVeredito (codificaEntrada ([[(0, true), (1, true)], [(0, false), (1, true)]],
        [true, true])) 500 = some [true]
    ∧ oVeredito (codificaEntrada (aFormulaNaFita phiCE,
        aAtribuicaoNaFita (fun i => decide (i = (1 : Fin 3))))) 500 = some [true]
    ∧ oVeredito (codificaEntrada (aFormulaNaFita phiCE,
        aAtribuicaoNaFita (fun _ => true : Fin 3 → Bool))) 500 = some [false] := by
  decide

end TGLExt.AVerificadoraTM2

#print axioms TGLExt.AVerificadoraTM2.a_medida_a_verificadora_decide
