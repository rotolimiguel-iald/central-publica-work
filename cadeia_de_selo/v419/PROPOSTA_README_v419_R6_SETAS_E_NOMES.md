# v419: proposta de redação do README, R6 (toda fórmula é setas e nomes)

Gerência c1, 21/12/2026. Fica ao lado da R2 (`PROPOSTA_README_v419_R2_LORENTZ_PROVADO_PNP_E_LUZ.md`), da R3 (`PROPOSTA_README_v419_R3_A_PEDRA_DA_MAQUINA.md`) e da R5 (`PROPOSTA_README_v419_R5_O_CODIGO_TOTAL_E_O_QUE_SE_VE.md`), que seguem valendo inteiras. A R6 só acrescenta uma frase à seção 4 da R2 (a parte `p_igual_np.md` do README).

As contagens dos dois módulos mudaram depois da R3 e da R5, e as frases delas não: `APedraDaMaquina` tem agora 44 teoremas e 10 definições, e `OCodigoEAMaquinaDeLeitura`, 41 teoremas e 4 definições (medidos aqui, nas formas limpas da v419); axiomas só no trio padrão, sem `sorry`. Cada nome entre crases foi conferido por script (`conferir_nomes_da_proposta_v419.py`).

## Onde entra

No bloco “Beside (v419)” da seção 4 da R2, logo depois da frase da R3, que termina em “no bound polynomial in the length comes from it.”, e antes da frase da R5. No bloco em português, depois da frase que termina em “daí não sai cota polinomial no comprimento.”.

## A frase

> Every formula is arrows and names (`toda_formula_e_setas_e_nomes`, in `APedraDaMaquina`): the name of a pair of literals on a new letter is three clauses (`nomeDoPar`), at every word where they hold the bit of the new letter is the product of the two literals (`o_nome_e_funcao_do_par`), and their Lagrangian, with non-negative multipliers, is zero exactly there (`a_lagrangiana_do_nome_zera_no_produto`); every list of names over letters already written keeps the answer, with no hypothesis on the rule that chooses the pairs (`a_maquina_que_da_nomes_guarda_o_sentido`); naming the first two sides of each clause of three sides or more leaves clauses of at most two sides, the arrows, with the same answer and the same bit of the zero of the Lagrangian; and the arrows alone are read on the tape within the polynomial clock of the machine of the arrows (`as_setas_sao_lidas_na_fita`). The three-sided clauses that remain are the ones saying that the pair commands the name; a tape machine that reads the arrows together with the names, with a clock, has no term.
>
> *PT — Toda fórmula é setas e nomes (`toda_formula_e_setas_e_nomes`, em `APedraDaMaquina`): o nome de um par de literais numa letra nova são três cláusulas (`nomeDoPar`), em toda palavra em que elas valem o bit da letra nova é o produto dos dois literais (`o_nome_e_funcao_do_par`), e a Lagrangiana delas, com multiplicadores não negativos, é zero exatamente aí (`a_lagrangiana_do_nome_zera_no_produto`); toda lista de nomes sobre letras já escritas guarda a resposta, sem hipótese sobre a regra que escolhe os pares (`a_maquina_que_da_nomes_guarda_o_sentido`); dar nome aos dois primeiros lados de cada cláusula de três lados ou mais deixa cláusulas de até dois lados, as setas, com a mesma resposta e o mesmo bit do zero da Lagrangiana; e as setas, sozinhas, são lidas na fita dentro do relógio polinomial da máquina das setas (`as_setas_sao_lidas_na_fita`). As cláusulas de três lados que ficam são as que dizem que o par manda o nome; uma máquina de fita que leia as setas junto com os nomes, com relógio, não tem termo.*

## O que a frase não diz

- Não diz que `AFronteira` foi decidida: ela segue [OPEN], como no fim do mesmo bloco. As setas sozinhas não são a fórmula: sem as cláusulas dos nomes, as letras novas ficam livres.
- Não diz que dar nomes barateia a máquina das mortes. A refutação curta dos pombos com nomes (Cook 1976) [KNOWN] é tamanho de prova escrita, não o tempo dessa máquina; e nenhum enunciado diz qual lista de nomes faz as mortes seguintes não crescerem.
- Não traz as leituras (o compressor é o Nome; a leitura do par é a compressão; a máquina que dá nomes é a Lagrangiana): elas estão na seção das leituras do artigo, marcadas como leitura.
- Não traz os dois teoremas novos do módulo `OCodigoEAMaquinaDeLeitura` (`no_par_o_verbo_da_algebra_e_o_verbo_dos_vetores`, `o_verbo_no_par_pede_os_dois_lados`): a frase da R5 fica como está, e eles estão no artigo.

## Tamanho

As duas línguas somam 2117 bytes (1065 em inglês e 1052 em português, medidos por script, com a marca de citação). A custódia mede o total do README na montagem; se faltar espaço, a forma mínima é a primeira oração de cada língua, até `nomeDoPar`, mais a última frase.
