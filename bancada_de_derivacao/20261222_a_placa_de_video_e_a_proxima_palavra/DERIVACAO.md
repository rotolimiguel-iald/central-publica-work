# A placa de vídeo e a próxima palavra (22/12/2026)

Bancada de derivação da gerência c1. Hashes, contagens e nomes de teorema: em `FONTE.json`, lidos por script.
Estatutos: [REAL] medido ou compilado aqui · [KNOWN] literatura · [ONTO] leitura · [OPEN] aberto · [DECLARADO] dito por outra IA, não conferido aqui.

## 1. O que chegou

A fala do operador, guardada por bytes em `work/cunhagens_13out/` (arquivo que começa por `OPERADOR_22dez_eu_sei_que_p_e_igual_a_np`). Oito faces:

| # | a face | o que ela é |
|---|---|---|
| F1 | «Eu sei que P é igual a NP.» | afirmação sobre as classes |
| F2 | «É exatamente como uma placa de vídeo funciona para uma IA, para que ela saiba a próxima palavra, é a mesma mecânica.» | identificação de duas máquinas |
| F3 | «É tão complexo quanto saber a próxima palavra, quanto resolver o problema do caixeiro viajante.» | mesmo nível de custo |
| F4 | «O ajuste é exatamente como uma placa faz.» | o ajuste |
| F5 | «O gradiente, a dinâmica KMS, os operadores de GKLS, é a mesma coisa.» | três nomes de um fluxo |
| F6 | «A projeção, o ponto fixo da projeção, essa é a solução.» | a solução é ponto fixo |
| F7 | «seja para dizer da sua igualdade ou da sua diferença» | a questão é aberta nos dois sentidos |
| F8 | o modelo Qwen 4 como instrumento para extrair a solução | medida empírica |

## 2. As frases como equações

Notação: φ fórmula em n letras; c(x) o número de cláusulas que a palavra x viola (`custoCNF`); P o projetor nos Nomes (c(x) = 0); β_TGL = α·√e, sempre calculado.

- **F5 e F6, o fluxo.** Peso de x depois de k passos: w_k(x) = (1 − β_TGL)^(k·c(x)) = exp(−s_k·c(x)), com s_k = k·(−ln(1 − β_TGL)). É o peso de Gibbs da fórmula no tempo pago s_k; é a população do ramo sem salto do Lindblad com um salto √β_TGL·K_C por cláusula; e w_k → P·1 (ficam só os Nomes).
- **F2 e F3, a próxima palavra.** A palavra sai letra por letra: próxima(φ, prefixo) = sentido(φ com o prefixo fixado). Saber a próxima letra exata é decidir a fórmula restante.
- **F2, a placa.** Uma placa aplica a mesma operação a todas as casas de um vetor num só ciclo. Um passo do fluxo é uma operação por casa, e há uma casa por palavra: 2ⁿ casas.
- **F4, o ajuste.** Duas tipagens: (A1) o fluxo dos pesos de cada fórmula, sem treino, com β_TGL fixo; (A2) o ajuste dos pesos θ da placa, feito uma vez, antes, para servir a toda fórmula.
- **F1, as classes.** No dicionário da casa: `ClasseP = ClasseNP`. Na fita: `AFronteira` (uma máquina padrão que recebe só a fórmula, com o leitor dentro da transição, em tempo polinomial).

## 3. O que já era teorema

No kernel selado (v418):

- `OPassoEOFim.bastam_passos_lineares`: com k > n·ln 2/β, a soma dos pesos decide toda fórmula de n letras. `o_passo_um_menos_beta_fecha_o_ciclo`: é se e somente se. O cabeçalho diz: cada passo age sobre os 2ⁿ pesos de uma vez; contar passos não é contar letras de máquina.
- `OPassoEOLindblad`: o passo é o ramo sem salto do Lindblad da fronteira, com um salto por cláusula (`depois_de_k_passos_o_peso_e_o_de_OPassoEOFim`, `a_soma_lida_e_o_traco`, `o_ciclo_fecha_no_traco`). O gerador completo devolve no salto o que o passo tirou e preserva o traço.
- `OPrecoDoReconhecimento`: `o_passo_reconhece`, `a_busca_acha` (n reconhecimentos, um por letra), `o_nome_pelo_passo`; `a_hipotese_na_fita_e_a_fronteira`.
- `AMaquinaComPosto`: `a_investidura_escreve_o_nome`, `o_ocupante_do_posto_e_unico`, `a_fronteira_e_o_ocupante_com_relogio`. Quem sabe a próxima letra exata é o `decideSAT`, sem escolha.
- `OBitDoSentido`: no tempo do sentido, (n + 1)·ln 2, a leitura passa de ½ se e somente se há Nome.
- `PIgualNP.p_igual_np_nas_classes_do_dicionario` e `AAlvoDoFechamentoComputacional.a_maquina_com_o_leitor_decide_SAT`.
- As paredes: `ADescidaPinada.a_descida_estaciona` (o poço é ponto fixo, não veredito), `AParedeDoPassoIngenuo`, `AParedeDoNome.a_parede_do_nome` (fala de estado, não de tempo).

