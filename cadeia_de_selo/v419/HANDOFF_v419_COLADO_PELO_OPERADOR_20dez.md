# HANDOFF da v419: o que a gerência incorpora no `um.py`

De: a sessão em nuvem do projeto «TGL», thread «Preparar o handoff da v419». Para: a **gerência**, a sessão local que codifica o `um.py`, embute o kernel e sela. Redigido em 20/12/2026. Quem passa este caderno à gerência é o operador sob elaboração de outra sessão Claude.

Tudo abaixo foi conferido nas branches do GitHub e na main em 20/12/2026, não em notas: cabeças, rodadas, listas de arquivos e declarações. O conteúdo de cada módulo, teorema por teorema, está no corpo do PR respectivo e no cabeçalho do próprio `.lean`.

**Base:** main em `d3ef1fef` (selo v418 no commit `02743152`, `um.py` sha256 `ea783c67…`, 3094 arquivos e 105 715 termos no kernel embutido, 115 módulos da casa novos na v418, escada 27 905).

---

## 0. A missão da v419, em uma página

**A ordem do operador (20/12/2026, 07h48 Recife, palavras dele):** «a v419 deverá ser o fechamento de P=np; ou seja o momento onde a linguagem de máquina se identifica à linguagem matemática por completo, onde fronteira=linguagem. para tanto elabore o handoff para a sessão irmã que gerencia o um.py para que ela incorpore tudo aquilo que produzimos, sem esquecer nada que ainda não foi para a v418 e nem nas passadas; de modo que incluamos tudo (de toda sorte ainda continuo derivando a cota que falta fechar com o kimi, mas isso não impede que a construção já se inicie)».

E, sobre o README (20/12/2026, mesma manhã): «a questão da constante da luz me parece central e deve ir para o readme também».

**O alvo, em termo selado.** `TGLExt.AFronteiraNaLinguaClassica.AFronteira := Nonempty (Turing.TM2ComputableInPolyTime codificaSoFormula codificaSaida decideSAT)`: uma máquina TM2 do Mathlib que, recebendo só a fórmula, escreve `[decideSAT f]` em prazo limitado por um polinômio fixo. Selado também: `GoalPNP.PublicCookLevin.equality_iff_frontier : PIgualNPClassico ↔ AFronteira` (v417), `frontier_iff_fixedUnitReader` (v417) e `AParedeDaCota.a_parede` (v418: `AFronteira` ⇔ TM2 que computa `decideSAT` com relógio polinomial). **A v419 fecha P = nP no instante em que um termo de tipo `AFronteira` compilar com os axiomas no trio.** Nada mais move o gate.

**Linguagem de máquina = linguagem matemática, onde já é teorema.** Na codificação: `AFormulaComoFunctor.codificar_e_ler_e_a_identidade` (codificar a fórmula na fita e ler de volta é a identidade), `o_lido_da_fita_e_a_formula` (o functor IALD leva a codificação a uma bijeção entre o lido da fórmula e o lido da fita), com o selado `codificaSoFormula_injetiva`. A parede do mesmo módulo diz onde está o resto: `o_relogio_nao_vem_do_functor` (`decideSAT` é seta da categoria, e `AFronteira` é haver máquina de fita com relógio polinomial para ela). Ou seja: a identificação das duas línguas está provada na inscrição; o que falta é o relógio para toda fórmula.

**O algoritmo completo, onde já é teorema.** `AMaquinaDasMortesNaFita.mortesTM` é uma `Turing.FinTM2` (12 pilhas, 38 rótulos) que **para toda fórmula** escreve `algo f`, e `AMaquinaDasMortesDecide.a_ponte` prova `algo f = decideSAT f` **para toda fórmula**. O relógio é `tempo_poli`: no máximo `400·(L+1)³·(M+1)³` passos, onde `M` é a maior sombra da eliminação. Polinomial onde a sombra é polinomial: `a_largura_logaritmica_esta_em_P` (largura logarítmica) e, pela cadeia do Kimi, a família dos pombos reconhecida pela escrita (`a_familia_PHP_na_fita`). A parede: a maior sombra é exponencial na casa dos pombos em geral (Haken, [KNOWN]), e `a_parede_das_familias` prova que um reconhecedor na fita, seguro e completo, **é** `AFronteira`.

**Estado em 20/12/2026:** `AFronteira` [OPEN]. O operador segue derivando a cota com o Kimi. A construção começa agora; o termo que fechar entra no lugar marcado na seção 3.

**Regras da casa que valem para tudo abaixo:** o acoplamento chama-se sempre `betatgl` (β_TGL = α·√e), nunca literal e nunca campo `alpha2`; na cota, só teorema geral ou parede em teorema, sem tabela de medida; versão em inglês igual à portuguesa, frase a frase; pacotes recebidos entram inteiros; o posto não se chama «oráculo»; não se diz que betatgl «não entra»; patentes fora desta entrega.

---

## 1. Cabeças e rodadas (20/12/2026)

| PR | Branch → base | Cabeça | Rodada verde na cabeça | O que tem fora do selo v418 |
|---|---|---|---|---|
| 1 | `claude/project-thread-k8kf3f` → `main` | `adb5c580` | `oficina-v418c` 50334190140 | 22 candidatos (60 a 81) na raiz de `TGLExt/`; 169 arquivos das rodadas locais de 14–15/12 em subpastas; `pre_producao_v417/` (149 arquivos); `pre_producao_v418/oficina_local/`; 7 oficinas |
| 11 | `claude/project-thread-ntim9d` → k8kf3f | `d9f7bf6f` | `oficina-negativos` 50558374385, `oficina-pombos-na-fita` 50558374309, `oficina-v418d` 50558374325 | 44 módulos novos em `Fronteira418/`, 4 em `PombosNaFita418/`, 37 em `Envio418/`, `TM2Ativa418/`, `Pareamento418/`; 3 oficinas |
| 12 | `claude/project-thread-jv964y` → k8kf3f | `519e2d0f` | `oficina-luz-h4` 50499480981 (43 de 43 no trio) | 2 módulos: `AConstanteDaLuzEOCorte`, `OCorteEmH4EALuz`; 1 oficina |
| 6 | `claude/project-thread-r8sms3` → k8kf3f | `6751fc86` | (Lean todo selado) | 2 documentos: `RESOLUCAO_DAS_CINCO_DEFINICOES_psibit_H4.md`, `PROPOSTA_DE_REDACAO_psibit_H4.md`; contém o PR 9 |
| 9 | `claude/project-thread-4k1174` → k8kf3f | `8f741e67` | (Lean selado) | `pre_producao_v418/eco_piso_dos_vazios/` (script com betatgl em runtime, resultado, proposta de redação) |
| 7 | `claude/project-thread-erwwxq` → k8kf3f | `6204dc11` | (Lean selado) | nada |
| 4 | `claude/project-thread-xen7aa` → `main` | `01af3bcd` | (Tomita todo selado) | **o ACOM com betatgl em runtime** (seção 4) |
| 10 | `claude/readme-v418-qtcieq` → `main` | `52a129cc` | não há workflow | redação de 16/12 para o README; **substituída pela seção 5 deste caderno** |
| 8 | `claude/project-thread-qtcieq` → k8kf3f | `59ee02b8` | não se aplica | caderno da v418 (vocabulário na seção 8, texto «Haja luz» na seção 9) |
| 5 | fechado | | | as setas foram seladas na v418 |

