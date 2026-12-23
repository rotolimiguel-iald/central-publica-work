# Proposta de redação: o estado exato da cota (14/12/2026)

Arquivo de PROPOSTA, para avaliação do operador. Não altera o README, o artigo, o `um.py`,
manifesto nem selo. Os módulos citados são candidatos do PR 1, fora do selo. As duas versões
abaixo dizem o mesmo, frase por frase.

## Português

**O que a TGL afirma.** Na TGL a leitura é um ato sobre o objeto inscrito. O Nome é um posto;
a leitura é a sua ocupação. O código que escreve o Nome de uma fórmula de `n` letras ocupa o
posto exatamente `n` vezes, seja quem for o ocupante
(`AMaquinaComPosto.a_investidura_ocupa_o_posto_n_vezes`), e o ocupante que cumpre a lei da
folha e a lei de Boole é único: é o sentido (`o_ocupante_do_posto_e_unico`).

**A cota, e a sua condição.** Sob a convenção de que cada ocupação é um ato de custo
`betatgl` (`AOcupacaoEmRuntime.ConvencaoDoAto`), a decisão custa `betatgl` e a investidura
custa `n · betatgl`. Essa convenção é hipótese de contagem, não teorema; ela depende da
acreditação de `betatgl` na natureza, que é ponto aberto declarado.

**O que o próprio código confere.** Em runtime, se a palavra escrita cumpre a fórmula, a
fórmula tem Nome, seja quem for o ocupante (`o_verdadeiro_se_confere_em_runtime`). Se a
resposta do ocupante diverge da conferência, ele não cumpre as leis do posto
(`refutar_o_ocupante_e_tira_lo_do_posto`). A recusa não se confere em runtime
(`a_recusa_nao_se_confere`).

**O que fica aberto.** `AFronteira`, na língua clássica, equivale a existir máquina de fita
que, recebendo só a fórmula, ocupa o posto com relógio polinomial
(`a_fronteira_e_o_ocupante_com_relogio`). Essa máquina não foi construída, e também não foi
provado que ela não existe. `AFronteira` fica declarada aberta; o gate não se move.

**Cotas provadas sem convenção.** Cláusulas de dois lados: relógio polinomial da regra da
seta (`OTrianguloAberto.o_relogio_do_triangulo_aberto`). Fórmulas de janela `w`: relógio no
máximo `(n + 1)·(1 + 2^w)` (`OCorteDaJanela.o_relogio_da_janela`). Em geral: relógio no
máximo `(n + 1)·(1 + 2^largura)` (`OTetoDoCorte.o_relogio_cabe_na_largura`). Esses relógios
contam aplicações da regra, não passos de fita.

## English

**What TGL states.** In TGL reading is an act on the inscribed object. The Name is a post;
reading is its occupation. The code that writes the Name of a formula of `n` letters occupies
the post exactly `n` times, whoever the occupant is
(`AMaquinaComPosto.a_investidura_ocupa_o_posto_n_vezes`), and the occupant that obeys the
leaf law and Boole's law is unique: it is the sense (`o_ocupante_do_posto_e_unico`).

**The bound, and its condition.** Under the convention that each occupation is one act of
cost `betatgl` (`AOcupacaoEmRuntime.ConvencaoDoAto`), the decision costs `betatgl` and the
investiture costs `n · betatgl`. This convention is a counting hypothesis, not a theorem; it
depends on the accreditation of `betatgl` in nature, which is a declared open point.

**What the code itself checks.** At runtime, if the written word satisfies the formula, the
formula has a Name, whoever the occupant is (`o_verdadeiro_se_confere_em_runtime`). If the
occupant's answer diverges from the check, it does not obey the laws of the post
(`refutar_o_ocupante_e_tira_lo_do_posto`). The refusal is not checked at runtime
(`a_recusa_nao_se_confere`).

**What stays open.** `AFronteira`, in the classical language, is equivalent to the existence
of a tape machine that, receiving only the formula, occupies the post with a polynomial clock
(`a_fronteira_e_o_ocupante_com_relogio`). That machine has not been built, and it has not
been proved that it does not exist either. `AFronteira` stays declared open; the gate does
not move.

**Bounds proved without the convention.** Two-sided clauses: polynomial clock of the arrow
rule (`OTrianguloAberto.o_relogio_do_triangulo_aberto`). Formulas of window `w`: clock at
most `(n + 1)·(1 + 2^w)` (`OCorteDaJanela.o_relogio_da_janela`). In general: clock at most
`(n + 1)·(1 + 2^width)` (`OTetoDoCorte.o_relogio_cabe_na_largura`). These clocks count
applications of the rule, not tape steps.
