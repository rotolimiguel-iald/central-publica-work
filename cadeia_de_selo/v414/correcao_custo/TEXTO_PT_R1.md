# O custo da leitura

P = nP é teorema da TGL nas classes do seu dicionário; o custo dele está contado na régua da teoria e, contado em passos da máquina de fita, o custo de produzir a leitura não está demonstrado.

O tempo pago da leitura é de m·(n+2) passos do relógio β, cada um ao preço −ln(1−β), linear nos Nomes com m fixado antes da entrada: é a conta sobre a definição do tempo pago (o_tempo_pago_e_linear) [REAL].

Os atos da leitura são |φ|+2, por definição; pela lei do custo, tomada como entrada, cada ato paga a carga, e a conta dá (|φ|+2)·n·ln 2 (o_custo_total_e_a_carga_por_ato) [REAL a conta; INPUT a lei].

O limiar é uniforme: com β fixado antes da entrada, todo inteiro k > n·ln 2/β serve a toda CNF de n variáveis; não se afirma que seja o mínimo, e que esse β seja o da teoria é entrada (o_polinomio_fixo_e_beta) [REAL; INPUT a identificação].

Na máquina TM2 padrão, conferir uma atribuição fornecida custa no máximo 20·((letras φ+1)·(n+1))+25 passos (passos_em_letras_e_bits) [REAL]. Essa conta confere a testemunha; não produz a leitura.

Produzir a resposta da leitura, só da fórmula, em passos de máquina de fita segue aberto: todo produtor com a precisão da leitura conta as soluções, esta leitura tem essa precisão, e a composição é imediata e não está escrita como termo [OPEN; Valiant 1979, KNOWN].

Decidir SAT em tempo polinomial na máquina de fita, sem leitor, é outra pergunta, também aberta: pede só se há solução. Resolver a primeira em tempo polinomial resolveria esta; a volta não é conhecida [OPEN].

Com o leitor que só conta, vale NP contido em P com o leitor, não a igualdade das duas classes com leitor. Este texto não diz que um dispositivo físico leia num ato: na mecânica quântica padrão, o traço normalizado sai com precisão aditiva (Knill e Laflamme, 1998) [KNOWN].
