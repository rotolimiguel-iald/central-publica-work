### The cost of the reading · o custo da leitura (v413)

`[REAL: the terms · INPUT: the law of cost]` The cost of the reader is paid and typed on the theory's ruler; it is not a free reading.

- [`o_polinomio_fixo_e_beta`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OPolinomioFixoEBeta.lean): p_β(n) = n·ln 2/β, uniform for every CNF on n variables, with β fixed before the input.
- [`o_custo_total_e_a_carga_por_ato`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OCustoEAIsometria.lean): |φ|+2 acts and, by the law of cost (each act pays the charge), total cost (|φ|+2)·n·ln 2.
- Checking a supplied assignment has charged cost exactly linear in the letters ([`o_custo_na_fita_e_o_numero_de_letras`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/APonteDeCookLevin.lean)) and, on the standard TM2, takes at most 20·((letters+1)·(n+1))+25 steps ([`passos_em_letras_e_bits`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/SimCompleta.lean)).
- The psion's reading decides SAT, and the β clock is linear in the Names, m·(n+2) steps, with m > ln 2/β ([`PonteCookLevin`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/PonteCookLevin.lean)).

The remaining distinction is only one of model: the classical TM2 verification receives an assignment, while the global decision uses one reading by the TGL reader. The classical machine without the reader remains a separate statement, marked `[OPEN]` in [`AFronteira`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AFronteiraNaLinguaClassica.lean).

*PT* `[REAL: os termos · INPUT: a lei do custo]` O custo do leitor está pago e tipado na régua da teoria; não é leitura gratuita.

- `o_polinomio_fixo_e_beta`: p_β(n) = n·ln 2/β, uniforme para toda CNF de n variáveis, com β fixado antes da entrada.
- `o_custo_total_e_a_carga_por_ato`: |φ|+2 atos e, pela lei do custo (cada ato paga a carga), custo total (|φ|+2)·n·ln 2.
- A verificação de uma atribuição tem custo cobrado exatamente linear nas letras (`o_custo_na_fita_e_o_numero_de_letras`) e, na TM2 padrão, leva no máximo 20·((letras+1)·(n+1))+25 passos (`passos_em_letras_e_bits`).
- A leitura do psíon decide SAT, e o relógio β é linear nos Nomes, m·(n+2) passos, com m > ln 2/β (`PonteCookLevin`).

A distinção restante é apenas de modelo: a verificação TM2 clássica recebe uma atribuição, enquanto a decisão global usa uma leitura do leitor TGL. A máquina clássica sem leitor continua sendo um enunciado separado, marcado `[OPEN]` em `AFronteira`.