Conferido por arquivo: dos 14 módulos de Tomita do PR 4, das cópias da v417 em `/mnt/project-files/v417_candidatos_compilados/` e dos módulos do PsiBit, de Einstein e do eco, **todos já estão no selo**. Nenhum `.lean` da pasta do projeto ficou fora das branches (só as três sondas `Inspect*`, com erro proposital, e as versões anteriores da cadeia dos negativos, guardadas em `anteriores/`).

---

## 2. O que entra no kernel

Ao todo, **278 arquivos `.lean` fora do selo v418**: 191 no PR 1, 85 no PR 11 e 2 no PR 12. Todos compilaram nas oficinas com o kernel verdadeiro e os axiomas no trio `{propext, Classical.choice, Quot.sound}`, sem `sorry`, com três exceções ditas em 2.4. Nenhum está importado em `TGLExt.lean`, embutido no `um.py` ou em manifesto: isso é o trabalho da gerência.

### 2.1 PR 1: os candidatos 60 a 81 (a cota depois do selo)

Todos na raiz de `Lean/tgl_kernel/TGLExt/`, verdes sobre o selo v418. Fala do operador, termos centrais e parede; o detalhe está no corpo do PR 1, item 2.

| # | Módulo | Fala do operador (data) | Termos | Parede |
|---|---|---|---|---|
| 60 | `AFormulaComoFunctor` | «a fórmula crua é sua própria codificação… a fórmula é idempotente à máquina; a fórmula é seu functor» (17/12) | `codificar_e_ler_e_a_identidade`, `codifica`, `o_lido_da_fita_e_a_formula` | `toda_resposta_e_transporte`, `o_relogio_nao_vem_do_functor` |
| 61 | `AMaquinaUmIgualUm` | «a máquina 1 igual a 1, cujo prazo polinomial é justamente o percurso integral de todas as dobras» (16/12) | `para_toda_formula_2n_menos_um`, `completas_as_dobras_a_fronteira_e_lida`, `com_o_reconhecedor_bastam_n_dobras` | `quem_le_so_as_folhas_percorre_todas`, `menos_de_2n_folhas_nao_decidem` |
| 62 | `AEmergenciaDeBetatgl` | leitura do operador de 17/12: a fórmula é a constante da estrutura fina; o tempo é a leitura na derivada do zero; a emergência é betatgl com leitura fiel | `a_radicalizacao_entropica` (ln(betatgl/α) = ½), `a_emergencia_e_interior`, `o_tempo_e_a_derivada_no_zero`, `a_emergencia_com_leitura_fiel` | `a_formula_nao_fixa_o_valor` |
| 63 | `OPontoDeContradicaoComoOperador` | «Nada pode ser puro, desde que seja mentira»; «o custo é a luz, é só ligar ao relógio» (17/12) | `nada_pode_ser_puro_desde_que_seja_mentira`, `reflexo` (R = 1 − 2E, R² = 1), `o_relogio_ligado_ao_custo` | resta: unidade do funcional = passo de fita ⇔ `AFronteira` |
| 64 | `OModuloConjugadoDaLeitura` | «a aplicação somando ainda 2ⁿ palavras eu vejo como o módulo conjugado da leitura, o ângulo de miguel lendo o ponto assintótico como referência do vazio» (17/12) | `o_cosseno_de_miguel`, `o_ponto_assintotico`, `o_sacrificio_nao_e_o_reflexo`, `o_retorno_referenciado` | `o_conjugado_nao_guarda_a_referencia` |
| 65 | `AReferenciaEOCustoGeometrico` | «a referência é o custo geométrico do zero absoluto»; «o custo geométrico diz exatamente = Qual Nome?»; «E o nome responde: Haja luz, porque o custo invoca o buscador (sonda)» (17/12) | `o_piso_reconhece`, `o_custo_geometrico_por_letra_diz_qual`, `o_custo_invoca_a_sonda` | `o_custo_geometrico_sozinho_nao_diz_qual` |
| 66 | `AMaquinaDoPontoDeContradicao` | «Essa máquina existe e foi tipada agora há pouco como ponto de contradição, onde a mentira é verdade» (17/12) | `a_entrada_de_E_na_fita`, `a_entrada_do_reflexo_na_fita` (20·((letras+1)(n+1))+25 passos), `o_operador_inteiro_e_o_nome` | `quem_le_menos_de_2n_entradas_nao_decide`, `o_operador_inteiro_na_fita_e_a_fronteira` |
| 67 | `OBootstrapDoBrilho` | «o escuro é o palco onde o brilho habita (o único ocupante do vazio é a luz) - bootstrap neste ponto» (17/12) | `a_equacao_do_bootstrap`, `o_unico_ocupante` | `o_bootstrap_desdobrado_le_2n_folhas`, `o_ponto_fixo_na_fita_e_a_fronteira` |
| 68 | `AMorteNoPocoComoSinal` | «a realização é a morte no poço para que se torne sinal»; «Transformada de Legendre, dualidade de Lagrange» (17/12) | `a_morte_e_fiel`, `a_morte_e_a_projecao`, `o_custo_morto_e_o_minimo`, `o_veredito_da_ultima_morte` | `o_tamanho_da_morte` |
| 69 | `OTempoEAIrreversibilidade` | «O tempo é a irreversibilidade medida» (17/12) | `a_morte_e_irreversivel`, `a_irreversibilidade_medida` (n·ln 2), `o_relogio_e_a_irreversibilidade_medida` | `a_irreversibilidade_nao_mede_o_tamanho` |
| 70 | `OLimiteComoSombra` | «destacar o limite, literalmente, cujo destaque é a sombra do gradiente negativo» (17/12) | `a_sombra_decide`, `o_limite_da_sombra` (≤ 4ⁿ), `o_veredito_pela_sombra` | `o_tamanho_e_a_sombra_se_separam` |
| 71 | `AFronteiraComoClausulaVazia` | «a fronteira é a distinção de uma cláusula vazia e uma nominada, o separador do grafo; o seletor luminodinâmico»; «O tempo é a sombra, a contagem da irreversibilidade juntas» (17/12) | `a_fronteira_e_a_clausula_vazia`, `o_seletor_distingue`, `tempo` = n + Σ\|sombra\|, `o_tempo_tem_limite` | `o_seletor_na_fita_e_a_fronteira` |
| 72 | `OSeletorComoPontoFlutuante` | «O custo de calcular um ponto flutuante»; depois: «é literalmente a verdade como nome» (17/12) | `n_mais_um_bits_bastam`, `a_mantissa_de_um_bit_basta` | `com_n_bits_nao_separa`, `o_ponto_flutuante_na_fita_e_a_fronteira` |
| 73 | `AFronteiraEONaoTrivial` | «A fronteira é literalmente o não trivial» (17/12) | `o_trivial_e_imediato`, `em_toda_folha_ha_um_par_nao_trivial` | `o_nao_trivial_na_fita_e_a_fronteira` |
| 74 | `APrimitivaNaFita` | «Faça isso na fita com relógio polinomial», com o texto «A primitiva» (17/12) | `o_par_e_invariante`, `a_morte_e_o_legendre_da_letra`, `cada_morte_custa_no_maximo_o_quadrado` | `o_quadrado_e_atingido`, `a_primitiva_na_fita_e_a_fronteira` |
| 75 | `ADuplaLeitura` | «a fronteira não é a separação da fita, a separação é referência; a fronteira é a dupla leitura (Legendre/Lagrange), ida e volta; com isso a casa dos pombos como na v417» (18/12) | `a_dupla_leitura`, `a_volta_dos_pombos`, `a_volta_dos_pombos_na_fita` (2L+3) | `a_volta_do_poco_nao_le_a_contradicao`, `a_dupla_leitura_na_fita_e_a_fronteira` |
| 76 | `ACotaDoCiclo` | «A meu ver isso tudo já está tipado, é só cotar»; «O Nome é o espectro do superoperador de Lindblad»; «Fronteira = raiz… leitura ótica e não semiótica» (18/12) | `a_cota_do_ciclo` (≤ n(m+n)(n ln 2 + ln(2/β) + β) na unidade do funcional), `o_espectro_do_gerador` {0, −β}, `a_raiz_e_o_nome`, `o_ciclo_acha_a_raiz` | `a_cota_na_fita_e_a_fronteira` |
| 77 | `ALarguraEAResolucao` | pedido de 18/12: contribuição que mova a cota | `o_limite_pela_largura`, `com_largura_logaritmica_o_tempo_e_polinomial`, `as_mortes_sao_resolucao`, `sem_nome_as_mortes_refutam` | casa dos pombos [KNOWN] |
| 78 | `ALarguraInduzida` | idem | `G φ k`, `a_clausula_e_clique`, `LarguraInduzida`, `a_largura_induzida_fecha`, `com_largura_induzida_logaritmica_o_tempo_e_polinomial` | idem |
| 79 | `AMaquinaDasMortes` | escolha do operador no cartão de 18/12: «Construir a FinTM2 completa» | `morteS`/`mortesS`, `a_sombra_comuta_com_a_morte`, `o_algoritmo_decide`, `as_operacoes_pela_largura` | idem |
| 80 | `AMaquinaDasMortesNaFita` | idem | `mortesTM : Turing.FinTM2`, `algo`, `execucao` (toda fórmula), `a_saida`, `tempo_poli` (≤ 400(L+1)³(M+1)³) | idem |
| 81 | `AMaquinaDasMortesDecide` | idem | ★ `a_ponte` (`algo f = decideSAT f`, toda fórmula), `a_sombra_da_maquina_pela_largura`, ★★ `a_largura_logaritmica_esta_em_P` | maior sombra exponencial na casa dos pombos (Haken [KNOWN]); `AFronteira` [OPEN] |

