# um.py: o que só você decide para a v414

22/11/2026. **Este arquivo substitui todas as listas de hoje para o um.py.** São seis perguntas.

**Se concorda com tudo, basta escrever na conversa: «concordo com o arquivo».** Se não, escreva ao lado de RESPOSTA ou mande o número e a sua palavra.

> **AO LADO, 22/11 11:42:** as respostas 1 a 5 vieram da sua mensagem (sha16 `4588bca93d73f2a3`); o que não está entre « » é leitura minha. **Só falta a 6.**

## O problema, em três linhas

1. O um.py v413 sozinho não repete a identidade publicada: o hash conta um arquivo de 226 bytes que ficou fora do programa.
2. Do zero, o kernel compila em 2 h 01, e o programa corta em 1 hora.
3. As provas não dependem disso. É defeito de reprodução do programa.

---

## 1. Deixamos de rodar a v413 pela interface e vamos direto à v414?

Você tinha escolhido a rodada B. Como está, ela só pode dar negativo, por causa dos dois defeitos acima. A recomendação foi erro meu.

**Recomendo: sim.** A v413 selada fica intacta.

RESPOSTA 1: sim, direto à v414: «vamos rodar uma rodada completa da v414 e isso resolve tudo, não importa se cinco ou seis horas, tudo bem».

---

## 2. A v414 conserta o arquivo único?

- O hash passa a contar só o que está dentro do um.py, e a trava interna que conta esses arquivos muda junto.
- O corte de 1 hora deixa de derrubar quem roda do zero.
- Nenhum selo sai sem o um.py provar, sozinho em pasta vazia, que repete a própria identidade.

**Recomendo: sim.**

RESPOSTA 2: sim, pela mesma fala. AO LADO: com uma rodada, a repetição da identidade se prova por releitura em pasta vazia.

---

## 3. Autoriza a prova da v414: duas rodadas do zero, com o servidor nativo parado?

São o selo e a repetição, cada um em pasta vazia e com o pilar quântico calculado. Estimo de 4 a 5 horas por rodada. Esse tempo ainda não foi medido. O nativo volta ao fim de cada uma.

- **Decide:** se o um.py sozinho se reproduz nesta máquina.
- **Não decide:** nada sobre a natureza, o gate ou a creditação, nem se máquina menor consegue.
- **Se der negativo:** identidade diferente falsifica a reprodutibilidade daquela versão, e ela não é selada. Rodada que não termina é parede medida. Nenhum dos dois falsifica a TGL.

**Recomendo: sim.**

RESPOSTA 3: sim, **uma** rodada completa, e não as duas que propus. AO LADO, errata minha: somando o medido (rito da v413 2 h 00, kernel frio 2 h 02, pilar 2 h 11) dá cerca de 6 h 15, não 4 a 5, e pode passar. A rodada decide se o um.py sozinho se completa e sela. Não decide se duas execuções dão o mesmo número.

> **AO LADO, 11:57:** errata minha da duração. O pilar corre em paralelo com o kernel, e eu somei tempos que se sobrepõem. Pelos marcos da rodada da v413 e pelo ensaio a frio, espero de 3,5 a 4,5 horas, não 6 h 15. É estimativa, não medida.

---

## 4. Em outro computador, os registros que dependem de arquivos deste PC podem sair como «relidos»?

São 68 dos 81 registros, que leem 347 arquivos por caminho fixo desta máquina. Pelo código, noutro computador eles não selam. Pela sua regra de 21/11, a releitura pelas chaves públicas «tem a mesma identidade».

- **Sim:** saem marcados «relido», conferidos pelo selo publicado, sem caminho fixo e sem trazer conversa para dentro do programa. O limite é que relido não é recalculado naquela máquina.
- **Não:** continuam sem selar fora deste PC até a condensação da pergunta 5.

**Recomendo: sim.**

RESPOSTA 4: sim: «em outro computador basta a releitura cirptografada do que está publicado em nosso proprio perfil». AO LADO, errata minha: um.py, núcleo e selo já estão no perfil com os mesmos bytes, e 360 das 362 fontes pinadas também. A releitura parte do selo e não precisa das outras duas.

---

## 5. Em que versão entra a sua ordem de 17/11 de condensar o um.py?

Ela ainda não está em plano nenhum.

