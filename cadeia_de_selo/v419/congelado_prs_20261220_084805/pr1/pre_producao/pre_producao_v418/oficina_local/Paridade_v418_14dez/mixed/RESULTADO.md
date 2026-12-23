# CNF mista e posto residual após eliminação afim

**[REAL · Python]** [mixed.py](mixed.py) decide CNF de literais inteiros com sinal. O índice zero é inválido. Uma cláusula vazia gera a equação impossível 0=1. A lista vazia é satisfazível. O procedimento densifica nomes, remove tautologias e duplicatas e confere cada testemunha SAT nas cláusulas originais. Contradições afins têm certificado por soma de linhas.

## Seleção e custo

**[DERIVED]** Em suporte fixo de k ≥ 1 letras, uma cláusula normalizada proíbe exatamente uma palavra. Agrupam-se as palavras distintas pela paridade dos sinais negativos. Uma classe inteira tem 2^(k−1) elementos. A contagem ser potência de dois com k dígitos binários basta para reconhecer a classe sem gerá-la. Substitui-se a classe pela equação de paridade contrária. As palavras de uma classe parcial permanecem como cláusulas.

Gauss em GF(2) produz todas as soluções afins na forma x = b + Ty, com d bits livres em y. A contradição reduzida a 0=1 encerra a leitura. Nas outras instâncias, o programa substitui x nas cláusulas remanescentes, simplifica constantes, oposições e repetições. Seja M a matriz dos coeficientes lineares dos literais ainda presentes. A resposta residual depende apenas de My e dos termos constantes.

Se r é o posto de M, as r colunas pivô após escalonar as linhas formam uma base da imagem original. De fato, a matriz escalonada restrita aos pivôs é triangular de diagonal unitária nas linhas independentes. Operações de linha preservam as dependências das colunas. Assim, variar só os r bits dessas colunas e zerar os outros visita exatamente uma vez cada imagem possível. A extensão x = b + Ty fornece o modelo original. Se nenhuma imagem satisfizer as cláusulas, a entrada é UNSAT.

**[DERIVED · cota em texto]** Para tamanho S em bits, incluindo separadores e índices, o número de linhas, variáveis e ocorrências é O(S). As máscaras e certificados usam O(S) bits por registro. Extração por comparação direta, redução triangular, substituição e cálculo de r admitem custo polinomial. Cada inserção de linha cancela no máximo n pivôs em n letras, a substituição triangular combina no máximo n² formas e a reescrita visita no máximo todas as ocorrências iniciais. A busca usa até 2^r ensaios com custo polinomial por ensaio e espaço polinomial. O custo total é poly(S)·2^r, portanto polinomial para r = O(log S). Os contadores separam leituras, operações de linha, pivôs, reescrita e ensaios. Não são passos de máquina nem uma prova em Lean.

## Bancada

**[REAL]** [check.py](check.py), semente 418, [recibo](check.json). Em 812 controles, a enumeração de 40.826 palavras concordou em 480 SAT e 332 UNSAT. Ocorreu conflito afim em 276 casos. Nos 536 restantes o teste comparou os conjuntos completos de modelos e as imagens obtidas com todos os bits livres ou apenas os pivôs. Em 200 deles r < d. A cláusula isolada de 4.096 letras não gerou tabela de paridade e aceitou a primeira palavra.

| Instância | Letras | Cláusulas | Bits livres d | Posto visível r | Ensaios |
|---|---:|---:|---:|---:|---:|
| Tetraedro, carga zero | 6 | 16 | 3 | 0 | 1 |
| Tetraedro, carga ímpar | 6 | 16 | conflito | — | 0 |
| Grade 32×32, carga zero | 1.984 | 7.688 | 961 | 0 | 1 |
| Grade 32×32, carga ímpar | 1.984 | 7.688 | conflito | — | 0 |
| Camadas, SAT e UNSAT separadamente | 4.611 | 12.800 | 1.539 | 3 | 8 |
| Controle ternário impossível | 18 | 44 | 18 | 18 | 262.144 |

Em 512 camadas, cada cópia a de uma letra u satisfaz a⊕b⊕c=0 e u⊕b⊕c=0. Cada cópia deixa um bit livre invisível. As 512 cláusulas residuais sobre cópias distintas encolhem para sete ou oito cláusulas sobre três letras. A preparação consumiu 12.288 cláusulas em 3.072 equações, com 1.536 somas de Gauss, 4.608 somas de substituição e 1.536 literais residuais reescritos.

**[OPEN]** O controle `stress3(n)` guarda um núcleo impossível de seis letras verificado sobre as 64 palavras. Para cada letra nova j, acrescenta (1,2,j) e (3,4,−j). Em n ≥ 6 são 2n+8 cláusulas de três literais, sem suporte repetido e sem letra pura. Nenhuma classe de paridade se completa, M contém todas as coordenadas e este leitor gasta 2^n ensaios. Outra rotina pode reconhecer o núcleo cedo. O resultado delimita esta construção, sem limite inferior geral para SAT.

Reprodução local com `python -B check.py`, asserções habilitadas, apenas biblioteca padrão.
