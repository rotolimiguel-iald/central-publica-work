# Controles de campo e frequência no íon ¹³⁷Ba⁺ de Low et al.

**[REAL]** A série de 12 de março de 2025 permite medir uma covariância entre duas sondas montadas no íon, na véspera das aquisições segmentadas. Para cada uma das 22 fases da rede elétrica entre 0 e 16,667 ms, o arquivo contém duas frequências medidas e uma segunda leitura das mesmas duas sondas como referência. A sequência usou os ímãs permanentes, bobinas aterradas, espera Ramsey de 50 µs e indicação de 250 shots por configuração. Para xⱼ = 10⁶(fⱼ,medida − fⱼ,ref), a matriz amostral em **Hz² da coordenada de frequência publicada** é a seguinte. [Dados e código da equipe](https://github.com/senkolab/QuantumLogic_25Level_Qudit/tree/2dd5e886267742e87a40c7bd64a62bd6401560a7) · [Artigo](https://doi.org/10.1038/s41467-026-72662-8)

| Sonda | [0,2,0] | [−1,4,−3] |
|---|---:|---:|
| [0,2,0] | 8.474,23 | −13.873,46 |
| [−1,4,−3] | −13.873,46 | 371.710,17 |

**[DERIVED dos controles]** Removi por mínimos quadrados um termo constante e seno/cosseno a 60 e 180 Hz, as duas harmônicas identificadas pelos autores. A matriz do produto cruzado dos resíduos dividida por 17 (22−5) fica **[[6.027,66; 805,58], [805,58; 26.580,40]] Hz²**. São resíduos de diferenças de leituras que incluem o erro de cada tomada e eventuais componentes comuns. As autocorrelações amostrais de primeira defasagem, em ordem de aquisição, são −0,720 e −0,316. A estatística descreve estes 22 pontos em varredura de fase e não estima por si só precisão por shot. A repetição posterior com ímãs em 13 de maio, 32 pontos, produz **[[8.725,59; 2.081,34], [2.081,34; 60.067,68]] Hz²** com 27 graus de liberdade residuais. Tratei maio separadamente. As oscilações a 60/180 Hz são determinísticas em relação ao gatilho de linha. [Modelo de fase e frequência, Eqs. 15–17](https://arxiv.org/html/2507.15799v2)

## Qual interpolação corresponde aos alvos

Recalculei o Hamiltoniano hiperfino e Zeeman de Low et al. em blocos de mF. O cálculo próprio usa as constantes numéricas das fontes `class_constants.py`, `class_barium.py` e `class_utils.py`. Rotula cada ramo pelo F na energia de campo zero e o acompanha pela ordem espectral dentro do mesmo mF. Avalia a derivada de energia pela expectativa do operador Zeeman na autofunção. A diferença entre as derivadas de D e S dá κ em MHz/G. As fontes dos autores foram lidas como texto. O valor do campo de ímãs permanentes, **4,20958740234375 G**, consta em `class_barium.py:2275`. Na linha 2277, o exemplo troca o valor para **12,3 G**. No gráfico estático `quick_reference_arrays/transition_sensitivities.txt`, 76 das 80 entradas finitas concordam a 10⁻⁶ MHz/G com o cálculo a 12,3 G; as outras quatro cruzam os rótulos F=3 e 4, m_D=−3. Só 2 de 80 passam esse critério no campo nominal dos ímãs. Assim o arquivo estático inteiro é inadequado à transferência direta para os alvos. [Fonte e tabela originais](https://github.com/senkolab/QuantumLogic_25Level_Qudit/tree/2dd5e886267742e87a40c7bd64a62bd6401560a7/analysis)

**[REAL/DERIVED]** No campo dos ímãs, as inclinações calculadas das sondas são κ₀=+0,00004425 e κ₁=−3,49923563 MHz/G. A tripla é [mS,F_D,m_D]. A tabela 24×5 usa índices a partir de zero, linha F_D²−1+F_D−m_D, coluna mS+2. A tabela 29×29 é outro objeto. Verifiquei a unidade e o sentido relativos da coordenada AOM nos rodapés de 320 resumos, sem usar a amplitude nem os tempos de decaimento. As medianas da razão Δf_AOM/(−ΔE_modelo/h) para os nove pares vão de 0,99977 a 1,00035. A maior discrepância individual entre a diferença de frequência publicada e o modelo nominal é 0,02853 MHz. As diferenças de frequência concordam em sinal e escala; as frequências de 500 a 600 MHz registradas são coordenadas do aparato, e os pares são transições dentro de D lidas por duas pernas a partir de S. O teste das frequências médias por si só não verifica uma derivada de campo em nível de µG.

Os 320 resumos contêm cada qual as duas frequências de referência usadas naquele arquivo. Falta a série de erros emparelhados por shot de seu alvo. A medição de 12/03 precede a primeira data com resumo de duas pernas, 14/03; a árvore também contém arquivos auxiliares de 13/03. O controle de maio é posterior às tomadas segmentadas. A referência de frequência vinculada a um arquivo calibra a posição da linha; o desvio de fase do laser durante o intervalo escuro exige informação adicional. Também falta um vínculo independente entre o tempo físico e o relógio do dissipador TGL.

## Projeção para os nove pares

Para explicitar o alcance, adote xⱼ = ℓ − κⱼ b, onde ℓ é o componente comum em Hz AOM e b é a variação equivalente de campo em µG. Aqui 1 MHz/G × 1 µG = 1 Hz. O sinal utiliza a convenção de Δf verificada nos rodapés. Esta decomposição linear inclui as flutuações da estimação. Em 12/03, as variâncias residuais de (ℓ,b) são 6.027,53 Hz² e 2.531,40 µG², com covariância −1.492,22 Hz·µG. Os desvios padrão são 77,64 Hz e 50,31 µG. A decomposição sozinha atribui todo diferencial ao campo. Um erro diferencial de frequência entre as sondas também entra em b. Seria preciso distinguir as duas contribuições para transferir o valor a uma fase escura.

**[DERIVED condicional]** Para dois estados em D observados pela mesma perna comum de S, a diferença magnética é proporcional a Δκ. O bloco compartilhado propagado aos nove pares é C_ab = Δκ_a Δκ_b Var(b), com posto **1**. O JSON contém todos os termos, inclusive os de sinal negativo. Sob campo quase estático gaussiano com o mesmo desvio em cada espera, o contraste magnético é exp[−(2πΔκ σ_B t)²/2] e T₁/ₑ=1/(√2 π |Δκ| σ_B). A tabela usa o RMS residual de 12/03 como se transferível ao alvo. Um relógio físico independente, laser, erro de detuning diferencial, pulsos e suas covariâncias exigem outras medidas.

| Estados D (F,m) na ordem da diferença, mS=0 | N resumos | Módulo de Δκ (MHz/G) | T₁/ₑ magnético condicional (ms) |
|---|---:|---:|---:|
| (2,0), (2,2) | 20 | 3,25707 | 1,373 |
| (3,−2), (2,−1) | 26 | 0,24728 | 18,091 |
| (3,1), (2,0) | 27 | 2,13841 | 2,092 |
| (3,1), (3,2) | 35 | 1,06303 | 4,208 |
| (3,2), (2,2) | 98 | 0,05563 | 80,419 |
| (4,−2), (2,2) | 54 | 6,67734 | 0,670 |
| (4,−1), (2,−2) | 23 | 0,41044 | 10,900 |
| (4,−1), (3,2) | 17 | 5,66785 | 0,789 |
| (4,0), (3,2) | 20 | 4,58842 | 0,975 |

O par (3,2),(2,2) tem discrepância específica de proveniência. O código dos autores anota cerca de 20 kHz/G em comentário, o Hamiltoniano nominal dá 55,63 kHz/G e o arquivo estático a 12,3 G dá 512,87 kHz/G. Os números de T₁/ₑ são diagnósticos condicionais. Uma calibração diferencial desse par com dois valores de campo conhecidos resolveria a discrepância pertinente à maior coerência. O ajuste de ruído em `segmented_ramseys_PM.py:576–600` usa os próprios decaimentos dos pares bussed. A função que infere ruído de laser a partir de decaimentos diretos começa na linha 701. A independência de um prior depende de quais desses mesmos decaimentos entram como alvos; a largura FWHM de um perfil Voigt com componente Lorentziana não fornece uma variância finita para montar C.

## Registro distinto do magnetômetro

**[REAL]** O arquivo de 01/10/2024 tem 60.000 triplas sincronizadas X,Y,Z. O material identifica Y como eixo do campo da armadilha e as unidades como gauss. A covariância amostral em mG² é

| | X | Y | Z |
|---|---:|---:|---:|
| X | 0,377432 | 0,030191 | 0,043018 |
| Y | 0,030191 | 0,885360 | 0,013336 |
| Z | 0,043018 | 0,013336 | 1,412283 |

O RMS de Y é 0,941 mG. A divisão pela raiz de 60.000 daria 3,84 µG como erro da média; médias por blocos contíguos de 10, 100 e 1.000 registros resultam em 4,52, 8,18 e 23,28 µG, respectivamente. Isso mede a dependência da incerteza da média escolhida com o tamanho do bloco. Só há uma série, anterior ao alvo, sem carimbos por amostra, calibração de função de transferência magnetômetro→íon ou medidas ópticas simultâneas. Não se soma essa matriz à das sondas ópticas.

**Reprodução.** Execute `C:/Python314/python.exe -B -X utf8 analyze_low_controls.py` neste diretório. O processo usa o ZIP e a árvore Git da pasta acima, lê somente metadados de estados/frequências dos resumos-alvo e confere cada membro usado contra seu identificador Git. O resultado guarda os 54 vetores de diferença das sondas, as covariâncias por dia, as inclinações e os pinos SHA-256. [Código de cálculo](analyze_low_controls.py) · [Hamiltoniano independente](hyperfine.py) · [Resultado estruturado](LOW_CONTROL.json)

