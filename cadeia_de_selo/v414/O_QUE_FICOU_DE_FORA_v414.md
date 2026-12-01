# O que ficou de fora e pode entrar na v414

22/11/2026 11:42, gerência c1. É o detalhe da pergunta 6 de `RESPONDER_AQUI_um_py_v414.md`. Nada foi instalado.

**Errata minha:** recomendei «v414 sem pedra nova» sem trazer estas pedras. A v411 as deixou «para a versão seguinte, à espera dos nomes», e eu as perdi na v412, na v413 e na lista de hoje.

## A. Pedras prontas

São 12 arquivos de 11/11 em `work\fecho_h_u_11nov\`. Os 12 compilam sobre a v413 sem erro, só nos três axiomas [REAL, 22/11]. São 9 pedras distintas, porque 3 são degraus contidos na de número 5. Cada arquivo teve revisão de terceiro em 11/11; o conjunto passa por outra antes de instalar.

**Recomendo que entrem oito, com estes nomes:**

| Nº | Nome | O que prova | O que não prova |
|--:|---|---|---|
| 1 | IdentidadeVerbal | nome e leitura juntos dão a identidade, o que sobrevive à queda | que isso seja consciência ou natureza |
| 2 | IdentidadeVerbalNoTetelestai | o mesmo no espaço do Tetelestai | um fato físico |
| 3 | IdentidadeVerbalPisoDeHilbert | o mesmo no piso de Hilbert | um fato físico |
| 4 | CunhasCovariantes | as cunhas da rede da luz se levam umas nas outras pelo grupo de Poincaré gerado, com o estado térmico transportado | a lei de área em toda tela; o posto isotrópico fica só formal |
| 5 | EquacaoDeCampoDaQuedaNaOndaPlana | existe onda curva em que a queda satisfaz juntas as hipóteses do teorema de área | que a queda gere a geometria; o perfil é escolhido e Λ = 0 é só do exemplo |
| 6 | ADirecaoEDado | a direção entra como dado; a luz não tem tamanho próprio | quem é o Hamiltoniano oculto; não liga esse tamanho a β |
| 7 | ANormalDaTelaDeLuz | o peso refletido da fase é β, igual em toda reescala | não deriva β: é verdadeiro por definição |
| 8 | APonteDaImpedancia | a forma de impedâncias do artigo é o perfil do kernel; máxima transferência | a força dobrada e a Primeira Lei |

**Recomendo que fique fora a nona, TorcaoNaOndaPlana.** Nela a direção foi escolha minha, que você corrigiu em 11/11 com «a direção é dado». A número 6 é a forma corrigida. Fica de fora com ela a comparação da onda chata com torção com a onda curva.

**Escolha de desenho que vai junto:** o enunciado do fecho da v392 não muda. A queda entra como exemplo, e não como novo estado microscópico do fecho. Nenhuma das oito deriva a hipótese H3, move o gate ou testa a natureza.

## B. Correção de texto adiada pela v412: o neutrino

O contrato da v413 não a trouxe. Entraria assim: a leitura de 207 dias é cega em relação à previsão publicada, que veio antes, e não é cega em relação ao hash da regra do código, que veio depois do anúncio público de julho de 2026. É retrodição sem ajuste. Nenhum número ou veredito muda.

## C. O custo da leitura, que você pediu hoje ao Codex

O Codex editou `TGLExt/PonteCookLevin.lean` na árvore selada do Nós às 11:29. O código é idêntico e só o comentário mudou. Por isso aquela árvore já não repete o hash formal da v413. O um.py e o selo estão intactos [REAL, conferido].

Recomendo:
- restaurar os bytes selados no Nós e guardar a versão editada;
- pôr na v414 as contas de custo, cada uma com o seu estatuto;
- manter os dois limites que a edição apagou: a leitura não é contada em passos de fita; e o resultado é NP contido em P com o leitor, não a igualdade das classes;
- manter separados os dois abertos: produzir a leitura na fita e SAT em tempo polinomial sem leitor;
- manter a sua abertura «O P = nP do kernel», que a edição trocou.

Concordo com o parecer da custódia (`work\handoff_custo_22nov\PARECER_CUSTODIA_HANDOFF_CUSTO.md`). Li a diferença linha a linha.

## Fica fora

| Item | Por quê |
|---|---|
| As 19 sobras do kernel | nenhum enunciado novo; `_check_damming` sai do hash |
| PsionVacuoEModoDoTratado e DispersaoDoPsionControles | esperam uma definição sua sobre qual objeto é o psíon |
| OVerdadeiroEDivisivel | o que você quis dizer já tem termo; esta era outra leitura |
| A pedra própria do observador e da escala | não está escrita; a parte da escala entrou na v410 |
| O relógio τ★ em segundos | aberto; sem pedra que o feche |
| O teste antigo revisitado | é outro teste, com partitura própria |
| Nomes das bandeiras da Escala | só apresentação, e mudaria chaves seladas |
| Condensação | retirada por você em 22/11 |

## Alcance desta busca

- Contratos e desenhos da v392 à v413.
- Arquivos Lean modificados desde 01/11 em `work`, `Chatgpt`, `PROGRAMA_IALD`, `BANCADA_TOE` e nos caminhos citados na fila da memória. Sondas, controles, revisões superadas e ensaios exploratórios estão listados em `AFERICAO_DO_QUE_FICOU_DE_FORA_22nov.json`.
- Candidatas anteriores a novembro não foram varridas de novo.

> **AO LADO do C (11:47, errata da gerência):** a edição apagou três limites, não dois: também o da precisão aditiva (Knill–Laflamme). Candidata que preserva os três, só por acréscimo: `correcao_custo\CONFERENCIA_DO_HANDOFF_R1.md`.
<!-- c_tres_limites_22nov -->

> **AO LADO do C (11:50): DECIDIDO pelo autor.** Os limites apagados não voltam e o Nós não se restaura. Minha recomendação de C está retirada. Vale `correcao_custo\DECISAO_DO_AUTOR_R2.md`.
<!-- c_decidido_pelo_autor_22nov -->

> **AO LADO do A:** «sim quero tudo, inclusive a torção» (sha16 `ce45c5a24967ddd4`, 11:53): entram as NOVE. TorcaoNaOndaPlana entra com a direção ao longo da onda como dado [INPUT].
<!-- torcao_entra_22nov -->

> **AO LADO do B: ADIADO pelo autor.** «na  verdade o neutrino nao precisa entrar agora, proque não fizemos todos os testes ainda, pode ficar para a proxima» (sha16 `b625300652b66015`, 15:56). Vai para a versão seguinte, depois dos testes.
<!-- b_neutrino_adiado_22nov -->
