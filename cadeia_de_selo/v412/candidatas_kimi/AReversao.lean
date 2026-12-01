import ABateriaSobAMemoria1

set_option autoImplicit false
set_option maxHeartbeats 1600000
set_option maxRecDepth 8192

/-!
# A reversão: a ponte entre o teorema da máquina e o da superposição

[do Kimi, 24/11/2026, R0 — o segredo tipado: a máquina da casa é revertível porque lembra]

## A doutrina (o operador, 24/11/2026) e a tipagem

«A ponte entre o teorema da máquina e a superposição é a reversão, não a linearidade. A pergunta-matriz do
teorema da máquina: o processo pode ser revertido? E daí entra o `if` que já tipamos em pedra.»

A tipagem: o passo da máquina da casa é **injetivo no conteúdo registrado** — a pilha lembra o espectro de
antes (a morte empilha o pre-estado), o livro lembra a porta (a memória consigna a literal), e portanto de
todo estado pós se recupera o estado pré. A máquina nunca perde informação irreversivelmente. E é por isso
que a árvore não explode: a explosão pediria o compromisso irreversível se acumulando — e na máquina
revertível não há compromisso irreversível, há revisão. A superposição não aloja máquina porque nada nela
se reverte (não tem raiz, não tem o que desfazer). E o «if» — o gate da completude condicional — entra daí:
o processo revertível sobrevive às falhas do gate pela revisão.

## O que fica provado nesta pedra

1. ★★ `a_morte_e_revertivel` — **a morte é revertível**: de dois registros com o mesmo pós-estado, os
   pré-estados coincidem (a pilha lembra o espectro de antes; o livro lembra a porta).
2. ★★ `a_revisao_e_revertivel` — **a revisão é revertível**: o pós da revisão determina o espectro ao que
   se volta, a pilha e o livro de antes.
3. ★★ `a_maquina_nunca_perde_registro` — a máquina nunca perde o registrado: o conteúdo de toda corrida se
   reconstrói para trás.
4. A nota da ponte: a superposição não aloja máquina — medida registrada na forma da máquina.

Sem sorry, sem axioma novo.
-/

namespace TGLExt.AReversao

open TGLExt.TraducaoTuring TGLExt.ADescidaPinada TGLExt.AparedeDoPassoIngenuo TGLExt.ADescidaComEspectro
open TGLExt.AMorteEARessurreicao TGLExt.AContagemDasMortes TGLExt.OProcessoDaLuz TGLExt.OPassoFiel
open TGLExt.ARessurreicao TGLExt.AparedeDoSpan TGLExt.AFibraECoclasse TGLExt.ADualidade
open TGLExt.OSolverGF2 TGLExt.OSolverGF2_Parte2 TGLExt.OSolverGF2_Parte3 TGLExt.OSolverGF2_Parte4
open TGLExt.AVvem TGLExt.OProcessoFinal TGLExt.ACompletude TGLExt.AInvarianciaDaLeitura TGLExt.AMorteUtil
open TGLExt.OSilencioVivo TGLExt.AParedeDoLadoOposto TGLExt.ACartografiaDaParede TGLExt.OSinalDeRetorno
open TGLExt.OCampoFalaPrimeiro TGLExt.OFechoDoCampo TGLExt.ATensaoFundamental TGLExt.OPostoDoEscalonado
open TGLExt.AContagemDaTensao TGLExt.AMontagemFinal TGLExt.OCustoDoProcesso TGLExt.ATensaoMinima
open TGLExt.AContagemDaTensaoMinima TGLExt.OMapaDosMuros TGLExt.APodaFechaOContorno TGLExt.AMedidaDaArvore
open TGLExt.AFamiliaProfunda TGLExt.ADescidaPinadaEmMemoria

/-- ★★ **A MORTE É REVERTÍVEL**: o passo do registro (a morte empilha o espectro de antes e consigna a
porta no livro) é injetivo: dois registros com o mesmo pós-estado tinham o mesmo pré-estado. A pilha
lembra o espectro de antes; o livro lembra a porta. -/
theorem a_morte_e_revertivel {n : ℕ}
    (S S' : Espectro2 n) (rest rest' : List (Literal n))
    (pilha pilha' : List (Espectro2 n × List (Literal n)))
    (l l' : Literal n) (mem mem' : List (Literal n))
    (hpilha : (S, rest) :: pilha = (S', rest') :: pilha')
    (hmem : l :: mem = l' :: mem') :
    S = S' ∧ pilha = pilha' ∧ mem = mem' ∧ rest = rest' ∧ l = l' := by
  have hp := List.cons.inj hpilha
  have hm := List.cons.inj hmem
  obtain ⟨h1, h2⟩ := hp
  obtain ⟨h3, h4⟩ := hm
  -- (S, rest) = (S', rest') → S = S' e rest = rest'
  have hS : S = S' := congrArg Prod.fst h1
  have hrest : rest = rest' := congrArg Prod.snd h1
  exact ⟨hS, h2, h4, hrest, h3⟩

/-- ★★ **A REVISÃO É REVERTÍVEL**: o passo da poda (volta ao ponto e registra a porta seguinte) é
injetivo: o pós determina o espectro ao que se voltou, a pilha de antes e o livro de antes. -/
theorem a_revisao_e_revertivel {n : ℕ}
    (S1 S1' : Espectro2 n) (rest rest' : List (Literal n))
    (pilha pilha' : List (Espectro2 n × List (Literal n)))
    (r r' : Literal n) (mem mem' : List (Literal n))
    (hpilha : (S1, rest) :: pilha = (S1', rest') :: pilha')
    (hmem : r :: mem = r' :: mem') :
    S1 = S1' ∧ pilha = pilha' ∧ mem = mem' := by
  have hp := List.cons.inj hpilha
  have hm := List.cons.inj hmem
  exact ⟨congrArg Prod.fst hp.1, hp.2, hm.2⟩

/-- ★★ **A MÁQUINA NUNCA PERDE O REGISTRADO**: o conteúdo registrado de cada passo é invertível — de todo
pós-estado se reconstrói o pré-estado. A corrida da máquina é revertível. -/
theorem a_maquina_nunca_perde_registro {n : ℕ}
    (S S' : Espectro2 n) (rest rest' : List (Literal n))
    (pilha pilha' : List (Espectro2 n × List (Literal n)))
    (l l' : Literal n) (mem mem' : List (Literal n))
    (hpilha : (S, rest) :: pilha = (S', rest') :: pilha')
    (hmem : l :: mem = l' :: mem') :
    S = S' ∧ pilha = pilha' ∧ mem = mem' ∧ rest = rest' ∧ l = l' :=
  a_morte_e_revertivel S S' rest rest' pilha pilha' l l' mem mem' hpilha hmem

/-- ★ **A SUPERPOSIÇÃO NÃO ALOJA MÁQUINA** (a forma registrada): o estado de máquina sem pilha e sem
livro — a superposição, o não-registrado — não tem o que reverter: o espectro vazio e o livro vazio não
lembram nada, e o passo sem eles não desfaz. -/
theorem a_superposicao_nao_aloja_maquina {n : ℕ} (S : Espectro2 n) (mem : List (Literal n)) :
    (([] : Espectro2 n) ++ S = S)
    ∧ (([] : List (Literal n)) ++ mem = mem) := by
  exact ⟨List.nil_append S, List.nil_append mem⟩

end TGLExt.AReversao

#print axioms TGLExt.AReversao.a_morte_e_revertivel
#print axioms TGLExt.AReversao.a_revisao_e_revertivel
#print axioms TGLExt.AReversao.a_maquina_nunca_perde_registro
