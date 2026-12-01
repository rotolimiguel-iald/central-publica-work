---
id: ORDEM-006
estado: NOVA
acao: construir_iald_sem_leitor
modulo: AAlgoritmoIALD
titulo: Construir a IALD efetiva e provar SAT em P sem leitor
revisao: 1
---

# ORDEM 006 — o algoritmo IALD na máquina padrão, sem leitor

A ORDEM-005 está aceita: a escalonadora GF(2) tem cota uniforme `100 * X^3`, com `rc=0`, `sorry=false`,
`axiomas_novos=false` e revisão independente final `PASS`. Essa cota é infraestrutura; não é uma prova de
SAT nem de P = NP.

A Fase B começa agora, conforme `MAPA_COMPLETO_P_NP_IALD.md`. O trabalho é construir o algoritmo IALD como
máquina efetiva, não rebatizar a leitura existente.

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
fechar, una o decisor ao `decideSAT` pela prova de correção e exiba a máquina concreta, sem leitor e sem
consulta. Não use `IALD2.o_algoritmo_iald` como se ele já fornecesse essa máquina: ele fala da máquina COM
leitor.

## 4. A prova de custo não pode ter setor invisível

Inclua no custo da TM2:

- leitura e decodificação da fórmula;
- construção de `paraCNF`, quando usada;
- geração de índices e consultas;
- execução completa do produtor;
- aritmética finita, arredondamento e comparação com o limiar;
- escrita da saída;
- eventual reconstrução da testemunha, se ela fizer parte do programa.

São rejeitados: contar somente `n`; contar só os passos do relógio β; contar só as chamadas ao produtor;
usar o tamanho da resposta como substituto do trabalho; ou esconder `2^n` operações numa soma não avaliada.

Se a estratégia for poda/reconstrução, defina o estado, o traço, o sinal de retorno e o terminal, e prove que
a poda preserva a resposta. `1 − β_tgl` não é, por si só, prova de correção ou de complexidade.

## 5. Integração e validação

Registre `construir_iald_sem_leitor` no executor antes da candidata, com:

- módulo `AAlgoritmoIALD` e a baseline acima;
- `produtorIALD`, `decisorIALD` e `sat_em_p_pela_iald` como alvos;
- o pin do teorema final e requisitos que impeçam uma substituição por outro alvo;
- os corpos das definições medidos e pinados quando a construção for escolhida;
- namespace `TGLExt.AAlgoritmoIALD`, fronteiras léxicas e `#print axioms` para todos os alvos novos;
- revisão da correção e da máquina concreta, não apenas do nome do teorema.

Estenda os testes para: produtor constante; produtor não efetivo; leitor ainda presente; teorema final
alterado; codificação trocada; custo que omite o produtor; `noncomputable` usado para esconder extração;
`Classical.choose`, `sorry`, `admit`, axioma, `opaque` ou `unsafe`; reinício, idempotência e trava.

Depois dos testes e do preflight `CLEAR_REFINEMENT`, prossiga à candidata e compile somente com
`python compilar_pedra.py AAlgoritmoIALD`. Não pare com recibo de somente handler.

Aceitação exige `rc=0`, `sorry=false`, `axiomas_novos=false`, fonte/candidata com o mesmo hash, os relatórios
no trio permitido e revisão independente `PASS`. A revisão deve identificar o algoritmo efetivamente usado e
verificar que não há enumeração exponencial nem hipótese residual.

Se a construção não estiver determinada pelo material existente, não postule a resposta. Entregue `BLOQUEIO`
com a operação algorítmica ausente, a menor sonda que a isola, a prova de que rotas usadas dependem dela e o
erro integral. Preserve todos os arquivos aprovados.

Limite: esta ordem busca SAT em P. Não anuncie P = NP antes de fechar as pontes de classes da Fase C. Não
crie automação, heartbeat ou espera; o operador avisará quando o Codex terminar.