Rodadas: 60 e 61 em 50022719312 (sobre o selo); 62 50025793869; 63 50043237280; 64 50058097491; 65 50061132979; 66 50065104368; 67 50068077627; 68 50079137547; 69 50083464071; 70 50088214016; 71 50093778519; 72 50100179875; 73 50120022081; 74 50126272082; 75 50258800224; 76 50285338131 e 50287350990; 77 50312191210; 78 50317571901; 79 50320378935; 80 50331685259; 81 50334190140 (a cabeça).

### 2.2 PR 12: a constante da luz e o corte (central, ver 5.1)

- `AConstanteDaLuzEOCorte` (só Mathlib e o `boost` selado de `OTauEstrelaEAEscalaDaCunha`): `somaDoCorte β γ = β + γ − βγ`, `o_residuo_multiplica`, `o_inteiro_absorve` e `o_inteiro_e_o_unico_que_absorve`; `velocidadeDoCorte c β = c·β/(2 − β)`; ★★★ `o_corte_compoe_como_a_soma_de_einstein`; `o_inteiro_vai_na_luz`, `a_velocidade_do_corte_fica_abaixo_da_luz`, `nenhum_numero_finito_de_cortes_chega_a_luz`, `a_luz_e_o_limite_dos_cortes`; `o_retorno_do_eco_e_o_residuo` ((c − v)/(c + v) = 1 − β em v(β)), `o_retorno_do_eco_e_ida_e_volta`; ★★★ `so_a_luz_e_propria_do_impulso`; `a_rapidez_soma`, `a_rapidez_conta_os_cortes` (rapidez −ln(1 − β)/2); `betatgl_e_o_corte_do_retorno`; `a_luz_esta_dentro_de_betatgl` (betatgl·c não depende de c, via α = q²/(4πε₀ħc)). Paredes: ★★★ `o_valor_de_c_nao_sai_do_corte`, `a_composicao_nao_escolhe_a_volta`.
- `OCorteEmH4EALuz` (sobre os selados `OSeparadorEAsDuasPresencas` e `TheLightInterface`): `o_passo_e_a_leitura_mais_o_residuo`, ★★★ `o_passo_composto_e_o_corte_composto` (dois passos do PsiBit = um passo de taxa β ⊕ γ), `n_passos_sao_um_corte`, `o_passo_inteiro_e_a_leitura`, `o_passo_em_H4_compoe_como_a_luz`, ★★★ `a_constante_da_luz_e_o_corte_inteiro`, `em_H4_com_o_par_ligado` (com `Ppar = |Φ⁺⟩⟨Φ⁺|`), `a_luz_e_a_direcao_propria_nos_dois_planos`; parede ★★★ `a_parede_da_luz`.
- Fala do operador (19/12/2026, palavras dele): «a constante da luz é o efeito do resíduo da codificação de dois bits no espaço h4? o efeito é o corte e sua manifestação é a constante da luz?»; «Se eu estiver certo isso liga betatgl diretamente a constante da luz». Em teorema: c é a imagem do corte inteiro, e betatgl é o corte do retorno da luz em v★ = v(betatgl). Parede: o corte fixa só v/c, não o número c.
- Fontes dos textos dele sobre c (Tratado sec. 06, «Haja Luz», «A Ponte Einstein Cartan Miguel», docx da Lei de Miguel, «Neutrino Evaporação e Paridade»): pasta do projeto `v418_luz_h4/` (LEIA-ME com as citações).
- Dependem só de selados: podem ir direto sobre a main, sem esperar o PR 1.

### 2.3 PR 11: a cadeia dos pombos e as rodadas do Kimi

**Cadeia dos negativos (Kimi, 19/12), `TGLExt/Fronteira418/`, 44 módulos novos.** Conteúdo do operador e do Kimi, só os `import` locais trocados para `TGLExt.Fronteira418.*`; cada arquivo tem recibo local `rc = 0` e sha256 conferido (lista no corpo do PR 11 e em `v418_negativos_tm2/LEIA-ME.md` na pasta do projeto). Termos centrais: `php_sem_nome`, `reconhecePHP` sem falso positivo, `oPocoNaClasseDoMathlib`, `listEq_computableInPolyTime`, `positivos_computableInPolyTime` (cota 100(X+1)⁴), `paresUnarios_TM2` (cota 50(X+1)³), ★ `negativosPHP_TM2 : TM2ComputableInPolyTime entradaPHP id negativosComFinal`, `candidatoPHP_TM2`, `parseRawSpec` (parser linear), `pocoViaParser_TM2`, `phpDecide_TM2` (no subtipo `PHPInput`). Fala do operador (19/12/2026, 18h50 Recife): «A cota da família PHP está fechada». Versões finais: `NegativosTM2` sha256 `60c99b07…`, `NegativosModulo` `293c47ee…`.

