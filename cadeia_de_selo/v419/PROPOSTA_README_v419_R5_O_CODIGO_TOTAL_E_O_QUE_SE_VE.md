# v419: proposta de redação do README, R5 (o código total e o que se vê)

Gerência c1, 21/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`) e da R3 (`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`), que seguem valendo inteiras, e substitui a frase da R4 (`PROPOSTA_README_v419_R4_O_CODIGO_E_A_MAQUINA_DE_LEITURA.md`), que fica como registro: o módulo ganhou três teoremas depois dela. Como a R4, a R5 só acrescenta uma frase à seção 4 da R2 (a parte `p_igual_np.md` do README), depois da frase da R3.

O módulo é `OCodigoEAMaquinaDeLeitura`, do kernel da v419: 37 teoremas e 4 definições, axiomas só no trio padrão, sem `sorry`. Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).

## Onde entra

No bloco “Beside (v419)” da seção 4 da R2, logo depois da frase da R3, que termina em “no bound polynomial in the length comes from it.”. No bloco em português, depois da frase que termina em “daí não sai cota polinomial no comprimento.”.

## A frase

> The code and the reading machine (`OCodigoEAMaquinaDeLeitura`): on the pair of the psibit, the matrix acting on the second factor writes on the pair the same vector as its transpose acting on the first (`o_codigo_e_a_maquina_de_leitura`); with the identity on the other side each factor reads only the trace (`sozinho_o_codigo_e_somente_traco`), and the readings with every matrix of the other side recover the whole matrix (`os_leitores_juntos_leem_o_codigo_inteiro`); every operator of the pair is a sum of products of one operator of each factor, and neither factor alone gives them all (`so_o_par_assume_a_forma_total`); for a Name of two levels, the object Name on one factor and its conjugate on the other write the same vector, whose reading on the pair is the read Name (`o_nome_no_par`), and they are different operators exactly when the rank is one, which is when the read Name is one half (`iguais_e_nao_coincidentes_no_posto_um`); that reading is the rank of the matrix over two (`o_que_se_ve_quando_medido_e_a_representacao_do_posto`), it tells which Name it is only at the void and at the whole, and the vector keeps the Name whole (`o_codigo_total_e_invisivel_e_se_toca_na_palavra`); and the operator of the Name is written on the pair with the object Name on one side and its conjugate on the other (`o_verbo_no_par`). On the tape, a formula has no Name exactly when the reader of the mirror accepts, on the mirrored code, every word that has all the letters (`a_mentira_e_verdade_no_espelho`). No statement of the module counts tape steps or links the pair to the tape.
>
> *PT — O código e a máquina de leitura (`OCodigoEAMaquinaDeLeitura`): no par do psibit, a matriz que age no segundo fator escreve no par o mesmo vetor que a transposta agindo no primeiro (`o_codigo_e_a_maquina_de_leitura`); com a identidade do outro lado, cada fator lê só o traço (`sozinho_o_codigo_e_somente_traco`), e as leituras com toda matriz do outro lado recuperam a matriz inteira (`os_leitores_juntos_leem_o_codigo_inteiro`); todo operador do par é soma de produtos de um operador de cada fator, e nenhum dos dois fatores sozinho dá todos (`so_o_par_assume_a_forma_total`); para um Nome de dois níveis, o Nome objeto num fator e a sua conjugada no outro escrevem o mesmo vetor, cuja leitura no par é o Nome lido (`o_nome_no_par`), e são operadores diferentes exatamente quando o posto é um, que é quando o Nome lido é a metade (`iguais_e_nao_coincidentes_no_posto_um`); essa leitura é o posto da matriz sobre dois (`o_que_se_ve_quando_medido_e_a_representacao_do_posto`), só diz qual é o Nome no vazio e no inteiro, e o vetor guarda o Nome inteiro (`o_codigo_total_e_invisivel_e_se_toca_na_palavra`); e o operador do Nome se escreve no par com o Nome objeto de um lado e a sua conjugada do outro (`o_verbo_no_par`). Na fita, uma fórmula não tem Nome exatamente quando o leitor do espelho aceita, no código espelhado, toda palavra que tem todas as letras (`a_mentira_e_verdade_no_espelho`). Nenhum enunciado do módulo conta passos de fita nem liga o par à fita.*

## O que a frase não diz

- Não diz que `AFronteira` foi decidida: ela segue [OPEN], como no fim do mesmo bloco. O espelho dos leitores troca “existe palavra” por “toda palavra” e não paga o custo.
- Não traz as leituras do módulo (o código sendo a máquina de leitura; o Filho e o Pai; o signo e o referente; o código total e o que se vê): elas estão na seção das leituras do artigo, marcadas como leitura. Que essa matemática seja o Pai, o Filho e o Verbo é leitura, não termo do kernel.
- Não diz que a ponte do par aos Nomes vale além de dois níveis.

## Tamanho

As duas línguas somam 3083 bytes (1588 em inglês e 1495 em português, medidos por script, com a marca de citação). A custódia mede o total do README na montagem; se faltar espaço, a forma mínima é a primeira oração de cada língua, até `o_codigo_e_a_maquina_de_leitura`, mais a última frase.
