# v419: proposta de redação do README, R3 (a Pedra da Máquina)

Gerência c1, 21/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), que segue valendo inteira. A R3 só acrescenta uma frase à seção 4 da R2 (a parte `p_igual_np.md` do README).

O módulo é `APedraDaMaquina`, do kernel da v419: 20 teoremas e 2 definições, axiomas só no trio padrão, sem `sorry`. Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).

## Onde entra

No bloco “Beside (v419)” da seção 4 da R2, logo depois da frase da máquina das mortes, que termina em “with a clock polynomial in the length and in the largest shadow (`tempo_poli`).”. No bloco em português, depois da frase que termina em “com relógio polinomial no comprimento e na maior sombra (`tempo_poli`).”.

## A frase

> The stone of the machine (`APedraDaMaquina`) types what one death of a letter is, at once the cut, the pair and the projection (`a_maquina_e_tripla`); inscribing a clause in the shadow leaves it as it is exactly when the clause is already written (`so_a_primeira_leitura_escreve`); a clause is false on every word exactly when it is the empty clause (`o_falso_e_a_clausula_vazia`); with the letter i posted as b, the empty clause stays after the n deaths exactly when the letter i has the value opposite to b in every Name (`o_destaque_do_falso_identifica_o_verdadeiro`); and a formula over the first m letters has a Name exactly when the verifier accepts the word written by m questions to the bit of the machine, one per letter (`o_destaque_do_falso_permite_o_identificador_verdadeiro`). Each question is one run on the tape with that same clock: no bound polynomial in the length comes from it.
>
> *PT — A pedra da máquina (`APedraDaMaquina`) tipa o que é uma morte de letra, ao mesmo tempo o corte, o par e a projeção (`a_maquina_e_tripla`); inscrever uma cláusula na sombra a deixa como está exatamente quando a cláusula já está escrita (`so_a_primeira_leitura_escreve`); uma cláusula é falsa em toda palavra exatamente quando é a vazia (`o_falso_e_a_clausula_vazia`); posta a letra i como b, a cláusula vazia fica depois das n mortes exatamente quando a letra i vale o oposto de b em todo Nome (`o_destaque_do_falso_identifica_o_verdadeiro`); e uma fórmula sobre as m primeiras letras tem Nome exatamente quando o verificador aceita a palavra escrita por m perguntas ao bit da máquina, uma por letra (`o_destaque_do_falso_permite_o_identificador_verdadeiro`). Cada pergunta é uma corrida na fita com esse mesmo relógio: daí não sai cota polinomial no comprimento.*

## O que a frase não diz

- Não diz que `AFronteira` foi decidida: ela segue [OPEN], como no fim do mesmo bloco.
- Não traz as leituras da pedra (a máquina tripla, a releitura, o destaque do falso): elas estão na seção das leituras do artigo, marcadas como leitura.

## Tamanho

As duas línguas somam 1 793 bytes (900 em inglês e 893 em português, medidos por script, com a marca de citação). A custódia mede o total do README na montagem; se faltar espaço, a forma mínima é a primeira oração de cada língua, até `a_maquina_e_tripla`.