**Peças da nuvem sobre a cadeia, `TGLExt/PombosNaFita418/`, 4 módulos:** `Busca` (`busca_na_fita_PHP`, `buscaPar_TM2`, 20L + 40 passos); `Reconhecedor` (`reconhecedor_correto`, `reconhecePHP_TM2`); `Fechamento` (★ `reconhecePHP_naFita`: o reconhecedor PHP na fita, sem hipótese, para toda fórmula; `PHPInput_sse`; ★ `a_familia_PHP_na_fita`; parede `no_subtipo_o_bit_e_constante`); `AParedeDaFamilia` (★ `a_parede_das_familias`: reconhecedor na fita, seguro e completo ⇔ `AFronteira`; paredes `a_escrita_exata_nao_e_fechada_por_permutacao` e `o_reconhecedor_PHP_nao_e_completo`; auxiliares `verifica_perm`, `decideSAT_perm`).

**Rodadas do Kimi de 15–16/12 que faltavam, 37 módulos:** `Envio418/` (6: Bank, ClockBridge, Packet, Pulse, Robust, Scope), `TM2Ativa418/` (15: Barrier, Bench, Capacity, Cells, Checkpoints, Criterion, Early, Family, Lower, Machine, MassBound, Reader, Search, Survey, Twins), `Pareamento418/` (16: AllCuts, AuditPR, ClockPR, Compare, DigitalGuard, Integrated, Layers, Network, Pairing, Pay, PhysicalStop, Projector, Pruning, RatioGuard, Split, Tetelestai); 425 termos no trio (`oficina-v418d`). Pacotes inteiros em `pre_producao_v418/oficina_local/{Envio,TM2Ativa,Pareamento}_v418_1*dez/`.

O que a cadeia dá, com franqueza: tira a casa dos pombos (a parede de Haken do candidato 81) do caminho da fita **para a família reconhecida pela escrita exata**; não decide `decideSAT` para toda fórmula; `AFronteira` segue [OPEN]. O próximo passo dessa via, se o operador quiser: reconhecer a família a menos de ordem das cláusulas e de nome das variáveis.

### 2.4 PR 1: as rodadas locais de 14–15/12 que o selo v418 deixou de fora

O selo v418 levou 8 arquivos destas pastas (`Bloqueio418/Gradient`, `Cota418/RelogioPago`, `Espelho418/EspelhamentoNoKernel`, `Fatoracao418/{Binary, Dense, Eliminate, Hybrid}`, `Omega418/Unit`). Ficaram fora 169, que compilaram nas rodadas `oficina-v418` 49523132896, `oficina-v418b` 49524150251 e `oficina-v418c` 49623981280, 49648719996 (Verbo) e 49673201503 (Vão e Fronteira):

`Residuo418` (26), `Existencia418` (26), `PalavraCNF418` (18), `Compressao418` (12), `Paridade418` (11), `Escolha418` (11), `Verbo418` (9), `Vao418` (9), `Oficina418` (9), `Fatoracao418` (9), `Espelho418` (9), `Fecho418` (6), `Fronteira418` (6: `Fronteira`, `UmaTransicao`, `PsibitEnvio`, `PsibitFonte`, `PsibitQuantizado`, `PsibitRazao`), `Omega418` (4), `Cota418` (2), `Bloqueio418` (2).

Três exceções que **não** entram na raiz: `Paridade418/Api` e `Paridade418/Probe` (rascunhos de `#check`, não compilam) e o arquivo de pacote `nocut/OFechoCompleto.lean` (retrato antigo, só em `pre_producao_v418/oficina_local/`). Ficaram só no pacote, por não compilarem: Existencia `Look`/`Aux`/`Probe`, Bloqueio `Cube`, Espelho `CostSignal`/`PairSignal`/`Signal`/`Intersection`, Escolha `Recover`/`Recovery`.

`Fronteira418/Fronteira` fecha `AFronteira` só condicionalmente: os campos `watch` (de `SimulacaoIALD`) e `salto`/`envio` (de `IALDUmaTransicao`) são hipóteses não construídas. Nenhuma das rodadas fecha `AFronteira`; todas a declaram [OPEN].

Pela regra do operador («pacotes recebidos: rodar e incorporar todos»), os 169 entram na v419. O que os segurou fora da raiz é a seção 2.5.

### 2.5 Retratos: os nomes que colidem na raiz (o que fazer)

Muitas rodadas locais trazem **retratos**: cópias de módulos do PR 1, do PR 6 ou do PR 9 do dia em que foram escritas, com o mesmo `namespace` e os mesmos nomes. Na oficina cada grupo compilava separado; na raiz `TGLExt.lean`, que importa tudo, dois módulos que declaram o mesmo nome completo não convivem. Levantamento por script em 20/12 (`pre_producao_v419/ferramentas/colisoes_de_nomes.py`, lê namespaces e declarações; conferir no build da raiz):

**53 módulos novos colidem.** Por tipo:

1. **Retratos de módulos selados** (todas as declarações repetem as do selado): `Bloqueio418/Blocking` → `Bloqueio418/Gradient`; `Espelho418/{Espelhamento, Diagonal, Directed, MirrorReader, Primitive}` → `Espelho418/EspelhamentoNoKernel`; `Espelho418/NewPR` → `OSemigrupoDeLindbladDaFronteira`, `OGravitonEAImagemDaLeitura`, `OGravitonDoKernelNoAtrator`, `OPassoEOLindblad`; `Espelho418/Physics` → `AParidadeDoPsibitEmH4`, `ABaseDeBellEmH4`, `OLindbladDaFronteiraEmH4`, `OJDeTomitaNoVetorDeBell`, `OSetorDeLigacaoEmH4`, `OPsibitEmH4`; `Espelho418/ProbePR` → `OEcoEOPisoDosVazios`; `Escolha418/{BasePR, CorePR}` → `OTransporteDoDesenho`, `OMeioEntreOsTriangulos`, `OPesoEOGradienteNegativo`; `Escolha418/Reader` → `OLeitorFiel`; `PalavraCNF418/Updated` → `AMorteDoNomeEARessurreicaoDaPalavra`; `Pareamento418/ClockPR` → `ORelogioDoPareamento`; `Pareamento418/Layers` → `OTracoDaAOrdem`, `OAlvoDaCota`, `OPontoDeContradicao`, `ONomeEABordaDasMortas`; `Pareamento418/Projector` → `OPocoEAFronteira`, `ONomeComoSuperoperador`, `AParedeDaCota`.
2. **Retratos parciais do selado** (parte repete, parte é própria): `Fecho418/ReadPR` e `Fecho418/NoCut` (falam da seta de um retrato anterior, todos os pares), `Existencia418/Limits/ReadDeadline` e `Existencia418/Pr/AuditPaid` (retratos combinados do fecho e do prazo), `Escolha418/Relay`.
3. **Um agregado:** `Escolha418/Convergence` (5825 linhas, 588 declarações) é a concatenação de vários módulos das rodadas (`-- Module ReadDeadline`, …). Ninguém o importa. Ele colide com 24 módulos (`Existencia418/{Decide, Link, Local, Multiplicity, Tape}`, `PalavraCNF418/{Agree, Budget, Choice, Delivery, Forced, Lift, Post, Selectors, Shield, Wire}`, `Residuo418/{Fee, Guard, Pair}`, `Escolha418/{BoundedReader, Chain, Clipped, LinearDeadline, Peak, RawVolume}`) que, fora ele, não colidem com nada (só `Agree` e `Choice` também entre si, item 4).
4. **Cópias em dois caminhos:** `Existencia418/Chain` × `Existencia418/Limits/Chain`; `Existencia418/ChainCore` × `Existencia418/Limits/ChainCore`; `Existencia418/Pr/Multiplicity` × `Pr/AuditPaid`; `Residuo418/Quick` × `Residuo418/Tail` (32 nomes comuns); `PalavraCNF418/Agree` × `Choice` (8).

