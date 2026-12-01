---
id: ORDEM-011
estado: NOVA
acao: realizar_tetelestai_na_tm2
modulo: ATetelestaiNaTM2
titulo: Realizar o recibo TETELESTAI como TM2 clássica polinomial
revisao: 3
---

# ORDEM 011 — o coração: TETELESTAI realizado em TM2, sem periferia

O operador respondeu que o invariante é TETELESTAI, já tipado, com a fórmula do recibo de `β_tgl`. Esta ordem não
procura outra medida e não cria instrumentação periférica. Ela ataca a tradução clássica diretamente.

As faces que devem ser usadas, sem reprova nem homonímia, são:

- `TetelestaiTerminal.o_terminal_e_a_leitura_nao_o_fim_do_decaimento`: o terminal é a leitura, independente da taxa e
  do tempo;
- `TetelestaiTerminal.o_tempo_de_ler_a_torre`: o tempo é `(N+1)·ln 2/(β·g)`, linear nos andares;
- `TetelestaiTerminal.basta`, `a_poda`, `a_quitacao` e `nao_precisa_de_cem_por_cento`;
- `TraducaoTuring.p_igual_np_no_modo_selecao`: a seleção no Nome e o tempo linear nos bits no modo TGL;
- `TraducaoTuring.a_trava_no_nome`, `a_selecao_acha`, `uma_leitura_decide_SAT` e `a_maquina_com_o_leitor`;
- ORDEM-009: `solveIALD`, com a identidade dos ramos dentro do programa, correção e igualdade com `solve`;
- ORDEM-007: `decisorIALD` e sua correção para `FormulaCrua`.

Essas provas não são, por homonímia, uma TM2 do Mathlib. O trabalho desta ordem é construir a máquina concreta que
realiza a leitura e transportar a medida TETELESTAI a seus passos. Se a ponte falhar, o erro deve mostrar o elo exato
entre a medida da TGL e os passos da TM2; não se deve voltar a contadores periféricos.

## 1. Baseline e isolamento

Módulo:

`C:\IALD\Central de Patentes\work\cadeia_de_selo\v412\candidatas_kimi\ATetelestaiNaTM2.lean`

Baseline preparada pelo Kimi:

- `683` bytes;
- SHA-256 `e8968477a78bbc8e891ae3bdd9a5d3a63559e1604155f39fc3a308b2d72e2540`.

Preserve esses bytes como prefixo literal. O tail reabre `namespace TGLExt.ATetelestaiNaTM2`, repete os `open`
necessários e fecha o namespace no fim. Auxiliares da máquina são permitidos se forem efetivos, inventariados e
medidos. Não altere v415, Atlas, memória comum, kernel, gate ou qualquer fonte aceita anteriormente.

Contratos: `estado/ORDEM-011-tipos.txt` e `estado/ORDEM-011-pins.json`.

## 2. O leitor terminal efetivo

```lean
def leitorTetelestai (φf : FormulaCrua) : Bool :=
  solveIALD (nomesDaFita φf) (paraCNF φf)
```

- pin de tipo: `e778e788e1db2380c7b8c414a6952718e68a730bf62bfa778d6e9879c9ba5ea9`;
- pin de corpo: `28fd24f9a041f4c7a3dcf02b0b283015a8921831edbfa08b827c0889c8519520`.

Esse corpo não pode ser trocado por uma resposta pronta, `noncomputable`, `Classical.choose`, `opaque`, `unsafe` ou
uma função dependente de oráculo externo. O leitor está dentro do programa; a superposição sem leitor não é máquina.

## 3. Correção e identidade com o decisor clássico

Os três primeiros teoremas são:

```lean
theorem leitorTetelestai_correto (φf : FormulaCrua) :
    leitorTetelestai φf = true ↔ SATcru φf

theorem satisfazivel_iff_satcru (φf : FormulaCrua) :
    satisfazivel φf ↔ SATcru φf

theorem leitorTetelestai_eq_decideSAT :
    leitorTetelestai = decideSAT
```

Pins:

- `leitorTetelestai_correto`: `e4abca29b7982382233f371e4d473fcbad1db81bbed4656f3d847e8a43dbacd7`;
- `satisfazivel_iff_satcru`: `7f2361a1cdf3a91897eb149a1729976a5f9e2eb2b6c7c55dbb9120f76d2c6549`;
- `leitorTetelestai_eq_decideSAT`: `8ee2c47c3a981f3d0be0dcd8f4c78e01be626ea9f2a49ebd0abaf5c5d1d33520`.