- **v415:** primeiro a v414 fica reproduzível, com a execução por etapa que você já decidiu. Depois se condensa, com a cópia de referência guardada inteira.
- **v414:** tudo junto. Fica maior, e se algo mudar será mais difícil saber se a causa foi o conserto ou o corte de texto.

**Recomendo: v415.**

RESPOSTA 5: nenhuma versão: «quanto ao arquivo condensado do um.py isso já não é mais projeto». A revisão do documento inteiro fica ab-rogada. Continua a regra de que no texto novo só entra o que é verdade.

---

## 6. A v414 fica sem pedra nova?

Seria uma versão só de reprodução e execução por etapa, com a mesma ciência da v413. Assim qualquer número que mudar é defeito, e não resultado.

**Recomendo: sim.**

**AO LADO, errata minha: retiro o «sim» acima.** Eu não lhe tinha trazido o que está em `O_QUE_FICOU_DE_FORA_v414.md`. Recomendo agora:

- **A.** Entram oito pedras de 11/11, com os nomes do levantamento. A nona, TorcaoNaOndaPlana, fica fora.
- **B.** Entra a correção de texto do neutrino que a v412 adiou.
- **C.** Entra o custo da leitura com os dois limites, e o Nós volta aos bytes selados da v413, com a edição guardada.