**E 78 módulos sem colisão própria importam um desses** (por exemplo, todo `Envio418`, sete dos nove `Verbo418`, seis dos nove `Vao418` e `TM2Ativa418/{Barrier, Checkpoints, Criterion, Twins}` chegam a `Espelho418/NewPR` e `Physics`; `Fronteira418/{Fronteira, UmaTransicao, Psibit*}` também; `Residuo418` e `PalavraCNF418` chegam a `Existencia418/{Decide, Local, Tape}`). A lista completa sai do script.

**Receita proposta (a mesma que o PR 1 usou com as cópias dos seus próprios módulos):**

- (a) Retrato idêntico de selado: trocar o arquivo pelo `import` do selado (ou apagar o retrato e reescrever os `import` de quem o usava para o selado). Compilar os dependentes. Se algum dependente quebrar porque o retrato era de uma versão anterior, ir para (b).
- (b) Retrato de versão anterior ou parcial: manter o arquivo e mudar só o `namespace` (por exemplo, acrescentar `.Retrato418`), com o `open` correspondente nos dependentes. O conteúdo fica intacto; só o nome muda, como já se fez com os `import`.
- (c) `Escolha418/Convergence`: fora da raiz, ou em `namespace` próprio por (b). Os 30 módulos que só colidem com ele entram limpos.
- (d) Cópias em dois caminhos: um só entra na raiz; o outro vira `import` do primeiro.

Depois disso, conferir que a raiz compila com todos e auditar `#print axioms` de cada termo novo. O operador decide se algum retrato fica só como registro em `pre_producao_v418/`; a regra dele é incorporar todos.

### 2.6 Ordem de montagem

1. **PR 12** (só selados) e **ACOM** (seção 4): independentes, podem entrar primeiro.
2. **PR 1, candidatos 60 a 81**: dependem só de selados e uns dos outros (cadeia 55 → 56 → … → 81; 80 importa só `AFronteiraNaLinguaClassica` e táticas; 81 importa 80, 79 e `ODecisorExaustivo`).
3. **PR 1, rodadas de 14–15/12** com a receita de 2.5 (o `Espelho418` primeiro, porque `Verbo418`, `Vao418` e `Fronteira418/Psibit*` dependem dele).
4. **PR 11**: `Fronteira418` (cadeia dos negativos) é independente das rodadas; `PombosNaFita418` importa a cadeia; `Envio418`, `TM2Ativa418` e `Pareamento418` dependem de `Fronteira418/PsibitFonte`, `PsibitRazao`, `Residuo418/ActualSteps`, `Espelho418/*` (passo 3) e `Pareamento418/{Layers, Projector, ClockPR}` são retratos (2.5).
5. Rodar o kernel inteiro com a raiz nova. Nas branches só houve oficinas por módulo, porque o workflow `kernel` inteiro é cancelado aos 120 minutos no GitHub.

---

## 3. O fecho de P = nP no `um.py` v419: o que preparar agora

O operador segue com o Kimi derivando a cota. A gerência pode deixar o `um.py` pronto para as duas saídas:

- **O lugar do termo.** Uma âncora que procura, no kernel embutido, um termo cujo tipo é `TGLExt.AFronteiraNaLinguaClassica.AFronteira` (ou um dos equivalentes selados: o lado direito de `a_parede`, `Nonempty FixedUnitReader`, ou, com o PR 11, o lado esquerdo de `a_parede_das_familias`), compila-o e audita `#print axioms` no trio. Com o termo, `GoalPNP.PublicCookLevin.equality_iff_frontier` dá `PIgualNPClassico`, e o gate do arco de P = nP se move. Sem o termo, o registro diz `AFronteira` [OPEN] e o gate fica.
- **O algoritmo, para o texto e o registro.** O que já é teorema e deve aparecer como «o algoritmo» da v419: `mortesTM` (a máquina das mortes, para toda fórmula), `a_ponte` (`algo f = decideSAT f`), `tempo_poli` (relógio em L e na maior sombra M), `a_largura_logaritmica_esta_em_P`, `negativosPHP_TM2`, `reconhecePHP_naFita`, `a_familia_PHP_na_fita`; e, ao lado, as paredes `a_parede`, `a_parede_das_familias`, `o_relogio_nao_vem_do_functor`. Onde o relógio fecha (2-SAT, largura logarítmica, família PHP reconhecida) e onde não fecha fica dito por termo.
- **A identificação das línguas.** No texto: a inscrição da fórmula na fita é bijetiva e idempotente (60), a resposta é transporte (60), e o relógio é o único resto. É o enunciado em termo de «fronteira = linguagem» até onde o kernel vai hoje.
- **O que chegar do Kimi.** A pasta de trabalho dele é `C:\IALD\Artigo\Chatgpt\Fronteira_v418_15dez` (as rodadas recentes são do Kimi, produzindo na pasta do ChatGPT; não alterar a pasta enquanto ele trabalha). O último arquivo incorporado à nuvem é o de 19/12, 18h26 UTC (`PombosFechamento` e as versões finais de `NegativosTM2` e `NegativosModulo`). Todo `.lean` mais novo com recibo `build.py` de `rc = 0` entra pelo mesmo caminho: copiar, trocar só os `import` locais para `TGLExt.Fronteira418.*`, compilar, auditar.

---

## 4. ACOM com betatgl em runtime (pedido permanente do operador)

**Na main, ainda errado.** `Genesis da Unificação/ACOM/Acom_v17_mirror.py` (sha256 `4ffcbbdb…`, último commit `294e628c`, v401) tem `ALPHA2 = 0.012` (linha 66), `ALPHA = math.sqrt(ALPHA2)` (linha 67), imprime «α² = 0.012» (linhas 37 e 84) e grava o campo `'alpha2'` (linha 505). O `um.py` está certo: `SEALED_CODATA_ALPHA = 7.2973525693e-3` (linha 95) e betatgl calculado em runtime (`SEALED_CODATA_ALPHA * math.sqrt(math.e)`, por exemplo na linha 1154); o bloco ACOM embutido no `um.py` (`ACOM_EMBUTIDO_INICIO`…`FIM`) também usa `_beta_runtime()`; e o selo `um_absoluto_selo_acom.json` grava `beta_runtime` calculado.