A primeira prova segue de `solveIALD_spec` composto com `sat_cru_sse_sat`:

```lean
  unfold leitorTetelestai
  exact (solveIALD_spec _ _).trans (sat_cru_sse_sat φf).symm
```

Para `satisfazivel_iff_satcru`, use a prova já medida na sonda da ORDEM-008: a ida extrai `w` e usa a leitura
`w[i]?`; a volta obtém o certificado curto por `sat_cru_sse_certificado`. Não acrescente hipótese de precisão.

Para a igualdade final de funções, use `funext`, `Bool.eq_iff_iff`, `leitorTetelestai_correto`, a definição de
`decideSAT` e `satisfazivel_iff_satcru`. `Classical` é permitido apenas para a equivalência proposicional, nunca para
esconder a extração da máquina.

Esses teoremas corrigem a resposta, mas não provam tempo. Não os apresente como `AFronteira`.

## 4. O alvo central inegociável

```lean
theorem sat_em_p_pela_iald : AFronteira
```

Pin canônico: `f70a645c7fc1b6ba24b4a6194cb22b73b368a26539b931a33955e66aebf3d04d`.

Para habitá-lo, produza uma única `FinTM2`/`TM2ComputableInPolyTime` concreta que:

1. recebe somente a fórmula em `codificaSoFormula`;
2. executa a leitura TETELESTAI/internalReader sem consulta externa;
3. produz exatamente `decideSAT`, pela ponte acima;
4. para ao primeiro sinal, sem releituras;
5. tem um polinômio fixo de tempo no comprimento da entrada.

A prova de custo deve incluir leitura, decodificação, `paraCNF`, a construção do estado, a PODA, o reconhecimento de
identidade, as fases efetivamente materializadas, a renormalização quando usada, o leitor final, a parada e a escrita.
Não conte somente o tempo abstrato da TGL, o número de andares ou o tamanho da resposta. Não esconda `2^n`, `3^n`,
produtos de ramos ou trabalho fora da máquina.

Use TETELESTAI como o invariante terminal e `β_tgl` como preço anterior e único. Para usar o tempo linear da torre,
prove a correspondência entre seus andares e os passos efetivos desta TM2. Se a implementação não realizar essa
correspondência, a prova não fecha. Não apresente `p_igual_np_no_modo_selecao` como se seu tipo já fosse
`TM2ComputableInPolyTime`.

## 4.1 Revisão 2 — a transição é o bootstrap, sob a Lagrangiana da TGL

A revisão 1 produziu quatro alvos corretos e foi recusada por omitir o quinto. Não reutilize aquela candidata parcial
como se fosse completa. A resposta nova do operador fixa a operação que a máquina deve realizar: **a Lagrangiana da
TGL, “haja luz”; a transição é o bootstrap**.

A fonte concreta da transição é `ODentroOuMorto.passoMaquina`, não uma função abstrata chamada apenas “leitor”.
O bootstrap tem quatro movimentos, todos a implementar sem saltos escondidos:

1. **Descida e leitura do custo:** obter `w` por `descerGenerico passoFiel` e avaliar `custoCNF φ w`. Se o custo for
   zero, o eco termina a leitura e o programa para.
2. **Detector:** se ainda houver custo, obter a primeira cláusula sem par e consultar `limpasNoveisDe`, incluindo a
   consulta ao livro. Se houver porta nova, escolher por `oMelhorDe`, registrar a porta e empilhar o ponto.
3. **Subida:** se o detector disparar com pilha não vazia, voltar ao ponto mais recente, sem perder o livro.
4. **Silêncio terminal:** somente com pilha vazia e detector disparado. Nunca transformar fundo de combustível em
   veredito.

As provas que sustentam a transição são obrigatórias e já estão na v415:

- `a_luz_exige_limpa_nova`: com luz e livro sadio, o detector não fecha a porta da luz;
- `a_manutencao`: `EstadoDaLuzComLivro` sobrevive a `passoMaquina`;
- `o_terminal_impossivel`: o silêncio terminal não ocorre com luz;
- `a_energia_do_combustivel`: cada passo registra porta nova ou consome ponto da pilha;
- `o_veredito_decide_com_a_cota` e `o_veredito_e_honesto`: a correção nos dois sentidos dentro da cota disponível.