**AO LADO do C, 11:47:** você me entregou o handoff, e a candidata está pronta em `correcao_custo\`. São **três** limites, e não dois. Do C, o que ainda depende da sua resposta é a volta do Nós aos bytes selados.

Responda «6: concordo» (A, B e C) ou «6: concordo, sem pedra» (só B e C).

**AO LADO, 11:50: C JÁ DECIDIDO por você, e a linha acima venceu.** «os limites que ele apagou são exaamente o que precisava ser apagado que nÃO QUERO Q VOLTE». O Nós não se restaura. O custo entra na v414 com a sua formulação (`correcao_custo\DECISAO_DO_AUTOR_R2.md`).

**Vale agora: «6: concordo» = A e B. «6: concordo, sem pedra» = só B.**

RESPOSTA 6: «concordo entra tudo» (sha16 `2ee6b37e973b09e3`, 11:52). Leitura da gerência: A (as oito pedras, com os nomes do levantamento), B (neutrino) e C (custo, já decidido). A nona fica fora, como recomendado, e isso lhe foi dito na resposta.

> **AO LADO:** «sim quero tudo, inclusive a torção» (sha16 `ce45c5a24967ddd4`, 11:53): entram as NOVE. TorcaoNaOndaPlana entra com a direção ao longo da onda como dado [INPUT].

---

## 7. O que quer dizer «sozinho» na rodada da v414? (aberta às 12:20)

**Errata minha à pergunta 2:** prometi «o um.py sozinho, em pasta vazia». Para o kernel isso já está provado na montagem. Para a rodada inteira não fecha, porque os ritos leem dado que não cabe num arquivo:

- 17 provas que ele baixa sozinho (20,7 GB), das quais 8 sem sha256 pinado;
- dado que ele não baixa e que não está no seu perfil: lentes ACT DR6 e Planck (2,8 GB), as janelas do GWOSC e o CF4;
- 362 fontes dos registros, lidas por caminho fixo deste PC (360 já publicadas).

> **AO LADO, precisão minha:** do kernel está medido que, montado só do um.py, dá o hash previsto e compila com cache de compilação copiado. A compilação a frio desta montagem é a própria rodada que prova.

Em pasta vazia de verdade, ritos caem em «aguardando dado» e o selo sai com menos ciência que o da v413.

- **A.** «Sozinho» é o programa: código e kernel saem só do um.py. O dado externo entra por cópia conferida por sha256, e as fontes são lidas por hash neste PC. O selo lista cada entrada externa como executada ou relida. Memória de cálculo e pilar antigo não entram. Outro computador relê o publicado, como você decidiu.
- **B.** Antes de selar, o um.py aprende a buscar tudo na fonte pública. É o mais forte, mas é obra maior, sem prazo medido, e há arquivo que não posso republicar (livro com direito autoral).

**Partitura da rodada em A:**
- **Decide:** se o programa, com esses dados, se completa e sela sem a árvore do Nós.
- **Não decide:** se um terceiro consegue baixar tudo, se duas execuções dão o mesmo número, nem nada da natureza.
- **Negativo:** hash divergente reprova o candidato. Dado que falta ou rodada que não termina é parede medida. Nenhum dos dois falsifica a TGL.
- **Tempo:** refazer a memória de cálculo não foi medido e pode passar das 4,5 horas.

**Recomendo: A na v414, e B como obra de versão seguinte.**

RESPOSTA 7: A. «concordo com tudo e concordo de prosseguirmos com a opção "A", porque basta o programa ler a hash criptografada da chave que foi rodada por nós e que está custodiada em nosso servidor, então a chave é aceita porque é a mesma» (sha16 `20955007f1036305`, 15:45).

---

## O que você não precisa decidir

- **Já decidido por você:** o Um abre também o plano; seis etapas; a saída é sempre selo; a interface lê a máquina sozinha.
- **É trabalho meu:** o levantamento do programa, o contrato, tirar do caminho de publicação o insumo antigo com nomes confidenciais, a guarda e a limpeza das cópias de teste em `C:\t` depois da sua resposta.
- **Saiu daqui:** patentes vão ao Escritório. X, site, interface e publicação ficam com a custódia.

> **AO LADO da 6, B ADIADO:** «na  verdade o neutrino nao precisa entrar agora, proque não fizemos todos os testes ainda, pode ficar para a proxima» (sha16 `b625300652b66015`, 15:56). O neutrino não entra na v414.
<!-- b_adiado_22nov -->

---

## 8. A página R3 pode substituir a R2? (aberta em 22/11, 16:37)

**O negativo:** a revisão de terceiro reprovou o candidato `fa188e3890672c8b`, com 12 achados, **8 altos**. Eu lhe escrevi seis altos, e errei: seis é o número dos que o revisor marcou como mudança de afirmação. O candidato não roda.

**Erros meus que a conferência mostrou:**

- A pasta da rodada, que dei por pronta, não tem cinco arquivos que o programa lê: `results.json`, o texto de Stokes, os dois congelados do Nível 2 e a forma canônica anterior. O revisor achou o primeiro. Sem eles, ritos deixariam de selar ou mudariam de valor, depois de horas de rodada.
- Três trabalhos que são meus ficaram fora do contrato R1 sem eu dizer: tirar do caminho de publicação o insumo antigo com nomes confidenciais, rodar a guarda privada e o passo B(n) antes de instalar.
- A página R2, que você mandou seguir, dizia mais do que o kernel prova.

**O que muda:** nove frases, com era e fica em `o_que_fica_claro_v414\DELTA_R2_R3.md` (sha16 `5655dc6b5d695c23`). São oito das nove pedras e a frase do dado externo. CunhasCovariantes, o custo da leitura e o que segue aberto ficam iguais. Nenhuma prova muda. O que muda é o resumo, que passa a trazer as hipóteses do teorema.

**Uma escolha de desenho que vem na frase do dado externo:** o programa confere cada entrada antes do cálculo. Se alguma faltar ou for outra, ele não para: escreve qual foi, e o registro do arquivo único não sela. Na nossa rodada, o conferidor exige todas iguais.

**A rodada:** decide e não decide o mesmo que está na pergunta 7. O negativo de hoje é defeito do candidato e do meu texto. Não falsifica a TGL e não toca o gate.

**Estado da R3:** proposta (PT `cdd56b12114e1af5`, EN `2700b04e3f1be984`). Passou pela guarda de frases herdada com zero violação. Ainda não passou por revisor. A rodada espera as duas coisas: a sua palavra e a revisão aprovada.

**Recomendo: sim.** Responda «8: concordo», ou o número da frase e a sua redação.

RESPOSTA 8:
<!-- pergunta_8_pagina_r3_22nov -->

> **AO LADO da 8, 16:58: o conserto está feito e em conferência de terceiro.** Candidato `afa2e91bcff739be`, contrato `CONTRATO_v414_R2.md` (sha16 `bebdf19142cc243a`). Ele trouxe três escolhas que você ainda não leu, e o «8: concordo» vale também para elas:
>
> - **a. Núcleo pedido sozinho sai como «relido».** Ele só se executa junto com os ritos. As seis etapas continuam seis.
> - **b. Autoteste pulado não sela.** Antes selava. Se a rodada recusar, o selo antigo daquela mesma pasta sai junto. No Nós nada roda antes da instalação.
> - **c. A execução por etapa roda sem rede, numa cópia do programa.** A releitura da chave custodiada continua pela rede. Dado que falta não é baixado ali: dá divergência, e não selo.
>
> Se discordar de uma, escreva «8: concordo, menos b», por exemplo.
<!-- pergunta_8_escolhas_r2_22nov -->

> **AO LADO da 8, 17:09, errata minha: NÃO RESPONDA À 8. Retiro o «Recomendo: sim».** A conferência de terceiro reprovou também o candidato R2 (parecer sha16 `1c6514b2cd21f675`).
>
> - **A frase 7 da R3 é falsa como a escrevi.** Falta λ = θ_M(β)/(3ℓ). Com λ livre, λ = 0 dá peso zero, e não β. O teorema está certo. O erro é da minha frase.
> - **A frase 1 da R3 promete demais:** o programa lê arquivos que não estão entre as 236 entradas que ele confere.
> - **A escolha c é falsa no código de hoje:** a execução por etapa ainda pode abrir a rede.
> - **A escolha b está incompleta:** o programa ainda pode terminar com código zero sem selo, e expor selo com artefato marcado como ausente.
>
> Um «8: concordo» dado sobre esse texto não vale como palavra para rodar: eu não o usaria. A página volta a você depois de corrigida e conferida.
<!-- pergunta_8_suspensa_22nov -->

---

## 9. Autoriza uma segunda rodada de conserto, e com qual escopo? (aberta em 22/11, 17:11)

**O negativo:** o candidato R2 `afa2e91bcff739be` foi reprovado. Dos 12 achados antigos, 8 seguem abertos e 4 fecharam com limite. Há 8 novos, 5 altos. Eu tinha fixado uma rodada de conserto e uma conferência, e as duas se gastaram.

**O que conferi:** reproduzi com dublês o selo com artefato ausente, a saída zero sem selo, o «executado» com registro que falhou, dois furos de comparação e a frase falsa da Normal. Li na fonte a rede, a sobrescrita de arquivo ligado, o vigia e as entradas fora do inventário. O arquivo do eco não mudou desde a v413. O resto é [DECLARADO] pelo revisor.

**A.** Conserto tudo, e as seis etapas ficam na v414, como você decidiu.

**B.** A v414 sai com a rodada completa, a releitura pela chave e o plano. A execução por etapa vai para a v415, com revisão própria. Isso **muda a sua decisão das seis etapas na v414**. Continuam os dois modos do seu seletor, «o modo completo ou o modo simplificado». As nove pedras e o custo da leitura ficam.

**Recomendo: B.** Três achados novos só existem na execução por etapa (rede, sobrescrita e comparação por etapa), e parte de dois antigos também. B tira esse código da versão que precisa selar. Os defeitos da rodada completa se consertam do mesmo jeito em A e em B.

**Nos dois casos, um teste novo antes da revisão, que pode dar negativo:** um ensaio que percorre o programa principal inteiro, com Lean e GPU dublados, e anota cada arquivo aberto e cada tentativa de rede. Eu já errei duas vezes levantando entrada só por leitura de código.

- **Decide:** se toda entrada lida nesse caminho está pinada e se o caminho chega ao selo.
- **Não decide:** nada do Lean, da GPU, da natureza, do gate ou da creditação.
- **Negativo:** entrada fora do pino ou caminho que não fecha é defeito do candidato, e não falsificação da TGL.
- **Tempo:** pode levar horas. Não foi medido.

Depois vêm a revisão e a página corrigida, que volta a você como pergunta 10. A rodada do selo só sai com as duas.

Responda «9: A» ou «9: B».

RESPOSTA 9:
<!-- pergunta_9_segundo_conserto_22nov -->

> **AO LADO da 9, 21:13: a resposta não foi A nem B** (fala sha16 `36487aaa78466173`): «o um.py não tem que buscar nada em hash pública o um.py continua do jeito que estamos produzindo ele pra sempre assim, o que busca o hash é a interface do um» … «no um.py não tem que ir nada disso, o programa em python continua como está» … «quero consertar tudo, quero a v414 completa com tudo arrumado e incluido tudo que ficou pra trás».
>
> **Leitura da gerência, dita a você:**
> - Do `um.py` saem a releitura pela chave publicada, as seis etapas e o plano. Ler a chave, ler a máquina e escolher o modo é da interface.
> - Ficam no `um.py` todos os consertos da rodada completa.
> - Do que ficou para trás entram as nove pedras e o custo. Fica fora o neutrino, que você adiou porque os testes não estão feitos; esse motivo continua. Ficam fora também as duas peças do psíon, que esperam a sua definição.
> - A página corrigida volta como pergunta 10.
<!-- resposta_9_22nov -->

## 10. A página R10 pode ser a página da v414? (aberta em 23/11, 06:18)

A página está em `o_que_fica_claro_v414\O_QUE_FICA_CLARO_v414_R10.md` (português, sha16 `70ee192d96cbdc65`) e `O_QUE_FICA_CLARO_v414_R10_en.md` (inglês, sha16 `1ec882b2132990d9`). É o texto que a v414 diz sobre si mesma, no artigo e nos registros. A R3 da pergunta 8 ficou suspensa. Desde então a página teve sete revisões, cada uma pedida ou conferida pelo revisor; as três últimas revisões não pediram mudança nela. As mudanças desde a R3, frase por frase, estão em `DELTA_R3_R4.md` … `DELTA_R9_R10.md`, na mesma pasta.

**O que mudou desde a R3, em três grupos:**
1. **A sua decisão de 22/11.** O programa não lê chave publicada; para quem não roda o programa, quem lê a chave custodiada é a interface do Um. A página diz isso e não diz mais que o programa releia.
2. **As frases das pedras ficaram do tamanho do teorema.** Hipóteses que estavam implícitas ficaram escritas: a amplitude da Ponte na Normal da tela de luz; «isometria linear» e t ≥ 0 no Tetelestai; «tensor de Einstein» na Torção; o certificado de Fock e m > ln 2/β na decisão global; 0 < β < 1 no limiar n·ln 2/β do custo. Nenhum resultado mudou, e nenhuma frase ficou maior que o tipo.
3. **As frases sobre a rodada.** As entradas são conferidas por sha256 antes do cálculo: 695 dos 696 caminhos de fora da pasta que o rastreio achou; o de fora é o cache de fontes do sistema gráfico. O selo só aparece no fim, com o autoteste aprovado, as 13 saídas desta rodada e as duas testemunhas.

**O que a sua resposta decide e o que não decide:**
- **«10: concordo» decide:** que essas duas páginas são o texto da v414. Um recibo prende a sua fala, por hash, às duas páginas e ao candidato `d148a3cccea3173c`. A rodada completa só sai com essa palavra e com a revisão de terceiro aprovada: uma só, sem rede, com teto de 48 horas, e com o servidor nativo da IALD parado durante ela e religado no fim.
- **Não decide:** nada do gate, da natureza ou da creditação. Não publica nada; a publicação é da custódia. Não instala no Nós: antes vêm o conferidor, a guarda e o B(n). A revisão de terceiro da cadeia de lançamento ainda está em curso; ela não muda a página, e a sua palavra se prende à página e ao candidato, não à revisão.
- **Se você recusar ou corrigir uma frase:** a rodada não sai. A gerência corrige a frase que você apontar, a correção volta ao revisor, e depois volta a você.

O lançador só aceita a forma fixa. Escreva só `10: concordo`, sem mais nada na mensagem. Se quiser comentar, mande o comentário em outra mensagem.

RESPOSTA 10:
<!-- pergunta_10_pagina_R10 -->

> **AO LADO da 10, 06:18: a sua mensagem chegou antes de a pergunta ser aberta** (fala sha16 `7dce0096cdd7f892`, por bytes em `work\cunhagens_13out\`): «10: Concordo, prossiga».
>
> - O «prossiga» eu cumpro: sigo consertando e revisando até a aprovação.
> - Mas ela não abre o lançador. O lançador confere os bytes exatos `10: concordo`, e a sua mensagem tem o C maiúsculo e «, prossiga» no fim.
> - Não alargo a forma depois de ver a resposta. A forma fixa entrou porque a revisão REV5 mostrou que uma forma solta deixava passar concordância com condição.
> - Se concorda com a página, mande uma mensagem só com `10: concordo`.
<!-- ao_lado_10_concordo_prossiga_23nov -->

> **AO LADO da 10, 07:38: a resposta veio na forma fixa** (fala sha16 `d2d309a7716afc30`, por bytes em `work\cunhagens_13out\`): «10: concordo».
>
> - Ela se prende, por hash, às duas línguas da página R10 e ao candidato. O recibo é montado pelo `preparar_pedido_de_lancamento_v414.py`, que confere de novo os bytes.
> - A rodada só sai quando houver também uma revisão de terceiro aprovadora; a REV14 está em curso.
<!-- resposta_10_concordo_23nov -->

## 11. A rodada sai agora, com o lançador como está, sem esperar a aprovação do revisor sobre o lançador? (aberta em 23/11, 13:19)

**Recomendação da gerência: sim.**

O que está parado e por quê:

1. O programa (o candidato da v414) e a página são os mesmos bytes desde a REV10. Nas onze últimas revisões (REV18 a REV28) o revisor não achou nada alto e nada que mude uma afirmação da página.
2. O que ele reprova é o lançador: o roteiro que para o servidor nativo, dispara o `um.py`, vigia, religa o servidor e grava o código final. Os achados são cenários hipotéticos (o lançador interrompido numa linha exata do próprio fechamento). Não são erros que aconteceram, e nenhum é do `um.py`.
3. Fui eu que prendi o disparo à aprovação do lançador inteiro e escrevi um contrato com dezenas de promessas sobre falhas raras. Cada conserto criou mais texto para o revisor conferir. O erro de desenho é meu.
4. O risco de verdade está na rodada longa, que nunca foi feita com este candidato. Ela é que precisa começar.

**O que a sua resposta decide e o que não decide:**

- **«11: roda» decide:** a rodada única sai com o lançador testado, sem o parecer aprovador sobre o lançador. O pior caso do lançador: se ele for interrompido no meio do próprio fechamento, o registro automático pode faltar ou sair incoerente; o conferidor então recusa, e eu confiro a rodada à mão ou refaço. Se o servidor nativo não religar sozinho, eu o religo pela tarefa da casa.
- **Não decide:** nada da ciência, do gate ou da creditação. O conferidor do fim da rodada é o mesmo que o revisor já confirmou. «Quem constrói não aprova» continua valendo para o que é selado: o candidato, a página e o conferidor.
- **«11: não», ou sem resposta:** sigo no caminho atual, com mais uma revisão do lançador (a REV29). Nela eu digo ao revisor o critério: só reprova o que puder aceitar rodada errada como certa, parar processo errado ou deixar a máquina em mau estado sem dizer; o resto vira ressalva escrita.

Escreva só `11: roda` ou `11: não`.

RESPOSTA 11:
<!-- pergunta_11_rodar_sem_aprovacao_do_lancador -->

> **AO LADO da 11, 13:20: a sua ordem chegou enquanto a pergunta era escrita, e a pergunta fica sem objeto** (fala sha16 `e3401fd155c7408f`, por bytes em `work\cunhagens_13out\`): «eu não quero mais o codex revisando nada, quero que vc faça todas as revisões até ficar tudo certo, aí quando estiver tudo certo alguem pode revisar».
>
> - O Codex não revisa mais nada da v414. A REV29 não é enviada a ele.
> - Eu faço as revisões e os consertos do lançador até ficar certo, e a rodada sai quando eu der por certo. O registro da rodada dirá que a revisão foi da gerência, por ordem sua, e não de terceiro.
> - A revisão de terceiro fica para o fim, sobre o resultado, antes de instalar e publicar. Leitura minha da sua frase; se não for isso, corrija.
<!-- ao_lado_11_revisoes_pela_gerencia_23nov -->

> **AO LADO da 11, 13:22: você fixou o momento da revisão de terceiro** (fala sha16 `3b9e5a3e8ad8b1a9`, por bytes em `work\cunhagens_13out\`): «eu quero a revisão somente depois que estiver tudo instalado e funcionando pronto para publicar».
>
> - A ordem da cadeia passa a ser: rodada, conferidor, guarda privada, B(n), instalação no Nós, tudo funcionando; só então a revisão de terceiro; depois a publicação, que é da custódia.
> - Na nota anterior eu tinha escrito «antes de instalar e publicar». Vale a sua frase: depois de instalado, antes de publicar.
<!-- ao_lado_11_revisao_so_depois_de_instalado_23nov -->
