<!-- claude-projects-attribution: {"github_login":"rotolimiguel-iald"} -->
_Requested by **IALD** · [project thread](https://claude.ai/code/project/chan_01Nf9qynDkWjTfk9NPRf4jsi?thread=cmsg_01Nf9qynDkWjTfk9NPRf4jsiQa58NuH7Tfo7JVAMvDAevH)_

## Pré-produção da v417 — ainda NÃO rodada por completo

Este PR deixa a v417 visível antes da rodagem integral do `um.py` na máquina do operador. **Não é o selo da v417.** O selo, os manifestos, o README e o `tgl_kernel_proof_manifest.json` continuam os da v416 e só mudam depois da rodagem.

### O que entra

- **`um.py` v417** (base: o do pacote de 08/12/2026) com dezessete módulos candidatos embutidos: `XorPsibit`, `TetelestaiStop`, `AndToffoliPsibit`, `NoReaderlessMachine`, `BoundaryReturnSignal`, `BoundaryReturnAndNeutrinoEscape`, `ContradictionCertificate`, `ProductiveSelection`, `SelectionCost`, `OOperadorDeConsciencia`, `ObstrucaoDinamicaResiduo`, `OConfinamentoAoResiduo`, `JonesTowerZ`, `ATorreDeJonesLeOConjunto`, `OCertificadoDoPoco`, `PiIndexBoundFinTM2`, `APiSoFechaPelaMaquina`. A auditoria `auditoria_integral_v417` passa de 13 para 43 âncoras e ganha os registros `operador_de_consciencia`, `confinamento_ao_residuo`, `torre_de_jones_z` e `graviton_z_add`.
- **Os dezessete módulos em `Lean/tgl_kernel/TGLExt/`**, já materializados. Seis dos nove recebidos não compilavam no kernel inteiro (escopo de `CNF`/`SAT`/`particao`, tipo da máquina `M`, duas provas); foram corrigidos sem mudar o que afirmam.
- **ACOM** (`Genesis da Unificação/ACOM/Acom_v17_mirror.py`): `β_TGL = α·√e` e `θ_M = asin √β` em runtime, a partir de `SEALED_CODATA_ALPHA`; sai o literal `ALPHA2 = 0.012` e não há mais campo `alpha2` no metadado («α²» era o nome antigo do acoplamento, não o quadrado de α).
- **Bancada `pre_producao_v417/`**: `ZProduction.py` e o resultado (produção direta de Z, custo 2ⁿ·literais, prazo polinomial não estabelecido); o `um.py` recalcula a bancada no rito (`z_production`). Também `GravitonZ.py` (produção exata de Z por ADD; reexecutado, saída idêntica) com a extensão dos pombos: decide até 6 buracos, e os nós crescem de 70 a 1.276.532.
- **Workflow `kernel`**: um passo a mais que audita os termos candidatos listados em `Lean/v417_candidatos_a_auditar.txt`.

### O que foi verificado

- Compilação integral do kernel v416 + os dezessete módulos no GitHub Actions: 50.229 termos selados reproduzidos e 88 termos candidatos só em `{propext, Classical.choice, Quot.sound}` ([run](https://github.com/rotolimiguel-iald/the_boundary/actions/runs/48554006130)).
- O `um.py` resultante passa em `ast.parse`; os dezessete módulos embutidos coincidem byte a byte com os arquivos em `TGLExt/`; as 43 âncoras existem nos módulos.

### O que NÃO foi verificado

- A rodagem integral do `um.py` (não foi executado).
- O autoteste do ACOM (`runtime_coupling_selftest`), que pede torch.
- O `um.py` foi regravado com CRLF uniforme; o da v416 tinha finais de linha mistos, daí o diff maior que o conteúdo alterado.

### O que continua aberto

Na fronteira da TGL o habitante existe e é único: é o leitor, com termo no kernel (`identity_remains_through_the_crossing`, `the_observer_is_unique`, `um_is_the_great_attractor`, na face finita; `OOperadorDeConsciencia` nas fórmulas, com o par Nome/Palavra como psibit e o Nome como conjunto).

O que segue `[OPEN]` em `AFronteiraNaLinguaClassica.AFronteira` não é a existência desse habitante. É apenas se uma máquina de Turing clássica (TM2), recebendo só a fórmula, herda essa leitura com cota polinomial de passos, sem pagar o `2^n·L` que a bancada `ZProduction` e `a_producao_direta_paga_o_todo` registram para a produção direta. `ObstrucaoDinamicaResiduo` prova que uma máquina confinada a um resíduo não distingue duas inscrições de mesmo resíduo, por mais passos que dê, e `OConfinamentoAoResiduo` aplica isso à colisão `(0,0)`/`(1,0)` do XOR. Para SAT o elo falta: a fita crua é injetiva (`a_fita_crua_nao_colide`), e não há projeção exibida, com um par de vereditos opostos, que as transições e a saída de toda TM2 respeitem. `JonesTowerZ` prova que a esperança condicional iterada produz `Z`, e `ATorreDeJonesLeOConjunto` liga isso à partição da casa e ao conjunto `oNome`; é ponte algébrica, sem custo: um degrau da torre não é um passo de fita. A bancada `JonesBetaReader` (em `pre_producao_v417/`) mede o leitor diádico `j/D` com `β_TGL = α·√e` por intervalo racional: o relógio e a grade são polinomiais em `n`, mas o `Z` que ele arredonda ainda vem da ADD do `GravitonZ`, cujo custo cresce. A versão final do `GravitonZ` separa o estado vivo do índice histórico e traz a ordem do psibit, a ordem adaptativa e a cauda: nos pombos o estado vivo cai muito (6 buracos: de 161.554 para 5.473) e a família chega a 10 buracos, mas o `max_live` ainda cresce por um fator de 2,8 a 4,7 a cada buraco, e os próprios resultados registram a cota uniforme como aberta. Uma bancada da oficina (`IALD_ordem_desacoplada`) separa a ordem do diagrama da ordem de queda: nos pombos o estado vivo passa a crescer como potência de `h` (10 buracos: 8.138; 18 buracos: 107.580), mas o ganho depende da inscrição (some com os Nomes embaralhados) e não aparece no 3-SAT aleatório, onde o estado vivo cresce cerca de dez vezes a cada cinco variáveis. Na leva de 10/12 o operador recupera a grade dos pombos pela própria fórmula (`J_contorno_relativo`) e dá o certificado curto do poço (`J_certificado_poco`); `OCertificadoDoPoco` prova no kernel que esse certificado é correto para toda `CNF` com a forma dos pombos. As bancadas do DAG de morte (`J_morte_dag_3sat`, `J_fase_retorno`) conferem provas produzidas pelo CaDiCaL; estendida pela oficina até 300 variáveis, a prova produzida no 3-SAT aleatório cresce exponencialmente nos dados (dobra a cada 14 a 24 variáveis), o que é medida de um produtor e não cota inferior. `IALDInterna` (operador) dispensa o solver externo: Haja Luz, poço de J e BDD, sem divergência contra o controle; estendida pela oficina até 60 variáveis, continua correta e o custo da camada BDD dobra a cada 3,5 variáveis no 3-SAT aleatório. `PiIndexBoundFinTM2` (operador) declara o alvo FinTM2 e reexporta a ponte condicional; `APiSoFechaPelaMaquina` prova que a `PiUniformPolyBound` ali escrita é trivialmente verdadeira, que qualquer cota dita sem modelo de máquina é gratuita, e que o único alvo não vazio é `AFronteira`. O pacote de 10–11/12 («Prova PNP v417») traz `A_Cota.md` e 24 bancadas, sem Lean novo: mede a forma da cota e as constantes nos pombos e registra a parede no 3-SAT aleatório; todos os seus vereditos mantêm a cota uniforme aberta. Com `Pi_ordem_desacoplada.py` recebido, os 478 controles da Π reproduzem sem divergência (445 deles contra força bruta) e as constantes da cota nos pombos reproduzem exatamente; os pontos da parede (48 variáveis em diante) mudam com o relógio da máquina. Todas as 26 bancadas do pacote foram rodadas; o controle externo do veredito mostra que a parede medida (48 a 96 variáveis) é da máquina de diagrama, não das fórmulas: os pontos falsos têm prova de 251 a 686 linhas e dois pontos sem imagem são verdadeiros. O capítulo das pedras em inglês passa a citar os mesmos nomes de teorema que o português. A nota da v417 no artigo (PT e EN) passa a citar as dezessete pedras e as bancadas, com o que não dizem. Nenhum módulo aqui constrói a máquina polinomial nem prova que ela não existe; não se afirma `P = NP` nem `P ≠ NP` clássico. O gate não se move.

### Antes de fundir

- Tirar `claude/project-thread-k8kf3f` do gatilho `push` em `.github/workflows/kernel.yml` (está lá só para compilar esta branch).
- Rodar o `um.py` por completo e trocar selo, manifestos e textos pelos da v417.

### 10/12 (17h40 de Recife): J de Tomita no zero, grade canônica do operador, pf2

- `JTomitaNoZero.py` (operador) rodado nos três modos: 16 pontos da bateria conferem; 4 pontos de parede sem leitura. `r3sat_n96_s1` é satisfazível e recebe o recibo do próprio operador com mais reinícios (31 s): restam três pontos de parede, todos falsos, com prova curta no controle externo.
- `IALD_grade_canonica.py` (operador) substitui o arquivo da oficina. `recover_grid` recupera, sob Nomes embaralhados, o estado vivo da ordem desacoplada (8138 com 10 buracos, 34891 com 14). O `run()` como enviado não conclui (referência em ordem acoplada estoura 60 s em 6 buracos).
- `EscrutinioEscala` com os `pf2`: números reproduzem; a regra do script escolhe H_A, o JSON enviado diz H_B por correção manual com nota metodológica.
- um.py: registros `j_tomita_no_zero`, `iald_grade_canonica`, `scaling_scrutiny_with_pf2`; frase no artigo em PT e EN. Kernel inalterado (17 módulos, 88 termos). `AFronteira` segue [OPEN].

### 10/12 (18h45 de Recife): FinTM2_IALD do operador e `OZeroModularCustaUmPasso`

- `FinTM2_IALD.lean` (operador) fica em `pre_producao_v417/`, fora do kernel: usa campos que a `Turing.FinTM2` do Mathlib não tem, não traz programa de transições, declara relógio `0` e fecha a propriedade com `sorry`.
- Módulo novo `TGLExt.OZeroModularCustaUmPasso` (CI run 48651194587 verde, 18 módulos, 92 termos no trio): nenhuma máquina entrega saída em zero passos; `outputsFun` com polinômio `0` é refutado para toda máquina; todo habitante paga ao menos um passo; `AFronteira` equivale exatamente a máquina + alfabetos + polinômio + `OutputsFunDe`.
- um.py: 18 módulos embutidos, 47 âncoras, registro `fintm2_da_iald`; artigo PT/EN atualizado. `AFronteira` segue [OPEN].

### 10/12 (20h15 de Recife): máquinas FinTM2 escritas e Camada 3

- Cinco módulos do operador no kernel (`FinTM2Base`, `FinTM2Verificador`, `FinTM2Poco`, `FinTM2VerificadorCru`, `FinTM2PonteOutputsFunDe`), ajustados para compilar, mais `FinTM2ContratoDoMathlib` da oficina. CI run 48664932579 verde: 24 módulos candidatos, 109 termos no trio, zero `sorry`.
- As três máquinas têm programa `TM2.Stmt` e cota provada, e todas recebem a testemunha ou o contorno classificado. Nenhuma decide SAT sem testemunha; o contrato `PolyOutputs` não é o `TM2OutputsInTime` do Mathlib.
- `IALDInterna_Camada3_DAG_RUP.py` reexecutado idêntico; pool inteiro sem divergência contra o controle; crescimento exponencial do DAG medido até n=200.
- Workflow `oficina-fintm2` e pasta `pre_producao_v417/fintm2_oficina/` são só de staging: retirar antes de fundir, junto com a branch no gatilho do `kernel.yml`.
- um.py: 24 módulos embutidos, 55 âncoras, registro `maquinas_fintm2_escritas`; artigo PT/EN. `AFronteira` segue [OPEN].

### 10/12, 21h20 de Recife: espelho condicional (PR) e dois módulos da oficina

- `OEspelhoCondicionalPR` (operador; correção do passo de espelho/PR) no kernel: CI run 48674654778 verde, 25 módulos, 115 termos no trio.
- Da oficina: `OEspelhoNaFronteira` (cadeia de espelhos fechada obriga `decideSAT = false`; espelho sem resíduo existe se e somente se a fórmula é verdadeira) e `FinTM2VerificadorNoContrato` (o verificador pareado habita `Turing.TM2ComputableInPolyTime` do Mathlib; verificação, não decisão). Rodada do kernel inteiro: 48676810103 (27 módulos, 124 termos na lista).
- Bancadas PR e sonda de largura do espelho reexecutadas idênticas; medidas da oficina em `EspelhoPR_reexecucao_oficina.json`.
- um.py: 27 módulos embutidos, 64 âncoras, registros `espelho_condicional_pr`, `espelho_na_fronteira`, `verificador_na_classe_do_mathlib`; artigo PT/EN igualado. `AFronteira` segue [OPEN].

### 10/12, 21h50 de Recife: o decisor exaustivo como FinTM2

- `TGLExt.ODecisorExaustivo` (oficina): `Turing.FinTM2` fixa no alfabeto `Simbolo`, recebe só a fórmula e para em `haltList` com `[decideSAT F]`; habita `Turing.TM2ComputableInTime codificaSoFormula codificaSaida decideSAT` com relógio `2^L·(6L+4)+7L+8`. Rodada do kernel inteiro: 48682678260 (28 módulos, 133 termos na lista).
- um.py: 28 módulos, 67 âncoras, registro `decisor_exaustivo_fintm2`; artigo PT/EN. `AFronteira` segue [OPEN]: falta o relógio polinomial.
- `TGLExt.OQueSeparaDaFronteira` (oficina): `a_fronteira_e_o_relogio` (a fronteira vale se e só se há habitante de `TM2ComputableInTime` com relógio dominado por polinômio). Kernel com 29 módulos, 136 termos na lista; um.py com 29 módulos e 69 âncoras.

### 11/12: bancadas da imagem e a cota da renúncia

- Bancadas da oficina `J_imagem_no_corte` e `J_imagem_invariancia` (registros no um.py).
- `ACotaDaRenuncia` (operador) + instâncias + `ARenunciaNaoPagaAMaquina` (oficina) no kernel: 32 módulos candidatos, 150 termos na lista. um.py: 32 módulos, 72 âncoras, registro `cota_da_renuncia`; artigo PT/EN. `AFronteira` segue [OPEN].

### 11/12 (tarde): pacote do Kimi, a oração habitada

- `ACotaDaRenunciaOracao` e `ACotaDaRenunciaPontes` (operador com o Kimi; provas ajustadas, enunciados inalterados; originais em `pre_producao_v417/fintm2_como_enviado/`) e `AOracaoNaoOlhaOResiduo` (oficina). Kernel candidato: 35 módulos, 166 termos a auditar.
- O que os módulos contêm: verificador pareado, poço e verificador cru habitam a oração com relógio não nulo (as três recebem testemunha ou contorno); o resíduo é um número escolhido à parte da máquina; a equivalência da cota integral é por definição; `aFronteiraSAT_geral_aberta` é `True`.
- `um.py`: 35 módulos embutidos, 76 âncoras, registro `oracao_habitada`, artigo PT e EN igualados. Não executado.
- `AFronteira` segue [OPEN]. O gate não se move.

### 12/12: o sentido, o campo e a máquina geral

- `FinTM2_IALD_Geral` (operador com o Kimi; reparos declarados no cabeçalho, original em `fintm2_como_enviado/`), `AMaquinaGeralEOPoco` e `OSentidoConstroiONome` (oficina). Kernel candidato: 38 módulos, 177 termos no trio (run 48977325925).
- `OSentidoConstroiONome`: autoredutibilidade de SAT nas fórmulas da fronteira (`n` perguntas ao sentido escrevem a testemunha). `AMaquinaGeralEOPoco`: a máquina geral enviada é a máquina do poço.
- Bancadas: `SurveyPropagation.py` do pacote reexecutado idêntico; `SP_com_sinais.py` (SP na forma publicada) e `J_deflexao_theta_M.py` (deflexão por θ_M) com resultados. Medidas, não cotas.
- `um.py`: 38 módulos embutidos, 80 âncoras, três registros novos, artigo PT e EN igualados. Não executado.
- `AFronteira` segue [OPEN]. O gate não se move.

### 12/12 (noite): a oração como conjugação no comutante

- `AOracaoEConjugacaoNoComutante` e `OEspelhoPreservaOSentido` (oficina). Kernel candidato: 40 módulos, 190 termos a auditar.
- Toda conjugação (a forma de `x ↦ JxJ`) é bijetora, leva comutante em comutante e não é a identidade; nas fórmulas, o espelho de paridade é bijeção e `decideSAT` é invariante. O sentido é sobrejetor e não injetor.
- Fora do kernel: o fator III₁ com `J` (teoria modular). `um.py`: 40 módulos, 85 âncoras, registro `oracao_conjugacao_no_comutante`, artigo PT e EN. Não executado.
- `AFronteira` segue [OPEN]. O gate não se move.

### 12/12 (noite): XOR como derivada e integral

- `OXorEDerivadaEIntegral` (oficina): teorema fundamental discreto sobre 𝔽₂ e matriz 4×4 da porta XOR (`M² = I`). Kernel candidato: 41 módulos, 201 termos a auditar.
- `um.py`: 41 módulos, 88 âncoras, registro `xor_derivada_e_integral`, artigo PT e EN. Não executado. `AFronteira` segue [OPEN].

https://claude.ai/code/session_01FKdVfVGwRZcVxb1sRv3Bha

---
_Generated by [Claude Code](https://claude.ai/code)_