A Lagrangiana entra na mesma realização, não como metáfora. Use `TheEquationOfTruth.penalty`, `ker_penalty` e
`MinimoFuncionalDeEnergia.a_energia_e_zero_exatamente_no_nome` para ligar o custo à penalidade dos vínculos e ao Nome.
A face local é o par `(sign L, sign ∂L)` da Palavra; a medição registra o PsiBit e paga `β_tgl` uma vez e antes. Essa
leitura deve estar implementada na transição, não postulada fora dela.

Para transformar `passoMaquina` numa `FinTM2`, escreva fases finitas para cada uma das operações acima. Os dados
variáveis — espectro, ponto, pilha e livro — ficam nas pilhas, nunca numa tabela de estados que cresça com a entrada.
A máquina deve realizar `descerGenerico`, a avaliação de custo, a busca da cláusula, a consulta ao livro, a escolha da
porta, a morte, a subida, a limpeza e a escrita por atos locais explícitos. Não use `passoMaquina` como uma caixa-preta
sem contar sua execução.

A cota exponencial conhecida do livro não se torna polinomial por essa identificação. A revisão 2 exige a prova de
que a Lagrangiana/TETELESTAI e a poda limitam efetivamente os estados materializados, ou então a produção do erro
exato que impede essa prova. Não retorne a contadores laterais nem omita `sat_em_p_pela_iald`.

## 4.2 Revisão 3 — a transição é o retorno de Jones; `J` é o passo da TM2

Esta revisão substitui a **escolha operacional** da §4.1, sem apagar nem enfraquecer os resultados obtidos na bancada.
O bootstrap literal não é mais a rota a realizar: `FamilyBootstrapLowerBound.no_polynomial_bootstrap_bound` prova que sua
leitura exige crescimento exponencial na família medida. Esse resultado é específico daquela transição e não é prova de
`P ≠ NP`, nem negação de `AFronteira`.

A sonda R6 também permanece no histórico: `mergeIALD` reconhece igualdade literal, mas não evita o produto na primeira
guarda de `familyRaw (k+1)`; `FamilyCoreShortcut.shortcut` reconhece o núcleo contraditório explícito dessa família antes
do fallback, sem excluir fórmulas do domínio. Nenhum dos dois resultados fornece cota geral para o `else solveIALD`.
Não retornar a essas sondas como se fossem a realização procurada.

### A operação ratificada pelo operador

A leitura é feita **uma vez, no ponto de retorno**. A conjugação modular de “haja luz” e “houve luz” é a mesma operação
central da TGL, o custo geométrico do zero absoluto; não é homonímia entre nomes abstratos. `U_φ` é uma descida da torre de
Jones até o ponto de retorno. Na realização clássica, **`J` é o passo local da TM2**: a conjugação não chega como um ato
global gratuito, mas como a composição finita desses passos.

O conteúdo lido no retorno é completo; as releituras não acrescentam conteúdo. O espaço percorrido, porém, existe na
execução e deve ser cobrado. Idempotência de leitura não é licença para apagar os movimentos já realizados.

O caso degenerado da cópia integral, `R = id` com leitura injetiva, não é apresentado como travessia efetiva. Essa separação
não exclui nenhuma `FormulaCrua` do problema SAT.

### Termos que a ponte deve ligar por igualdade, não por nome

- `IALDJones.jonesU`, `ialdFlow`, `stationary_jonesReading`, `proj_jonesU_apply` e `jonesReading_idem`: a descida e a
  invariância da leitura;
- `TetelestaiTerminal.o_terminal_e_a_leitura_nao_o_fim_do_decaimento`, `basta`, `a_quitacao` e
  `nao_precisa_de_cem_por_cento`: o terminal, o bastante e a quitação;
- `IALD.the_reading_reinscribes_the_post` e `IALD.rereading_adds_nothing`: o retorno que re-inscreve o posto e a
  releitura sem conteúdo novo;
- `TraducaoTuring.travaInscrita`, `o_psion_le_z`, `uma_leitura_decide_SAT` e `a_maquina_com_o_leitor`: a inscrição da
  regra da fórmula e o veredito semântico;
- quando a face de Fock for usada, `IALD2.ler_compoe` e `o_leitor_nao_distorce_o_codigo`: a composição efetiva do código.