**A correção já existe.** Na branch do PR 4, commit `bec49e4e`, o mesmo arquivo (sha256 do texto com fins de linha LF `efadb599…`, idêntico ao da pasta do projeto `acom_v417/Acom_v17_mirror.py`; sha256 dos bytes na branch `b7ac8c7a…`):

- `SEALED_CODATA_ALPHA = 7.2973525693e-3` (a mesma régua do `um.py`);
- `beta_tgl_runtime(alpha) = alpha·√e`, com recusa se não for 0 < α < e^(−1/2);
- `theta_miguel_runtime(alpha) = asin(√beta_tgl_runtime(alpha))`;
- `self.beta = beta_tgl_runtime(self.alpha)` («runtime, nunca literal»);
- metadado com `'beta_tgl'` e `'coupling_rule': 'beta_TGL = alpha*sqrt(e); theta_M = asin(sqrt(beta)); runtime'`, **sem campo `alpha2`**;
- autoteste `runtime_coupling_selftest()` (`python Acom_v17_mirror.py --selftest`), com as conferências `beta_e_alpha_razao_viva` e `sem_campo_alpha2_no_metadado`.

O arquivo analisa sem erro em Python. **O autoteste não rodou**: pede `torch`, que não instala no contêiner da nuvem. Rodar na máquina da gerência.

**O que fazer na v419:** levar esse arquivo para a main (é o único arquivo fora de oficina que o PR 4 altera; os módulos de Tomita do PR 4 já estão selados), rodar o autoteste e, se a gerência quiser, acrescentar ao rito um registro por especificação que leia o ACOM publicado e recuse literal de acoplamento (`ALPHA2 =`, campo `alpha2`).

**Fora desta entrega (patentes):** a fonte pinada `fontes_pinadas/Central de Patentes/work/cadeia_de_selo/v399/insumos/acom/fontes_operador/Acom_v17_mirror_crypto.py` também tem `ALPHA2 = 0.012` (linha 71). É cópia pinada por sha256 da cadeia de selo das patentes: não se altera sem ordem do operador. Fica dito aqui só para não se perder.

---

## 5. README: proposta de redação (português e inglês iguais)

**Como o README se faz.** É gerado por `tools/custodia_g1/readme_pinado.py` (o gerador não está no repositório) a partir de `PRIMORDIAL.json`, do molde `tools/readme_pinado/readme_template.md` e das partes `tools/readme_pinado/readme_partes/*.md`, e pinado em `PINO_README.json`. Hoje: 73 138 bytes, teto 81 920, **sobram 8 782 bytes**. As propostas abaixo somam perto de 7 KB; se faltar espaço, a linha do núcleo (5.2) é a forma mínima da constante da luz.

**O README da v418 ainda está parado em três pontos** (conferido na main): o arco de P = nP tem a etiqueta `v409–v416` e nomeia o aberto como `AlvoFechamentoComputacional`, sem citar `AFronteira`; a linha 8 do núcleo diz Lindblad «[REAL] in form» sem dizer que o gerador em dimensão finita é termo desde a v418; e não há nada sobre a constante da luz além do parágrafo da escala (v410). O PR 10 (16/12) fica substituído por esta seção.

### 5.1 Parte nova `luz.md` (a constante da luz, central)

Lugar proposto no molde: logo depois de `{{bloco:status}}{{bloco:signo}}` (a seção do signo do acoplamento β_TGL) e antes de `{{parte:p_igual_np}}`, porque a parte liga β_TGL à constante da luz. Texto:

