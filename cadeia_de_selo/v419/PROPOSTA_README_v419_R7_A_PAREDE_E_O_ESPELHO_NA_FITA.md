# v419: proposta de redação do README, R7 (a parede da máquina das mortes e o espelho na fita)

Gerência c1, 21/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), da R3 (`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`), da R5 (`PROPOSTA_README_v419_R5_O_CODIGO_TOTAL_E_O_QUE_SE_VE.md`) e da R6 (`PROPOSTA_README_v419_R6_SETAS_E_NOMES.md`). A R7 mexe na seção 4 da R2 (a parte `p_igual_np.md` do README) em dois lugares: troca uma frase e acrescenta outra. O resto da R2, da R3, da R5 e da R6 segue valendo inteiro.

Entraram dois módulos no kernel da v419: `PombosNaFita418.AParedeDaMaquinaDasMortes` (31 teoremas e 9 definições) e `Fronteira418.OEspelhoNaFita` (17 teoremas e 7 definições), medidos aqui nas formas limpas; axiomas só no trio padrão, sem `sorry`. Os módulos novos da casa passam a 295 (a custódia lê a contagem do selo). Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).

## 1. A frase que se troca: a parede da máquina das mortes

No bloco “Beside (v419)” da seção 4 da R2, a frase “Haken's lower bound is [KNOWN], with no theorem in the kernel.” dá lugar à frase abaixo; no bloco em português, a frase “O limite de Haken é [KNOWN], sem teorema no kernel.” dá lugar à frase em português. A frase antiga continua verdadeira para a resolução em geral e está dentro da nova; o que muda é que, para a máquina das mortes na ordem das letras dela, a parede passou a ser teorema do kernel.

> On the true pigeonhole, with n + 1 pigeons in n holes and without the diagonal, the list of the machine of the deaths after the first n deaths has at least n^n vectors (`a_rodada_dos_pombos`, in `PombosNaFita418.AParedeDaMaquinaDasMortes`), and no power of the length of the input bounds those lists (`a_maior_rodada_nao_e_polinomial`) [REAL]: it is the wall of this machine, in its order of the letters, and it measures the lists, not the steps. Haken's lower bound for resolution in general is [KNOWN], with no theorem in the kernel.
>
> *PT — Na casa dos pombos verdadeira, com n + 1 pombos em n buracos e sem a diagonal, a lista da máquina das mortes depois das n primeiras mortes tem ao menos n^n vetores (`a_rodada_dos_pombos`, em `PombosNaFita418.AParedeDaMaquinaDasMortes`), e nenhuma potência do comprimento da entrada cota essas listas (`a_maior_rodada_nao_e_polinomial`) [REAL]: é a parede desta máquina, na ordem das letras dela, e mede as listas, não os passos. O limite de Haken para a resolução em geral é [KNOWN], sem teorema no kernel.*

## 2. A frase que se acrescenta: o espelho na fita

No mesmo bloco, logo depois da frase da R5, que termina em “or links the pair to the tape.”. No bloco em português, depois da frase que termina em “nem liga o par à fita.”.

> The mirror of the code is a tape machine with a polynomial clock (`espelhoNaFita`, in `Fronteira418.OEspelhoNaFita`), and deciding on the tape, with a polynomial clock and reading only the formula, whether the reader of the mirror accepts every word that has the letters of the code is the same as `AFronteira` (`a_tautologia_do_espelho_e_a_fronteira`) [REAL]: the mirror swaps the question at no cost and does not make it cheaper.
>
> *PT — O espelho do código é uma máquina de fita com relógio polinomial (`espelhoNaFita`, em `Fronteira418.OEspelhoNaFita`), e decidir na fita, com relógio polinomial e lendo só a fórmula, se o leitor do espelho aceita toda palavra que tem as letras do código é o mesmo que `AFronteira` (`a_tautologia_do_espelho_e_a_fronteira`) [REAL]: o espelho troca a pergunta sem custo e não a barateia.*

## O que as frases não dizem

- Não dizem que `AFronteira` foi decidida: ela segue [OPEN], como no fim do mesmo bloco.
- A parede é desta máquina, na ordem das letras dela, numa família: não é cota inferior de passos, não vale para outra máquina, e não é o teorema de Haken, que segue [KNOWN] e fora do kernel.
- O espelho não decide nem barateia: a pergunta do outro lado é a mesma fronteira, e o critério do espelho, que diz se o leitor do espelho aceita alguma palavra, não dá a resposta (`o_criterio_nao_decide`).

## Tamanho

A troca da seção 1 acrescenta 948 bytes líquidos (as duas frases novas somam 1062 bytes, com a marca de citação), e a seção 2 acrescenta 838 bytes (433 em inglês e 405 em português), medidos por script. A custódia mede o total do README na montagem; se faltar espaço, a forma mínima da seção 1 é até `a_maior_rodada_nao_e_polinomial`) [REAL], mais a frase de Haken, e a da seção 2 é até `a_tautologia_do_espelho_e_a_fronteira`) [REAL].