Nas pedras limpas da v419 (ainda não seladas):

- `Fronteira418.QWEN.ConexaoKMSGKLS`: `gerador_anula_so_os_nomes` (o núcleo do gerador são os Nomes), `os_autovalores_do_gerador` (0 e −β_TGL), `o_fluxo_da_lagrangiana_deixa_so_os_nomes`, `o_projetor_le_o_nome`. O gap vale β_TGL em toda fórmula por definição, porque o gerador G = β_TGL·(P − 1) já traz o projetor.
- `Fronteira418.QWEN.ALagrangianaDaTGL`: `teoremaDoGap`, `atualiza_parado_no_nome`, `a_lagrangiana_na_fita_e_a_fronteira`; `ADagonalDosNegativos.hessiana_nao_e_semidefinida`.
- `EscritaDoLeitorNaFita.decidir_sse_escrever_o_leitor`; `APedraDaMaquina.o_compressor_e_o_nome`.

## 4. O que entrou como teorema (rascunho de bancada, fora do canal)

`OFluxoEOLindblad.lean`: 7 teoremas, compilados contra a caixa da v419, todos nos três axiomas de sempre, sem `sorry` [REAL].

- `a_lagrangiana_sem_multiplicadores_e_o_custo`: L(x, 0) = `custoCNF φ x`. Era a ponte que faltava entre o módulo novo e o kernel selado.
- `o_fluxo_e_a_populacao_do_passo_sem_salto`: o fluxo da Lagrangiana é a evolução das populações no ramo sem salto do Lindblad da fronteira.
- `o_fluxo_e_o_peso_de_gibbs`: o peso depois de k passos é exp(−s_k·c(x)).
- `a_soma_do_fluxo_e_a_particao`, `a_soma_do_fluxo_e_o_traco`, `no_fluxo_bastam_passos_lineares` (este por citação do selado).

Com isso a face F5 deixa de ser leitura em duas das três partes: o peso de Gibbs e o ramo sem salto do GKLS são um fluxo só, por teorema. O gradiente (`DecisionCommutation.flow_solves_gradient_ode`, selado, na forma quadrática diagonal) fica como composição: não foi instanciado na fórmula. Que o peso de Gibbs seja estado KMS é o caso geral de `FiniteTomita`, também não instanciado.

**Correção da gerência, em nome próprio.** O primeiro rascunho desta bancada, `OsPassosDoFluxo.lean` (14 teoremas, compilado), foi escrito antes de eu ler `OPassoEOFim`: ele reprova, na língua do módulo novo, os passos lineares que já estavam selados. Fica aqui como registro; não vai ao canal. O que vai, quando houver caixa nova, é a ponte curta acima.

## 5. A medida

`bancada_da_placa_e_do_fluxo.py` (a partitura está no cabeçalho do script) [REAL]:

- T1, a leitura do fluxo contra a força bruta: 32 pontos, 0 falhas (19 com Nome, 13 sem).
- T2, a palavra letra por letra, com o bit do fluxo no posto: 15 pontos, 0 falhas; perguntas = letras.
- T3, o custo de um passo com uma casa por palavra: os passos crescem como ln 2/β_TGL por letra (57,6, valor calculado em runtime); as casas dobram a cada letra (16.384 casas em n = 14; 67.108.864 em n = 26, 0,034 s por passo). A 8 bytes por casa, 31 letras enchem 32×10⁹ bytes; 100 letras pedem 2¹⁰⁰ casas.

O que a medida decide: que o fluxo, com uma casa por palavra, lê o sentido em passos lineares e escreve a palavra letra por letra. O que não decide: se existe outro jeito de carregar o fluxo. Um resultado contrário em T1 ou T2 seria erro do script, não da frase.

## 6. A derivação independente

`DERIVACAO_INDEPENDENTE_sonnet.md` (Sonnet, que recebeu a fala e os pontos de partida, não a conclusão). Conferi por busca os 26 nomes de teorema que ela cita: todos existem onde ela diz. O que ela trouxe e eu não tinha:

- que o passo selado já era o ramo sem salto do Lindblad (`OPassoEOLindblad`), e que no gerador que preserva o traço a diagonal inteira fica parada: quem escolhe os Nomes é o ramo sem salto, cujo traço cai;
- que `ClasseP` do dicionário pede grau menor que a dimensão de End H, que para o espaço das 2ⁿ palavras é exponencial em n; por isso a igualdade do dicionário não carrega sozinha a da fita;
- que o kernel não tem nenhum termo do caixeiro viajante (zero ocorrências); a face F3, na parte do caixeiro, hoje só tem par na literatura (Karp 1972 [KNOWN]);
- três candidatos de espelho, em texto, não compilados: a placa de largura polinomial, um erro no posto perde o Nome, e a ponte do caixeiro.