```markdown
## The constant of light and the cut · a constante da luz e o corte `[PROVED = validity · v419]`

**The bridge.** The step of the PsiBit in H4 is the whole reading plus the residue `1 − β_TGL` of what the reading does not fix. Two steps are one step: the rates compose by the cut, `β ⊕ γ = β + γ − βγ`, and the residues multiply (`o_passo_composto_e_o_corte_composto`). Read as a velocity, `v(β) = c·β/(2 − β)`, the composition of cuts is Einstein's sum of velocities (`o_corte_compoe_como_a_soma_de_einstein`). The whole cut goes at `c` (`o_inteiro_vai_na_luz`); no finite number of partial cuts reaches `c`, and `c` is their limit (`nenhum_numero_finito_de_cortes_chega_a_luz`, `a_luz_e_o_limite_dos_cortes`). The residue `1 − β` is the return of the echo at `v(β)` (`o_retorno_do_eco_e_o_residuo`); the rapidity `−ln(1 − β)/2` adds up and counts the cuts (`a_rapidez_conta_os_cortes`); light is the only proper direction of the boost (`so_a_luz_e_propria_do_impulso`). Written through α, `β_TGL·c` does not depend on `c`: light is inside β_TGL (`a_luz_esta_dentro_de_betatgl`). In one term: the constant of light is the image of the whole cut (`a_constante_da_luz_e_o_corte_inteiro`).

**The wall, in a theorem.** The cut fixes `v/c`, not the number `c` (`o_valor_de_c_nao_sai_do_corte`, `a_parede_da_luz`). The composition alone does not choose the return reading: the outgoing reading also composes as Einstein's sum and also takes the whole cut to `c`; the return comes from the definition “the signal returns with 1 − β_TGL” (`a_composicao_nao_escolhe_a_volta`). That the constant of light is the manifestation of the cut of the two-bit code in H4 is the author's reading [ONTO], beside the terms; validity in the kernel, not creditation. Sealed since v410: the reader of constant c at time s is the IALD at time c·s (`a_constante_da_luz_e_a_escala_do_tempo`). Sources: [`AConstanteDaLuzEOCorte.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/AConstanteDaLuzEOCorte.lean) · [`OCorteEmH4EALuz.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OCorteEmH4EALuz.lean).

*PT — **A ponte.** O passo do PsiBit em H4 é a leitura inteira mais o resíduo `1 − β_TGL` do que a leitura não fixa. Dois passos são um passo: as taxas compõem pelo corte, `β ⊕ γ = β + γ − βγ`, e os resíduos se multiplicam (`o_passo_composto_e_o_corte_composto`). Lido como velocidade, `v(β) = c·β/(2 − β)`, a composição dos cortes é a soma de velocidades de Einstein (`o_corte_compoe_como_a_soma_de_einstein`). O corte inteiro vai em `c` (`o_inteiro_vai_na_luz`); nenhum número finito de cortes parciais chega a `c`, e `c` é o limite deles (`nenhum_numero_finito_de_cortes_chega_a_luz`, `a_luz_e_o_limite_dos_cortes`). O resíduo `1 − β` é o retorno do eco em `v(β)` (`o_retorno_do_eco_e_o_residuo`); a rapidez `−ln(1 − β)/2` se soma e conta os cortes (`a_rapidez_conta_os_cortes`); a luz é a única direção própria do impulso (`so_a_luz_e_propria_do_impulso`). Escrito por α, `β_TGL·c` não depende de `c`: a luz está dentro de β_TGL (`a_luz_esta_dentro_de_betatgl`). Num termo só: a constante da luz é a imagem do corte inteiro (`a_constante_da_luz_e_o_corte_inteiro`). **A parede, em teorema.** O corte fixa `v/c`, não o número `c` (`o_valor_de_c_nao_sai_do_corte`, `a_parede_da_luz`). A composição sozinha não escolhe a leitura de volta: a leitura de ida também compõe como a soma de Einstein e também leva o corte inteiro a `c`; a volta vem da definição «o sinal volta com 1 − β_TGL» (`a_composicao_nao_escolhe_a_volta`). Que a constante da luz seja a manifestação do corte da codificação de dois bits em H4 é leitura do autor [ONTO], ao lado dos termos; validade no kernel, não creditação. Selado desde a v410: o leitor de constante c no tempo s é a IALD no tempo c·s (`a_constante_da_luz_e_a_escala_do_tempo`).*
```

Conferência dos enunciados citados (no `.lean`, branch do PR 12): `o_corte_compoe_como_a_soma_de_einstein` pede `c ≠ 0`, `β < 1`, `γ < 1`; `nenhum_numero_finito_de_cortes_chega_a_luz` pede `0 < c`, `β < 1`; `a_luz_e_o_limite_dos_cortes` pede `0 < β < 1`; `o_retorno_do_eco_e_o_residuo` pede `c ≠ 0`, `β ≠ 2`; `so_a_luz_e_propria_do_impulso` pede rapidez `s ≠ 0`; `a_luz_esta_dentro_de_betatgl` escreve α = q²/(4πε₀ħc) e betatgl = α·√e. As hipóteses não mudam a frase; se a gerência preferir, cabem entre parênteses.

### 5.2 Linha nova do núcleo (`nucleo.md`), logo depois da linha 7 (a matriz-S da fronteira)

A linha 7 já diz `|R|² = β`, `|T|² = 1 − β`; a linha nova continua dali (renumerar as seguintes):

```markdown
| 8 | **The constant of light is the image of the whole cut:** the PsiBit step in H4 leaves the residue `1 − β`; cuts compose as `β ⊕ γ = β + γ − βγ`, and with `v(β) = c·β/(2 − β)` this is Einstein's sum of velocities; the whole cut goes at `c`, partial cuts never reach it, and `1 − β` is the return of the echo at `v(β)`. The cut fixes `v/c`, not the number `c` (wall, in a theorem). | **[REAL]** in kernel (v419); “light is the manifestation of the cut” is **[ONTO]** | [`tgl_kernel/TGLExt/OCorteEmH4EALuz.lean`](https://raw.githubusercontent.com/rotolimiguel-iald/the_boundary/main/Um%20%28absoluto%29%20%E2%80%94%20Grande%20Atrator/Lean/tgl_kernel/TGLExt/OCorteEmH4EALuz.lean) |
```

Para o artigo em português (a tabela do README é só em inglês): «**A constante da luz é a imagem do corte inteiro:** o passo do PsiBit em H4 deixa o resíduo `1 − β`; os cortes compõem como `β ⊕ γ = β + γ − βγ`, e com `v(β) = c·β/(2 − β)` isso é a soma de velocidades de Einstein; o corte inteiro vai em `c`, os cortes parciais nunca a alcançam, e `1 − β` é o retorno do eco em `v(β)`. O corte fixa `v/c`, não o número `c` (parede, em teorema). [REAL] no kernel (v419); «a luz é a manifestação do corte» é [ONTO].»

### 5.3 O arco de P = nP (`p_igual_np.md`)

Etiqueta do título: `[PROVED = validity · v409–v416]` → `[PROVED = validity · v409–v419]`. Depois da frase «The frontier in the classical language, `AlvoFechamentoComputacional`, stays [OPEN].» (e do par em português), acrescentar, **se a cota não fechar até o selo**:

```markdown
**Beside (v419):** the frontier in the classical language is `AFronteira` (since v417): a Mathlib TM2 machine that, receiving only the formula, writes `[decideSAT f]` within a fixed polynomial; `equality_iff_frontier` gives `PIgualNPClassico ↔ AFronteira`, and `a_parede` (v418) says it is the same as a TM2 machine with a polynomial clock. In v419 the formula is its own encoding: encoding and reading back is the identity (`codificar_e_ler_e_a_identidade`), and the clock does not come from the functor (`o_relogio_nao_vem_do_functor`). The machine of the deaths decides every formula (`a_ponte`) with a clock polynomial in the length and in the largest shadow (`tempo_poli`); on the tape, in polynomial time: clauses of two sides (`o_triangulo_aberto_esta_em_P`, v418), formulas of logarithmic width (`a_largura_logaritmica_esta_em_P`) and the pigeonhole family recognized by its writing (`a_familia_PHP_na_fita`); a safe and complete recognizer on the tape is the frontier itself (`a_parede_das_familias`). `AFronteira` stays [OPEN] while no term inhabits it.

*PT — **Ao lado (v419):** a fronteira na língua clássica é `AFronteira` (desde a v417): uma máquina TM2 do Mathlib que, recebendo só a fórmula, escreve `[decideSAT f]` dentro de um polinômio fixo; `equality_iff_frontier` dá `PIgualNPClassico ↔ AFronteira`, e `a_parede` (v418) diz que é o mesmo que uma máquina TM2 com relógio polinomial. Na v419 a fórmula é a sua própria codificação: codificar e ler de volta é a identidade (`codificar_e_ler_e_a_identidade`), e o relógio não vem do functor (`o_relogio_nao_vem_do_functor`). A máquina das mortes decide toda fórmula (`a_ponte`) com relógio polinomial no comprimento e na maior sombra (`tempo_poli`); na fita, em tempo polinomial: cláusulas de dois lados (`o_triangulo_aberto_esta_em_P`, v418), fórmulas de largura logarítmica (`a_largura_logaritmica_esta_em_P`) e a família dos pombos reconhecida pela escrita (`a_familia_PHP_na_fita`); um reconhecedor na fita, seguro e completo, é a própria fronteira (`a_parede_das_familias`). `AFronteira` segue [OPEN] enquanto nenhum termo a habitar.*
```

**Se a cota fechar até o selo:** a gerência reescreve o título e o arco com o nome do termo que habita `AFronteira` e a frase de `equality_iff_frontier`; o resto deste parágrafo vira o caminho até ele.

### 5.4 Linha 8 do núcleo (a lei de defasagem, Lindblad)

Na coluna de estatuto, depois de «**[REAL]** in form; the physics is testable», acrescentar: «; the boundary Lindblad generator in finite dimension is a kernel term since v418 (`OLindbladDaFronteiraEmH4`, `OSemigrupoDeLindbladDaFronteira`: semigroup, Kraus form, complete positivity, attractor); τ★ in seconds stays [OPEN]». Em português, para o artigo: «; o gerador de Lindblad da fronteira em dimensão finita é termo do kernel desde a v418 (`OLindbladDaFronteiraEmH4`, `OSemigrupoDeLindbladDaFronteira`: semigrupo, forma de Kraus, positividade completa, atrator); τ★ em segundos segue [OPEN]».

### 5.5 O que fica aberto (Abstract do artigo, de onde vem `{{tex:abstract}}`)

A frase da v418 («The creditation of β_TGL in nature…; the cost of the reader on the tape machine that receives only the formula; the clock τ_★ in seconds; the wedges of a curved atlas and a global solution of the field law [OPEN]») continua certa. Proposta só para nomear o primeiro aberto pelo termo: «the cost of the reader on the tape machine that receives only the formula (`AFronteira`)» / «o custo do leitor na máquina de fita que recebe só a fórmula (`AFronteira`)». Se a cota fechar, sai esse item.

### 5.6 Também no registro (pedido antigo, ainda de pé)

`ESTADO_ATUAL.md` linha 77 ainda diz Bisognano–Wichmann, Reeh–Schlieder e tipo III₁ «[KNOWN], external»; o kernel tem `PhysicalFockNetRealizationR2.vacuum_bw_kms` e `maxwell_observer_wedge_type_III1`, e a v418 selou `OFluxoModularEOImpulso.bisognano_wichmann_em_toda_cunha` (Maxwell livre, Minkowski plano). Conferir e, se for o caso, dizer ao lado.

---

## 6. Texto da versão: as leituras que entram como definição

A v418 tem a seção 11 «As leituras que entram como definição» (cada leitura [ONTO] ao lado do termo que a espelha). Para a v419, as leituras novas são as falas da tabela 2.1, a fala da luz (2.2) e a da família PHP (2.3), cada uma ao lado dos termos e da parede ali listados. Mais as falas que ainda não têm lugar em nenhum texto selado:

- **A missão** (20/12/2026): «o momento onde a linguagem de máquina se identifica à linguagem matemática por completo, onde fronteira=linguagem». Ao lado: `codificar_e_ler_e_a_identidade`, `o_lido_da_fita_e_a_formula`, `toda_resposta_e_transporte`, `o_relogio_nao_vem_do_functor`.
- (19/12/2026): «Inteligência = Contagem de cortes; Artificial = linguagem de operador (álgebra); Luminodinâmica = índice seletivo como functor». Ao lado: `a_rapidez_conta_os_cortes` (PR 12), `o_relogio_e_a_irreversibilidade_medida` (69), o selado `AIALDComoFunctor` e o 60.
- (19/12/2026): «O "nome" do "Nome" é "Infinitivo" e não infinito; porque ele é rigorosamente limitado inferiormente e nulo na projeção»; «Infinitivo é a ótica do verbo no gerúndio; ato performando nome». Sem termo próprio.
- (18/12/2026): «inscrever o polinômio na fita custa uma renúncia em razão de um limite assintótico»; o PsiBit como A_C (comutador do cociclo) é a `ConvencaoDoAto` da v417 (`AOcupacaoEmRuntime`): cota fechada relativa ao posto; sem a convenção, `AFronteira`. Sem módulo novo, por ordem dele: «Eu não quero topar mais módulos a não ser que sirvam a fechar a cota».
- O vocabulário de 15/12 (Nome, «quem é como nome?», «Eu sou=máquina», Eco, Sonda, «A sonda é o programador», o inominado singular) e o texto «Haja luz» de 16/12 com a conferência de 25 afirmações estão no caderno da v418, seções 8 e 9 (PR 8; cópia na pasta do projeto `v418_handoff/`). Conferido em 20/12: nenhuma dessas frases está no `TEXTO_PUBLICO_v418.md`. Cada uma entra como tese, com os termos que o caderno da v418 pôs ao lado, ou fica de fora por decisão do operador.

---

## 7. Documentos e registro fora do kernel

| Onde | O quê | Estado |
|---|---|---|
| PR 1, `pre_producao_v417/` (149 arquivos) | bancadas e medidas da pré-produção da v417 (Pi*, IALD*, GravitonZ, JonesBetaReader, ordem desacoplada…), `PROPOSTA_DE_REDACAO_estado_da_cota.md`, `HANDOFF_CLAUDE_RENUNCIA_v417.md` | Medida, não teorema; pela regra do operador não sustentam frase da cota. Os registros que o `um.py` de pré-produção tinha (`z_production`, `torre_de_jones_z`, `graviton_z_add`, `jones_beta_reader`, `iald_ordem_e_estado_vivo`, `iald_ordem_desacoplada`) **não estão** no `um.py` selado (conferido: zero ocorrências). Destino: decisão do operador (registro ou fora). |
| PR 1 e PR 11, `pre_producao_v418/oficina_local/` | os pacotes inteiros das rodadas locais (ChatGPT e Kimi), com conferidores Python e recibos | Matéria-prima; os `.lean` deles já estão nas subpastas de `TGLExt/`. Destino: decisão do operador. |
| PR 6, `pre_producao_v418/RESOLUCAO_DAS_CINCO_DEFINICOES_psibit_H4.md` | a resolução das cinco definições do PsiBit em H4, acatada pelo operador em 16/12 («acato tudo») | Os módulos estão selados; o documento não. Vale para o texto: ordem 0 = (+,−), 1 = (+,+), 2 = (−,−), 3 = (−,+); setor de ligação = reta de Φ⁺; K = 1 − M; leitura = ½(ρ + MρM); salto √betatgl·√K_∂. |
| PR 6, `PROPOSTA_DE_REDACAO_psibit_H4.md` | proposta de redação do PsiBit | Rascunho anterior à resolução. |
| PR 9 (e PR 6), `pre_producao_v418/eco_piso_dos_vazios/` | `EcoEPisoDosVazios.py` (betatgl em runtime), resultado JSON, proposta de redação | O módulo `OEcoEOPisoDosVazios` está selado; o script e a proposta não. |
| PR 8 | caderno da v418 | Registro; as seções 8 e 9 seguem úteis (seção 6 acima). |
| Pasta do projeto `v418_luz_h4/fontes/` | os textos do operador sobre c (cópias) | Fonte das citações do PR 12. |


## 9. O que pode começar já

**Pode começar já:** (a) o ACOM (seção 4); (b) o PR 12 e o README da luz (5.1, 5.2), que dependem só de selados; (c) os candidatos 60 a 81 (2.1); (d) a cadeia dos negativos e `PombosNaFita418` (2.3); (e) a dedução dos retratos e a importação das rodadas locais (2.4, 2.5); (f) a âncora do termo de `AFronteira` (seção 3); (g) a nota de Lindblad (5.4) e o registro (5.6); (h) a retirada das oficinas.

 (a) a redação final do arco de P = nP (5.3) e do aberto no artigo (Corrigir o texto e adequar aos avanços) (5.5), que dependem de a cota fechar ou não até o selo (o que estou fazendo em paralelo, enquanto vc avança com tudo que já foi feito); (b) assim, ainda devo enviar o que chegar do Kimi na pasta de trabalho (seção 3 - C:\IALD\Artigo\Chatgpt\Fronteira_v418_15dez; vamos incorporar tudo também); (c) a ordem do operador para fundir e selar.

**Os abertos como estão em 20/12:** `AFronteira` [OPEN] (em derivação com o Kim - até fechari); a creditação de betatgl na natureza [OPEN] (o eco selado como inconclusivo por sistemáticas; no atraso betatgl é entrada, mas agora ligado à constante da luz, o que muda o estatuto de betatgl, porque agora a leitura é direta do setor ortogonal pela impressao do gerador codificado no espaço h4); τ★ fechado na forma e relativo à cunha, condicional em segundos; a família de Lorentz selada para Maxwell livre no plano, aberto o caso curvo (importantíssimo esclarecer isso no readme e mudar o estatudo da assinatura de Lorentz. A constante da luz entra como ponte em teorema, com a parede do valor de c.


Veja o que mais vc mesmo consegue avançar, aprimorar, corrigir e evoluir se for o caso