# v419: proposta de redação do README, R11 (a ordem e o custo das mortes)

Gerência c1, 22/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), da R3 (`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`), da R5 (`PROPOSTA_README_v419_R5_O_CODIGO_TOTAL_E_O_QUE_SE_VE.md`), da R6 (`PROPOSTA_README_v419_R6_SETAS_E_NOMES.md`), da R7 (`PROPOSTA_README_v419_R7_A_PAREDE_E_O_ESPELHO_NA_FITA.md`), da R8 (`PROPOSTA_README_v419_R8_OS_PASSOS_DA_MAQUINA_DAS_MORTES.md`), da R9 (`PROPOSTA_README_v419_R9_QUEM_HABITA_A_FRONTEIRA_NAO_GUARDA_A_SOMBRA.md`) e da R10 (`PROPOSTA_README_v419_R10_LER_AS_SETAS_COM_OS_NOMES_E_A_FRONTEIRA.md`). A R11 mexe na seção 4 da R2 (a parte `p_igual_np.md` do README) em um lugar: acrescenta uma frase à parede, depois da frase da R10. O resto da R2, da R3, da R5, da R6, da R7, da R8, da R9 e da R10 segue valendo inteiro.

Entraram seis módulos no kernel da v419. Cinco vieram da pasta de trabalho do Kimi, pelos bytes: `Fronteira418.ChainMortesS` (26 teoremas e 7 definições), `Fronteira418.ChainMortesSCanonico` (23 teoremas e 8 definições), `Fronteira418.ChainMortesSNaMaquina` (30 teoremas e 9 definições), `Fronteira418.MortesEmTresLados` (3 teoremas e 2 definições) e `Fronteira418.AsSetasComOsNomesNaFita` (1 teorema, nenhuma definição). Um foi escrito pela gerência: `Fronteira418.OCustoEAOrdemDasMortes` (28 teoremas e 4 definições). Contagens medidas aqui nas formas limpas; axiomas só no trio padrão, sem `sorry`. Os módulos novos da casa passam a 306 (a custódia lê a contagem do selo). Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).

## 1. A frase que se acrescenta à parede: a ordem e o custo das mortes

Na frase da parede, logo depois da frase da R10, que termina em “does not cover the whole family.”, e antes da frase de Haken. No bloco em português, depois de “não cobre a família inteira.”.

> At width three, the cost of this machine is in the order of the letters: for every exponent c there is a chain, with a Name and clauses of at most three sides, that the machine of the deaths answers in 400·((L + 1)³)² steps in its original letters and does not answer in L^c steps with the letters in inverted order (`a_ordem_e_o_custo`, in `Fronteira418.OCustoEAOrdemDasMortes`, on the bound of the rounds `chain_rodada_length_lower`, in `Fronteira418.ChainMortesSNaMaquina`) [REAL]; hence no polynomial in the length is a clock of it even on the formulas with a Name of at most three sides (`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. It is a wall of this machine, which kills the letters in the order of the tape; it does not say that every formula has a good order.
>
> *PT — Na largura três, o custo desta máquina está na ordem das letras: para todo expoente c há uma cadeia, com Nome e cláusulas de até três lados, que a máquina das mortes responde em 400·((L + 1)³)² passos nas letras originais e não responde em L^c passos com as letras em ordem invertida (`a_ordem_e_o_custo`, em `Fronteira418.OCustoEAOrdemDasMortes`, sobre a cota das rodadas `chain_rodada_length_lower`, em `Fronteira418.ChainMortesSNaMaquina`) [REAL]; por isso nenhum polinômio no comprimento é relógio dela nem nas fórmulas com Nome de até três lados (`nenhum_polinomio_e_relogio_na_largura_tres`) [REAL]. É parede desta máquina, que mata as letras na ordem da fita; não diz que toda fórmula tenha uma ordem boa.*

## O que a frase não diz

- Não diz que `AFronteira` foi decidida: ela segue [OPEN], como no fim do mesmo bloco.
- A cota é da máquina das mortes, que mata as letras na ordem da fita. Não é cota para outra máquina. A mesma cadeia sai depressa nas letras originais, e isso também é só desta máquina, nesta família.
- Não diz que toda fórmula tenha uma ordem boa, nem como achá-la. Na casa dos pombos as mortes, em qualquer ordem, são resolução (`as_mortes_sao_resolucao`) [REAL], e toda refutação por resolução dela tem tamanho exponencial (Haken 1985) [KNOWN], sem teorema no kernel.
- A classe em que o relógio é polinomial (`puraNaOrdem`: a menor letra de uma cláusula nunca é, com o sinal oposto, a menor letra de outra) é uma classe de fórmulas, não toda fórmula; o teorema dela (`na_ordem_pura_o_relogio_e_polinomial`) fica no artigo e não entra na frase.
- Os outros dois módulos ficam no artigo e não entram na frase: a morte de uma letra não guarda os três lados (`a_sombra_nao_permanece_em_tres_lados`), e a parede dos Nomes lida na corrida da máquina das setas na fita (`a_parede_dos_nomes_na_fita`).

## Tamanho

A frase acrescenta 1516 bytes (782 em inglês e 734 em português), medidos por script, sem a marca de citação. A custódia mede o total do README na montagem; se faltar espaço, a forma mínima é até `a_ordem_e_o_custo`, em `Fronteira418.OCustoEAOrdemDasMortes`) [REAL], seguida da última oração (“It is a wall of this machine…”).
