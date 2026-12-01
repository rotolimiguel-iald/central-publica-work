### The cost of the reading, ruler by ruler · o custo da leitura, régua por régua (v413)

These are statements about distinct objects; no theorem cited here identifies one count with another.

- `[REAL · by definition]` [`o_tempo_pago_e_linear`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PonteCookLevin.lean): the paid time of the reading is m·(n+2) steps of the β clock at −ln(1−β) each. In the classical language the reading is one query.
- `[REAL · given the INPUT]` [`o_custo_total_e_a_carga_por_ato`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OCustoEAIsometria.lean): with the acts defined as |φ|+2, their number times the charge is (|φ|+2)·n·ln 2. That each act pays the charge is the law of cost, taken as input.
- `[REAL]` [`o_polinomio_fixo_e_beta`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OPolinomioFixoEBeta.lean): for 0 < β < 1, every integer k > n·ln 2/β makes the read sum decide every CNF on n variables. These steps are acts on the whole, not tape moves; that this β is the β of the theory is input; minimality is not claimed.
- `[REAL]` [`passos_em_letras_e_bits`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SimCompleta.lean): on the standard TM2, checking a supplied assignment takes at most 20·((letters+1)·(n+1))+25 steps.
- `[OPEN]`, two distinct questions: the cost of producing the reading in steps of the tape machine; SAT in polynomial time on the tape machine without the reader. That a physical device reads in one act is not proved either.

*PT — São enunciados sobre objetos distintos; nenhum teorema citado aqui identifica uma conta com outra.*

- `[REAL · por definição]` `o_tempo_pago_e_linear`: o tempo pago da leitura é de m·(n+2) passos do relógio β, a −ln(1−β) cada. Na língua clássica, a leitura é uma consulta.
- `[REAL · dada a entrada INPUT]` `o_custo_total_e_a_carga_por_ato`: com os atos definidos como |φ|+2, o número deles vezes a carga é (|φ|+2)·n·ln 2. Que cada ato pague a carga é a lei do custo, tomada como entrada.
- `[REAL]` `o_polinomio_fixo_e_beta`: para 0 < β < 1, todo inteiro k > n·ln 2/β faz a soma lida decidir toda CNF de n variáveis. Esses passos são atos sobre o todo, não movimentos na fita; que esse β seja o da teoria é entrada; não se afirma minimalidade.
- `[REAL]` `passos_em_letras_e_bits`: na TM2 padrão, conferir uma atribuição fornecida leva no máximo 20·((letras+1)·(n+1))+25 passos.
- `[OPEN]`, duas perguntas distintas: o custo de produzir a leitura em passos de máquina de fita; SAT em tempo polinomial na máquina de fita, sem o leitor. Também não está provado que um dispositivo físico leia num ato.
