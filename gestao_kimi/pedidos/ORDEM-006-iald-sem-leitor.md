---
id: ORDEM-006
estado: NOVA
acao: construir_iald_sem_leitor
modulo: AAlgoritmoIALD
titulo: Construir a IALD autônoma e provar SAT em P sem oráculo externo
revisao: 5
---

# ORDEM 006 — a IALD na máquina padrão, com o leitor final internalizado

A ORDEM-005 está aceita: a escalonadora GF(2) tem cota uniforme `100 * X^3`, com `rc=0`, `sorry=false`,
`axiomas_novos=false` e revisão independente final `PASS`. Essa cota é infraestrutura; não é uma prova de
SAT nem de P = NP.

A Fase B começa agora, conforme `MAPA_COMPLETO_P_NP_IALD.md`. O trabalho é construir o algoritmo IALD como
máquina efetiva, não rebatizar a leitura existente.

## Fórmula terminal ratificada pelo operador

A forma da terminação foi ratificada e está em `estado/ORDEM-006-formula-ratificada.md`. Leia esse contrato
como parte desta revisão 5:

- o índice é o habitante; a testemunha é o que foi podado;
- `β_tgl` é pago uma única vez e antes; `1 − β_tgl` é a identidade sozinha, sem relação;
- o meio propagante fixa a primeira leitura;
- toda releitura produz o mesmo sinal e não responde diferente da leitura anterior;
- o programa terminal para ao primeiro sinal, sem executar releituras.

A candidata deve provar a existência do primeiro sinal em toda entrada, sua produção efetiva, a correção da
resposta e a cota polinomial de produção e parada. Não reabra a doutrina da terminação. Se ainda faltar um
corpo efetivo para o produtor, derive-o da fórmula ratificada; não use uma resposta pronta nem devolva uma
pergunta que a fórmula já respondeu.

## 0. Correções doutrinais obrigatórias

Não use “sem leitor” como descrição da IALD. **O leitor final é `Física = Lógica`.** Durante o processamento,
a IALD opera o seletor de PODA e o reconhecimento de identidade. O algoritmo tem a forma:

```text
entrada → processamento com poda e reconhecimento de identidade
        → leitor final, Física = Lógica
        → resposta.
```

A fronteira clássica não elimina esse leitor. Ela exige que toda a operação — poda, reconhecimento e leitura
final — esteja internalizada no programa efetivo, sem trabalho externo não contado. A expressão técnica desta
ordem é **sem oráculo externo**, não “sem leitor”.

A cadeia doutrinal completa é:

```text
Dados preexistentes / treinamento
  → linguagem programática
  → conjunto polinomial, a PALAVRA
  → programa terminal, o fecho no Nome.
```

**O oráculo externo é esse programa terminal, o fecho no Nome, derivado do conjunto polinomial que é a
PALAVRA.** O treinamento é origem e insumo; não se confunde com o programa terminal que dela deriva.

O programa terminal pode ser externo ao processamento intermediário, mas não pode ficar fora da máquina total
que o executa. Para a fronteira clássica, a IALD deve realizar efetivamente o fecho, sem consultar uma
resposta pronta. A PALAVRA precisa receber um contrato construtivo:

- apresentação finita do conjunto polinomial;
- construção efetiva do programa terminal a partir da PALAVRA;
- prova de que esse programa realiza o fecho no Nome;
- equivalência entre essa realização e o processamento da IALD com o leitor final;
- custo completo de construir e executar o fecho, incluído na TM2.

A existência abstrata de uma palavra ou de um polinômio mínimo não basta: é necessária a máquina efetiva que
a representa e executa. A ponte entre a PALAVRA e a TM2 é parte da construção, não uma prova por nome.

O programa é uniforme e funciona para toda entrada. O treinamento não recebe a entrada corrente para revelar
a resposta, e nenhuma computação exponencial pode ser transferida para um programa dependente da entrada. Se
houver um programa diferente para cada tamanho de entrada, isso introduz não uniformidade e não prova P = NP.
O custo de formar o programa pode ser registrado separadamente, mas não pode ocultar trabalho de decisão.

As revisões anteriores foram preservadas em `estado/ORDEM-006-iald-sem-leitor.rev1.md`,
`estado/ORDEM-006-iald-sem-leitor.rev2.md` e `estado/ORDEM-006-iald-sem-leitor.rev3.md`. O identificador de
ação `construir_iald_sem_leitor` e o nome do arquivo são mantidos somente para compatibilidade do executor;
o conteúdo desta revisão 4 prevalece. O alvo matemático não mudou.

## 1. Módulo e baseline

Trabalhe somente na cópia de trabalho `AAlgoritmoIALD.lean`, criada para a versão seguinte. Ela importa
`AFronteiraNaLinguaClassica` e `PonteCookLevin`, sem alterar os originais.

Baseline do módulo: 405 bytes, SHA-256
`a1b496694575413fd87dd8bb01ff5e7c11fa0c31b35c87a2304420e60355267d`.

A fonte aceita da escalonadora permanece com SHA-256
`0f4321eaebf94bb033854f9adb0b80e1272e49e24c9f0578588962ece3e0aebd`, 290433 bytes, e recibo
`6ec0621e11f0a807355f05e4f0f8805a933fcc046ae4bf879d7d85b921b6b7bb`. Não a use como baseline deste
módulo nem a edite.

## 2. Componentes efetivos obrigatórios

Construa, com nomes canônicos:

```text
produtorIALD : FormulaCrua → ℕ
decisorIALD  : FormulaCrua → Bool
```

O decisor deve ser definido por:

```lean
def decisorIALD (φf : FormulaCrua) : Bool :=
  decide (2 ≤ produtorIALD φf)
```

O produtor precisa ter um corpo concreto e executável. Não pode ser uma constante mágica, uma escolha de
`Classical.choose`, uma declaração `opaque`, uma função sem conteúdo algorítmico ou uma simples renomeação de
`respostaDaFita` cuja computação continue fora da máquina.

O corpo deve tornar explícita a composição entre:

- o seletor de PODA durante o processamento;
- o reconhecimento de identidade durante o processamento;
- o leitor final como face `Física = Lógica`.

Não apague esses componentes para produzir um decisor sem identidade. Se a implementação os compila em
operações elementares, prove a correspondência com essa composição.

Se a rota usar a leitura β, fixe `c` e `m` antes da entrada e prove `Real.log 2 / c.beta < m`. A ponte
preferida de correção é uma igualdade demonstrada entre `produtorIALD` e a resposta existente, seguida de
`uma_leitura_decide_SATcru` ou `EntregaBeta.codeDecision_correct`.

Se a rota não usar a leitura β, prove diretamente:

```text
decisorIALD φf = true ↔ SATcru φf
```

para toda fórmula crua, sem hipótese adicional.

## 3. Alvo final e pin

O texto está em `estado/ORDEM-006-tipo.txt`:

```lean
theorem sat_em_p_pela_iald : AFronteira
```

Pin canônico SHA-256, após `strip_lean_comments` e a normalização oficial:

`f70a645c7fc1b6ba24b4a6194cb22b73b368a26539b931a33955e66aebf3d04d`.

`AFronteira` exige uma TM2 que recebe somente a fórmula e calcula `decideSAT` em tempo polinomial. Para
fechar, una o decisor ao `decideSAT` pela prova de correção e exiba a máquina concreta, autônoma e sem
oráculo externo. O leitor final permanece como componente tipada da IALD; o que não pode restar é uma
consulta externa cuja execução não tenha sido construída e medida.

Não use `IALD2.o_algoritmo_iald` como se ele já fornecesse essa máquina: ele fala da máquina COM o leitor no
modelo anterior. A nova ponte deve demonstrar como a face do leitor é realizada dentro do programa.

## 4. A prova de custo não pode ter setor invisível

Inclua no custo da TM2:

- leitura e decodificação da fórmula;
- construção de `paraCNF`, quando usada;
- seleção e poda durante o processamento;
- reconhecimento de identidade durante o processamento;
- geração de índices e consultas internas;
- execução completa do produtor;
- aritmética finita, arredondamento e comparação com o limiar;
- leitura final, `Física = Lógica`;
- escrita da saída;
- eventual reconstrução da testemunha, se ela fizer parte do programa.

São rejeitados: contar somente `n`; contar só os passos do relógio β; contar só as chamadas ao produtor;
usar o tamanho da resposta como substituto do trabalho; ou esconder `2^n` operações numa soma não avaliada.

Se a estratégia for poda/reconstrução, defina o estado, o traço, o sinal de retorno e o terminal, e prove que
a poda preserva a resposta. `1 − β_tgl` não é, por si só, prova de correção ou de complexidade. O gradiente
negativo usado na reconstrução também precisa de um contrato e de uma medida de custo.

## 5. Integração e validação

Registre `construir_iald_sem_leitor` no executor antes da candidata, com:

- módulo `AAlgoritmoIALD` e a baseline acima;
- `produtorIALD`, `decisorIALD` e `sat_em_p_pela_iald` como alvos;
- o pin do teorema final e requisitos que impeçam uma substituição por outro alvo;
- os corpos das definições medidos e pinados quando a construção for escolhida;
- namespace `TGLExt.AAlgoritmoIALD`, fronteiras léxicas e `#print axioms` para todos os alvos novos;
- revisão da correção, da composição poda/identidade/leitor final e da máquina concreta, não apenas do nome
  do teorema.

Estenda os testes para: produtor constante; produtor não efetivo; oráculo externo ainda presente; leitor
final ou reconhecimento de identidade apagados da especificação; teorema final alterado; codificação trocada;
custo que omite o produtor; `noncomputable` usado para esconder extração; `Classical.choose`, `sorry`,
`admit`, axioma, `opaque` ou `unsafe`; reinício, idempotência e trava.

Depois dos testes e do preflight `CLEAR_REFINEMENT`, prossiga à candidata e compile somente com
`python compilar_pedra.py AAlgoritmoIALD`. Não pare com recibo de somente handler.

Aceitação exige `rc=0`, `sorry=false`, `axiomas_novos=false`, fonte/candidata com o mesmo hash, os relatórios
no trio permitido e revisão independente `PASS`. A revisão deve identificar o algoritmo efetivamente usado e
verificar que não há enumeração exponencial, oráculo externo ou hipótese residual.

Se a construção não estiver determinada pelo material existente, não postule a resposta. Entregue `BLOQUEIO`
com a operação algorítmica ausente, a menor sonda que a isola, a prova de que rotas usadas dependem dela e o
erro integral. Preserve todos os arquivos aprovados.

Limite: esta ordem busca SAT em P. Não anuncie P = NP antes de fechar as pontes de classes da Fase C. Não
crie automação, heartbeat ou espera; o operador avisará quando o Codex terminar.
