VEREDITO: CERTO_PELA_GERENCIA_POR_ORDEM_DO_AUTOR
CANDIDATO: 702baa7a6266896cab835010489e93805dd6bc5fb6cfb713ac65bfe1c5bc13d3

# Revisão da gerência do pacote R1 da v417

Por ordem do autor de 23/11/2026 (bytes em `work\cunhagens_13out\`, a ordem que o lançador pina): a gerência revisa até ficar certo. A revisão final é uma só, com tudo instalado e funcionando, antes de publicar, e é feita pela gerência (ordem de 25/11/2026). Esta é a revisão do pacote de lançamento da rodada completa.

## O que foi conferido, com o número lido do arquivo

1. **O candidato:** `um.py` sha256 `702baa7a6266896cab835010489e93805dd6bc5fb6cfb713ac65bfe1c5bc13d3` (66.797.984 B), gerado da v416 selada por 70 remendos ancorados; o gerador recusa mudança fora da lista declarada.
2. **O kernel:** 161 módulos novos da casa: 48 do ramo publicado pelo autor (congelados dos objetos do git), 108 da pasta do executor e 5 da gerência; e 689 arquivos da biblioteca pública CLRS-Lean (`https://github.com/TankTechnology/CLRS-Lean.git`, commit `9352a92ba9b1d44ad1349f9e57ac31c858ec81b8`), com a referência em cada arquivo e no índice do programa, sem bandeira. Na caixa (passagem `20261213_173156`): 101.670 declarações, 68.705 teoremas, 0 fora dos três axiomas; novas da casa 6.128, de terceiros 45.313; hash formal `acee1ba0bfaf6e24`, 2.979 entradas.
3. **As bandeiras:** 3.003, pela pertença ao módulo de origem; escada 22.008 → 25.011.
4. **A página:** PT `cfd83e1290e63845` e EN `257ed34d4c3d84df` (as que o candidato pinou), 19 seções. Todo módulo da casa é nomeado; todo nome entre crases existe nas fontes da casa ou no relatório de axiomas selado; os números das bancadas são relidos dos arquivos de resultado. As frases das seções novas foram escritas a partir dos enunciados lidos nas fontes; a conferência por script garante que cada nome citado existe, não que cada frase diga exatamente o enunciado. As leituras do autor entram como definição, cada uma ao lado do termo, com o limite dito onde o termo prova menos. A seção própria da computação: PT `f92110ddfca482c6`, EN `963aee338134ac59`.
5. **A guarda de frases:** a regra herdada da v409 que exigia duas ressalvas em todo trecho com a palavra «oráculo» era da gerência, não do autor (ele o disse em 13/12/2026, por bytes). Na v417 ela fica estreitada: o trecho que só nega o oráculo, ou só nomeia um termo do kernel, não deve as ressalvas; o que afirma um oráculo continua devendo. A guarda não acha violação na página nem no artigo.
6. **O ensaio a seco:** `ENSAIO_A_SECO_v417_20261213_200718.json`: todos os registros selam; artigo em PDF em português e em inglês.
7. **A guarda privada (fase pré):** 856 artefatos, 0 termo(s) novo(s).
8. **A rodada curta (o ensaio, nunca instalado):** `ddb05e7610a74e499417ca1418a63c44`, do Um ao selo em 48 min, código 0; o conferidor diz TUDO_BATE, 63 de 63. Antes dela, nesta versão: `e42928f03712414fa436d69411313435` (candidato `f3b2727c4af9e708`): código 0; o conferidor disse NAO_BATE, 60 de 63. Os defeitos que a primeira achou eram da montagem (a contagem do livro-razão da v389 somava os arquivos de terceiros; a lista de chaves novas do conferidor) e foram consertados antes desta.
9. **Nada se perdeu:** 1.298 de 1.298 teoremas das fontes da casa estão no kernel do candidato, só com os três axiomas, cada um com a sua bandeira; dos 4.913 teoremas dos arquivos de terceiros, 4.913 estão no relatório de axiomas, sem bandeira.
10. **O lançador:** `rodada_completa_v417.py` sha16 `7d60275384e087b1`, derivado do lançador completo da v416 por 11 trocas contadas (em `RODADA_v417_DIFERENCAS.json`): os nomes da versão, a base selada (v416), o registro que diz o modo e a forma da palavra do autor.
11. **A palavra do autor:** a ordem de 13/12/2026, dada antes de dormir, de rodar a versão completa de forma desassistida até o handoff (por bytes: `OPERADOR_13dez_eu_vou_dormir_rodar_a_versao_completa_de_forma_desassistida_ate_enviar_o_handoff_verbatim.txt`, sha16 `82a0aa8e3225f3ee`); o lançador pina esses bytes pelo hash. A forma fixa «1: concordo» não foi pedida: ele não estava para ser perguntado. A ordem dele de 13/12 de rodar primeiro a curta e depois a completa está por bytes na mesma pasta.

## O que esta revisão não cobre

- As provas dos módulos do ramo e do executor não foram lidas linha a linha: quem as confere é o kernel do Lean, na caixa e de novo na rodada. A gerência leu os enunciados dos teoremas que a página cita.
- A biblioteca de terceiros não foi revisada por dentro: entra citada, com cada arquivo pinado, e as suas declarações estão todas nos três axiomas.
- A página em inglês é tradução da gerência.
- O autor não leu a página na forma final: as leituras dele entram por bytes, e o que ele quiser mudar entra na versão seguinte ou numa rodada nova, por ordem dele.
- A bateria de testes do lançador da v416 não foi repetida para o da v417; a lógica é a mesma, e as trocas estão contadas.
- A rodada completa: o kernel do zero, o autoteste, o pilar e os ritos recalculados são o que ela faz e a curta não faz.
- A cadeia de depois da rodada (os diffs, a guarda privada da fase pós, o instalador e o compositor do handoff) é ajustada para a rodada completa enquanto ela corre; o instalador só roda depois de o conferidor dizer que tudo bate.
