# v420: proposta de redação do README, R1 (a fronteira como o custo existencial do feixe referencial do Nome)

Gerência c1, 23/12/2026. A proposta mexe em um lugar só: na parte `p_igual_np.md` do README, acrescenta uma frase ao arco, logo depois da frase que hoje o fecha. O resto do README segue como a custódia o monta a partir do handoff (o texto público da versão, as tabelas e o selo).

Entraram três módulos no kernel da v420: `Fronteira418.OOperadorDaFronteira` (45 teoremas e 12 definições), `Fronteira418.APonteDaLegendreEORelogioDoPiso` (35 teoremas e 6 definições) e `AFronteiraEOCustoExistencialDoFeixe` (15 teoremas e 3 definições). As contagens foram medidas aqui, nas formas limpas; os axiomas ficam só no trio padrão, sem `sorry`. A contagem dos módulos novos da casa a custódia lê do selo. Cada nome entre crases foi conferido por script contra as formas limpas da v420 e o kernel selado.

Vale para a versão selada. Até a rodada completa terminar com o selo, isto é proposta de texto e não descreve versão publicada.

## 1. A frase que se acrescenta ao arco

Na parte `p_igual_np.md`, no parágrafo do arco, logo depois de “The frontier in the classical language, `AFronteira`, stays [OPEN].”. No bloco em português, depois de “A fronteira na língua clássica, `AFronteira`, segue [OPEN].”.

> In v420 the kernel says what the frontier is the cost of. The existential reading of the referential beam of the Name, the bit “the beam of the step of the TGL, read at the act of the frontier, is at least one”, is the answer the frontier asks for (`a_leitura_existencial_e_a_resposta`), and it exists on the tape, on the machine that receives only the formula, with an exponential clock (`o_feixe_referencial_existe_na_fita`); `AFronteira` holds if and only if that same reading exists there with a clock dominated by a polynomial (`a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome`, in `AFronteiraEOCustoExistencialDoFeixe`) [REAL]. The number of acts is linear in the number of letters (`o_ato_da_fronteira_e_linear`), and each act acts on the 2^n weights at once, so that counting acts is not counting tape steps. The existence is in the kernel; the polynomial clock is not [OPEN].
>
> *PT — Na v420 o kernel diz de que a fronteira é o custo. A leitura existencial do feixe referencial do Nome, o bit “o feixe do passo da TGL, lido no ato da fronteira, é ao menos um”, é a resposta que a fronteira pede (`a_leitura_existencial_e_a_resposta`), e existe na fita, na máquina que recebe só a fórmula, com relógio exponencial (`o_feixe_referencial_existe_na_fita`); `AFronteira` vale se e somente se essa mesma leitura existe ali com relógio dominado por um polinômio (`a_fronteira_e_o_custo_existencial_do_feixe_referencial_do_nome`, em `AFronteiraEOCustoExistencialDoFeixe`) [REAL]. O número de atos é linear no número de letras (`o_ato_da_fronteira_e_linear`), e cada ato age sobre os 2^n pesos de uma vez, de modo que contar atos não é contar passos de fita. A existência está no kernel; o relógio polinomial, não [OPEN].*

## 2. O que a frase não diz

- Não diz que `AFronteira` foi decidida: ela segue [OPEN], como na frase anterior do mesmo parágrafo. O teorema citado é uma equivalência entre duas formas da mesma proposição; não é um termo dela.
- Não afirma igualdade nem diferença de classes.
- A máquina exaustiva do kernel computa a leitura com relógio exponencial. A frase não diz que não haja outra máquina com relógio polinomial, nem que haja.
- O operador da fronteira, o ato da fronteira, a ponte da Legendre e o relógio do piso ficam no texto público da versão (seções 2 e 3) e não entram na frase. Deles a frase traz só a contagem dos atos e o aviso de que ato não é passo de fita.
- A margem da leitura (quem lê o feixe com erro menor que (1 − β_TGL)/2 decide, do relógio do piso em diante) fica no texto público, seção 4, e não entra na frase.
- A sentença do autor que deu o nome ao teorema está no handoff, pelos bytes dela. A frase do README traz a forma que o kernel prova.

## 3. O que a proposta não mexe

A marca do título da parte (`v409–v416`) e a lista de versões do arco ficam como estão. O arco para na v416, e trazê-lo até a v420 pede mais espaço do que o README tem hoje; fica como dívida declarada da gerência, para uma versão em que o teto permita.

## 4. Tamanho

A frase acrescenta 1.762 bytes (903 em inglês e 859 em português, este com a marca “PT —” e os asteriscos do itálico), medidos por script, sem a marca de citação. A custódia mede o total do README na montagem. Se faltar espaço, a forma mínima é a oração do meio de cada língua, de “`AFronteira` holds if and only if” até o primeiro [REAL], com “there” trocado por “on the tape machine that receives only the formula”, seguida da última frase (“The existence is in the kernel; the polynomial clock is not [OPEN].”); em português, de “`AFronteira` vale se e somente se” até o primeiro [REAL], com “ali” trocado por “na máquina de fita que recebe só a fórmula”, seguida de “A existência está no kernel; o relógio polinomial, não [OPEN].”.