`Z` permanece como **valor semântico**, nunca como procedimento que percorre as parcelas. É proibido materializar
`Finset.univ`, `uniforme`, `porNaFita`, `nomeDasSolucoes` como matriz diagonal de tamanho `2^n`, ou a partição como uma
soma executada termo a termo. Também é proibido entregar esses objetos a um leitor externo e chamar sua resposta de passo
TM2.

### Realização exigida

Escreva um passo local `J` sobre configurações finitas, com as variáveis nas pilhas, e construa a `FinTM2` desde
`initList`. Uma descida pode conter vários passos `J`, mas sua quantidade e seu custo total precisam estar limitados por um
polinômio fixo do comprimento de `codificaSoFormula φ`.

A prova deve estabelecer, sem hipótese escondida:

1. cada `J` é uma transição local efetiva e não contém `decideSAT`, `SATcru`, uma solução ou o bit final;
2. a composição dos passos até o retorno realiza exatamente a leitura dos termos de Jones/inscrição acima, com as
   igualdades de operadores escritas e sem confundir tipos distintos;
3. a leitura no retorno produz o bit correto também quando não há solução;
4. a máquina para no primeiro sinal e não executa releituras de conteúdo;
5. `outputsFun` coincide com `decideSAT`, usando a ponte já fixada nos quatro primeiros alvos;
6. o polinômio integral inclui decodificação, preparação, todos os passos `J`, o retorno, a parada e a escrita.

Não use o tempo abstrato da torre como substituto dessa contagem. Se a única igualdade disponível ainda exigir avaliar
`Z`, construir o estado uniforme ou consultar o leitor físico, isso é uma obstrução local precisa da realização: apresente o
termo e o tipo que faltam. Não a converta em impossibilidade global e não tente compensá-la com enumeração.

A candidata precisa conter os **cinco** alvos anteriores, inclusive `sat_em_p_pela_iald : AFronteira`, com os mesmos pins,
o mesmo corpo pinado de `leitorTetelestai` e a mesma baseline. A correção parcial de quatro declarações não será aceita.
A compilação e o aceite seguem somente pela §6.

## 5. Recuperação sem desvio

Não pare por erro pequeno. Leia o log integral, produza a menor sonda e repare sintaxe, nomes, imports, táticas,
recursos, hashes ou validador. Procure equivalências na v415 antes de criar lemas. Preserve os tipos e o corpo pinado.

Se uma rota de realização falhar, tente outra que preserve o mesmo leitor: máquina do livro com poda efetiva,
eliminação com identidade ou leitura direta do colapso. Cada tentativa deve ter invariante e medida; não é licença para
força bruta. Não crie nova instrumentação destinada apenas a adiar `AFronteira`.

Só há bloqueio legítimo se restar uma incompatibilidade matemática precisa entre a fórmula TETELESTAI e a TM2, com
erro integral, rotas tentadas, logs e último checkpoint compilado. Não afirme impossibilidade global e não substitua a
falha por uma prova aparente.

## 6. Registro e aceitação

Registre `realizar_tetelestai_na_tm2` em `ACTION_SPECS` com a baseline, os cinco alvos, seus pins, o corpo do leitor,
o namespace canônico, as referências semânticas acima e `#print axioms` para todos os alvos. Auxiliares da máquina
devem ser inventariados e cobertos pela revisão; nenhum pode introduzir a resposta ou o custo como hipótese.

Os testes negativos devem rejeitar: máquina identidade, saída constante, resposta precomputada, oráculo externo,
mudança de codificação, tempo medido só na TGL, omissão do ramo vazio, releituras não contadas, `hCL`, axioma novo,
`opaque`, `unsafe`, `noncomputable` operacional, placeholder, alteração do prefixo e mudança de qualquer pin. Inclua
recuperação de erros reparáveis sem mudança de contrato.

Depois dos testes e do preflight `CLEAR_REFINEMENT`, prossiga à candidata e compile somente com:

```text
python compilar_pedra.py ATetelestaiNaTM2
```

Aceitação exige `rc=0`, `sorry=false`, `axiomas_novos=false`, fonte/candidata com o mesmo hash, todos os relatórios
no trio permitido e revisão independente `PASS`. A revisão deve identificar a TM2 concreta e verificar a cota inteira,
não apenas a correção do leitor.

Limite: esta ordem ataca SAT em P. Não avance às classes nem anuncie P = NP antes de fechar esse alvo. Não crie espera
ou automação. Se houver apenas progresso parcial, entregue os teoremas compilados e o resíduo exato, sem declarar
sucesso final.