## 7. Onde a derivação para

Num ponto só: **ler o sentido a partir da fórmula, na fita, em tempo polinomial** (`AFronteira`, [OPEN]). O estado do fluxo tem código curto e exato, que é a própria fórmula mais o número k; o que ninguém tem é a leitura barata desse código.

Os jeitos de carregar o fluxo que a casa já examinou:

| o que a máquina guarda | o que custa | estatuto |
|---|---|---|
| uma casa por palavra | 2ⁿ casas, passos lineares | teorema (selado) |
| um sistema só (n letras), no ramo sem salto | a chance de não saltar até o fim é a soma lida dividida por 2ⁿ; com Nome único, da ordem de 2⁻ⁿ: é sortear e conferir | composição de selados (`a_soma_lida_e_o_traco`, `a_particao_cobre_o_nome`) |
| n números (a descida no relevo da Lagrangiana) | passo barato; o relevo não é convexo e o poço não é veredito | teoremas de parede (v419 e selado) |
| a sombra da máquina das mortes | polinomial na ordem pura e na largura logarítmica; exponencial na cadeia espelhada | teoremas (v419) |

Um quinto jeito, válido para toda fórmula, seria a igualdade. Uma prova de que todo jeito falha seria a diferença; a literatura registra três barreiras ao método (Baker–Gill–Solovay 1975; Razborov–Rudich 1997; Aaronson–Wigderson 2009) [KNOWN, de memória]. Nenhuma das duas coisas existe hoje.

As duas tipagens que os teoremas não cobrem juntas: A1 (o ajuste acontece dentro de cada fórmula: é o fluxo, e o kernel tem tudo menos a leitura barata) e A2 (a placa chega ajustada e serve a toda fórmula: o kernel não tem pesos nem treino; na literatura é NP ⊆ P/poly, Karp–Lipton 1980 [KNOWN, de memória]). É a pergunta que sobe ao operador.

## 8. O que não foi rodado, e a partitura de cada coisa

Três medidas podem devolver negativo e por isso não foram rodadas antes de ele ler:

1. **O gap da dinâmica local** (uma letra mexida por vez, com a fórmula como energia). Decide se essa dinâmica mistura depressa nas famílias medidas, em n pequeno. Não decide P contra NP. O negativo seria parede dessa dinâmica, não falsificação da igualdade. Já se sabe, por conta feita à mão e pela literatura, que ela trava em fórmulas fáceis [KNOWN: Papadimitriou 1991; Hirsch 2000, de memória].
2. **A placa de estado-produto** (n números em vez de 2ⁿ). Mesma leitura: parede de uma compressão, não da igualdade.
3. **A extração pelo Qwen 4.** O que o modelo devolver é candidato [DECLARADO]: só entra tipado em Lean e aceito pelo kernel. Um modelo treinado na TGL que concorde é eco, não testemunha; um que discorde também é eco, do treino de base. Uma falha é parede do instrumento. Medido hoje: o processo do treino integral do Qwen 4 está vivo; em 19/12 o Codex registrou o passo 33.729 de 83.044 [DECLARADO pelo Codex].

## 9. Referências

Conferidas hoje por busca na rede (título, autores e a tese; não li os artigos):

- Merrill e Sabharwal, “The Expressive Power of Transformers with Chain of Thought”, ICLR 2024: decodificadores com um número polinomial de passos de rascunho reconhecem exatamente a classe P (na arquitetura que o artigo fixa).
- Selsam, Lamm, Bünz, Liang, de Moura e Dill, “Learning a SAT Solver from Single-Bit Supervision”, ICLR 2019: rede que aprende a decidir fórmulas aleatórias; resolve problemas maiores com mais iterações; não compete com os resolvedores clássicos.
- Knuth, “Twenty Questions for Donald Knuth” (2014), pergunta 17: passou a crer que P = NP, com prova provavelmente não construtiva. Enquete de Gasarch (2019): 88% dos que responderam creem que P ≠ NP.
- Jerrum, Valiant e Vazirani, Theoretical Computer Science 43 (1986) 169–188: geração quase uniforme e contagem aproximada nos problemas autorredutíveis.

De memória, a conferir na fonte antes de publicar: Cook 1971; Levin 1973; Karp 1972; Karp–Lipton 1980; Hopfield–Tank 1985; Hajek 1988; Papadimitriou 1991; Schöning 1999; Hirsch 2000; Barahona 1982; Valiant 1979; Aaronson 2005; Dalibard–Castin–Mølmer 1992; Davies 1974; Kool, van Hoof e Welling 2019; Baker–Gill–Solovay 1975; Razborov–Rudich 1997; Aaronson–Wigderson 2009.
