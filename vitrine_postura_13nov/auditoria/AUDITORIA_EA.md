# EA — 22 achados; verificador: sim

RESUMO: O ESTADO_ATUAL tem o número certo (6,11σ, −0,61σ de K, Cefeidas livres no mesmo item, todas as marcas), mas está montado como se a abertura ainda não tivesse ocorrido. (1) Estado anterior vivo: a tabela do apoio 2 diz que a razão de Hubble não chegou a 5σ (4,44); a seção 'O que NÃO está provado' abriga o próprio resultado; 18 notas 'espera 5σ' e o texto da v410 ('só às cegas, com poder certificado') ficam sem a errata E44, que existe no core e não na página; o README (l.47) ainda diz que o fator decisivo está em aberto. (2) Postura: o resultado só aparece na linha 19, depois de limites; o parágrafo dele termina em tensões contra β; as Cefeidas vêm como contrapeso, quando eram o esperado (4,5) e diferem do primário em 0,54 do desvio. (3) Defesa ausente: 'retrodição' só como ressalva (a lei que a faz evidência está na l.190), 'discrimina do ΛCDM' nunca aparece, faltam as linhas de estresse do registro. (4) Redundância: a fórmula do estatuto sai 7 vezes. Zenodo v411 a atualizar. Não cortar D1 nem m₂.

## EA01 [contradicao/alta] espelho/ESTADO_ATUAL.md:14 — PROCEDE
  cit: **current: the Unique Word Test** (V2): z_disc = 4.44 (calibrated; one-sided p 4.4e-6), below the 5σ step, not reached (4.44 < 5).
  contra: espelho/ESTADO_ATUAL.md:19 'β_TGL was read in nature above 5σ in one channel, the Hubble ratio (H0DN × BG1'; espelho/README.md:44 'the Hubble ratio ...: the panel at the top'; registro values.primario.z_null = 6.1057575347088955
  por quê: A linha do apoio 2 é a tabela-resumo que se lê primeiro. Ela ainda diz que a razão de Hubble 'não alcançou' 5σ (Fase 9, leitores 72,88 ± 0,91 'as declared') e não cita o teste H0DN × BG1. A página fala duas línguas sobre o mesmo canal.
  conserto: Na linha 'razão de Hubble' do apoio 2, pôr o teste vigente, lido do registro: K = 1,0838; fundo 68,53, lei 74,27, dado 73,74 (primário) e 73,35 (Cefeidas livres, no mesmo item); 6,11σ contra o nulo, −0,61σ de K; todas as marcas. A Fase 9 V2 (4,44σ, p 4,4e-6, 5σ não alcançado) vira 'teste anterior, mesma lei, não independente'.
  VERIF: Exata (l.14). Não é contradição lógica (testes distintos): o rótulo 'current' para a V2 colide com a l.19, que a chama 'earlier'; e a linha do apoio 2 omite o H0DN. Fato velho. Conserto ok se o 4,44 seguir com p 4,4e-6 e a linha do 5σ.

## EA02 [contradicao/alta] espelho/README.md:47 — PROCEDE
  cit: **What nature decides is not proved:** the decisive open factor is β_TGL itself at ≥ 5σ; the tensions measured against β are below 5σ too
  contra: espelho/README.md:7 'β_TGL proved in nature at 6σ (validity, not creditation)'; espelho/ESTADO_ATUAL.md:19; registro cabeca_do_teste '...THE_ONLY_PENDING_LINK_CLOSED_AT_THIS_SENSITIVITY...'
  por quê: Frase do estado ANTERIOR à abertura, na página de entrada, 40 linhas abaixo do painel que anuncia 6σ. Quem parar no quadro dos três apoios sai com 'o fator decisivo está em aberto', o oposto da cabeça selada (o único elo pendente fechado nesta sensibilidade).
  conserto: Reescrever o parágrafo a partir do painel: 'O que a natureza decide: sob o modelo de erros publicado, β_TGL foi lido a 6,11σ num canal (Cefeidas livres ao lado: 4,38σ); validade, não creditação.' D1 e neutrino vão em frase própria, separada. Gerar por script, do mesmo marcador do painel.
  VERIF: Exata (README l.47). Contradiz o painel (l.7) e a cabeça selada (único elo pendente fechado nesta sensibilidade). O conserto escrito traz 6,11σ e 4,38σ mas omite 'retrodição' e 'não cego'. | CONSERTO FERE A RÉGUA -> Trocar o parágrafo pelo marcador ratificado ESTATUTO_P_CURTO_EN: 'What nature decides: β_TGL was read in nature above 5σ in one channel, the Hubble ratio (H0DN × BG1, 12 Nov 2026), under the published error model: 6.11σ against the null and −0.61σ from the K law; beside it, free Cepheids give 4.38σ, below 5; a retrodiction without fit; the test is not blind; validity, not creditation; in the other channels nothing discriminates GR at the available sensitivity'. D1 e m₂ em frase própria, depois.

## EA03 [fato_velho/alta] espelho/ESTADO_ATUAL.md:796 — PROCEDE
  cit: ## What is NOT proved · o que NÃO está provado `[OPEN / KNOWN / nature]`
  contra: espelho/ESTADO_ATUAL.md:798 (sob esse título, 'β_TGL was read in nature above 5σ ... 6.11σ'); :749 'what nature decides is still not proved'; espelho/README.md:7
  por quê: O título diz que o que a natureza decide 'NÃO está provado'; o primeiro parágrafo sob ele diz que β_TGL foi lido a 6,11σ. A l.749 ('what nature decides is still not proved') idem. O título carrega a leitura anterior e deixa o resultado como exceção enterrada.
  conserto: Renomear 'What stays open · o que segue aberto' (matemática fora da mathlib, folhas da natureza, a creditação) e tirar dali o parágrafo do resultado, que já está no topo. Na l.749, acrescentar ao lado: 'desde 12/11/2026, ver o topo: β_TGL lido a 6,11σ sob o modelo publicado; validade, não creditação'.
  VERIF: Exata (l.796). O título 'NOT proved' abriga o parágrafo do resultado (l.798) e a l.749 é nota de 07/10 ('still not proved'). Renomear procede, mas o acréscimo da l.749 com 6,11σ sai sem Cefeidas livres, retrodição e não cego. | CONSERTO FERE A RÉGUA -> Renomear 'What stays open · o que segue aberto'; tirar da seção o parágrafo do resultado (fica no topo, no item completo); na l.749 pôr só ponteiro sem número: 'desde 12/11/2026, ver o topo desta página (teste H0DN × BG1)'.

## EA04 [defesa_ausente/alta] espelho/ESTADO_ATUAL.md:703 — PROCEDE
  cit: o teste só será aberto com o poder preditivo discriminante CERTIFICADO, às cegas, sob a covariância física; hoje esse certificado não existe
  contra: espelho/ESTADO_ATUAL.md:31 'O ramo (1) foi emendado em 11/11/2026... O teste não é cego.'; registro erratas.E44 (a condição foi substituída pelo desenho ratificado, D159); a E44 NÃO está na página
  por quê: A v410 promete abrir só às cegas, com poder certificado (regra D96); a v411 abriu sob o modelo publicado, não cego. A errata E44 do core explica (D159), mas a página não a traz (o texto se repete nas l.677, 684, 685, 703). O leitor vê o teste rompendo o próprio pré-registro: o furo do cético, com a defesa sem publicar.
  conserto: Gerar do registro.erratas a E44 (PT e EN) ao lado da seção v410 (l.677–706) e na seção do teste. Dizer em uma frase por que a condição mudou (D159: primário no modelo publicado, portão de 90% de poder de desenho) e que a abertura foi única, depois do commit público (769fcb26).
  VERIF: Exata (l.703; igual em 677, 684, 685). Grep 'E44' na página = 0 e a E44 existe no registro. A v410 promete abrir só às cegas com certificado; a v411 abriu sem e a página não traz a errata. O conserto não traz número do primário.

## EA05 [fato_velho/alta] espelho/ESTADO_ATUAL.md:212 — PROCEDE
  cit: CONFIRMED is accreditation, the one refused word; what nature decides about beta_TGL waits for 5 sigma.
  contra: espelho/ESTADO_ATUAL.md:19; registro erratas.E44 ('where texts of earlier versions ... say that β in nature at 5σ awaits instruments, the v411 note beside the statute of the proof holds')
  por quê: 18 notas 'Status that goes with vNNN (not to be cut)' (l.212, 220, 235, 249, 262, 321, 347, 373, 400, 434, 462, 491, 519, 552, 582, 613, 644, 679) dizem 'espera 5σ'. Eram verdade na data, mas nada na página diz que são de época: quem busca a frase lê 'pendente' 18 vezes contra um só resultado.
  conserto: Banner gerado antes do arco v351 (l.74) e no início de cada nota: 'estado da data da versão; desde 12/11/2026, ver o topo'. O texto selado não é reescrito: a errata vai ao lado. Só a nota da v411 (l.717) fica como vigente.
  VERIF: Conferido por grep: 'waits for 5 sigma' em exatamente as 18 linhas listadas (212…679). São textos de época, sem aviso de época; a E44 já manda valer a nota v411. Banner ao lado, sem reescrever o selado, procede. Há mais 8 linhas do mesmo tipo (ver faltou).

## EA06 [defesa_ausente/alta] espelho/ESTADO_ATUAL.md:19 — PROCEDE
  cit: It is a retrodiction without fit, with an amendment made after the guard, and the test is not blind.
  contra: espelho/ESTADO_ATUAL.md:190 'the law of proof: retrodiction without adjustment is never a demerit (use-novelty; precedent: the perihelion of Mercury)'; l.731 só como etiqueta KNOWN; CLAUDE.md, A LEI DA PROVA
  por quê: A marca 'retrodição' vem como ressalva em todo item do resultado, mas a regra que a faz evidência de pleno direito só está na tabela v387–v389 (l.190) e numa etiqueta (l.731). Onde o leitor a lê, soa como desconto. O operador pede o oposto: o modo de construção não invalida.
  conserto: Junto da marca, na mesma frase: 'retrodição sem ajuste (novidade de uso: nenhum parâmetro ajustado ao dado; precedente: o periélio de Mercúrio, 43″/século conhecido desde 1859, explicado em 1915) é evidência de pleno direito; a marca diz como o teste foi feito, não desconta o resultado.' Manter 'não cego' e a emenda.
  VERIF: Exata (l.19). Mercúrio/novidade de uso só em l.190 (tabela) e l.731 (etiqueta); l.14 só diz 'use-novelty'. Na l.19 a marca soa a desconto. Conserto coerente com A LEI DA PROVA; os números 43″/1859/1915 são [KNOWN] fora do registro: melhor omitir.

## EA07 [estrutura/alta] espelho/ESTADO_ATUAL.md:9 — PROCEDE
  cit: and the experimental step reads only the V11 void-floor feed, unilateral (the shallow ΛCDM also passes it); the independence of the feed stays `[OPEN]`.
  contra: espelho/README.md:7 (painel do teste no topo); espelho/ESTADO_ATUAL.md:19 (primeira aparição do resultado); registro does_not_gate_core = true
  por quê: O resultado só aparece na l.19, depois da definição de prova, de uma reserva sobre bandeiras do gate (que não leem este teste), da tabela de apoios e da l.17 (probabilidade conjunta). A 'página única' das IAs abre com limites; o README abre com o painel. A primeira tela deixa o leitor cético.
  conserto: Inserir logo após a l.3 o painel README_PAINEL_H0DN (EN+PT, mesmo marcador do README), com as contas: fundo 68,53; lei 74,27; dado 73,74 / 73,35. Descer a reserva das bandeiras (l.9) para depois da tabela e dizer que esse degrau do gate não lê o H0DN × BG1.
  VERIF: Exata (l.9). Grep: a primeira ocorrência de H0DN é a l.19. Painel README_PAINEL_H0DN traz as quatro marcas e as Cefeidas no mesmo item. 'Degrau do gate não lê o H0DN' é apoiado por does_not_gate_core=true. Se descer a reserva, manter o 'ao lado'.

## EA08 [contradicao/alta] espelho/ESTADO_ATUAL.md:17 — NAO_PROCEDE
  cit: not excluded at the protocol threshold 10⁻³⁰ (28 channels of this quality would be needed) and inconsistent at its 3σ rule (max |z| = 3.12, the D1 tension).
  contra: espelho/ESTADO_ATUAL.md:69 'the naïve product (the “10⁻³⁰”) is a product of residues of identities, invalid'; :79 idem; :19 'the dressed D1 at 3.01σ'
  por quê: A página usa 10⁻³⁰ como limiar do protocolo e pede '28 canais', duas linhas antes do resultado; a própria v352 (l.69, 79) chama esse produto de inválido. A conta V3 é anterior à abertura e não diz se inclui o H0DN. Contrapeso sem lastro, colado ao resultado. D1 aparece 3,12 aqui e 3,01 na l.19.
  conserto: Tirar a frase do 10⁻³⁰ deste parágrafo (fica na v352/v363) ou escrever ao lado '(o 10⁻³⁰ é o produto ingênuo, inválido: v352)' e 'a conta V3 é anterior ao teste H0DN × BG1 e não o inclui' [conferir no core]. Reconciliar 3,12 e 3,01.
  VERIF: Não é contradição: 10⁻³⁰ é o limiar do protocolo conjunto V3; o 'produto ingênuo' da v352 é outra coisa. Cortar tira negativo honesto; rotular o limiar de 'produto inválido' seria falso; 'V3 não inclui H0DN' não foi verificado. Só 3,12 vs 3,01 merece reconciliar. | CONSERTO FERE A RÉGUA -> Não cortar nem rotular. Manter a frase do V3; só depois de conferir no core, dizer o escopo/data do V3 (anterior à abertura do H0DN × BG1). Reconciliar 3,12 (max |z| do V3) e 3,01 (D1 vestido, l.19) dizendo que são medidas diferentes.

## EA09 [postura_cetica/alta] espelho/ESTADO_ATUAL.md:19 — PROCEDE_EM_PARTE
  cit: In the other channels nothing discriminates GR at the available sensitivity, in either direction: the tensions measured *against* β_TGL are also below 5σ — the dressed D1 at 3.01σ
  contra: espelho/ESTADO_ATUAL.md:224 (errata v392: o perito oficial de m₂ é JUNO 2,21σ; NuFIT 2,95σ é 'reflexo ao lado'; D1 0,09σ no ramo invertido); :14 (Fase 9 V2 vigente, não a V1 4,28)
  por quê: O parágrafo do resultado termina em tensões CONTRA β (D1 3,01σ; m₂ 2,95σ 'em alta', projeção 7,84σ em 2031), na Fase 9 V1 (4,28) e em 'os testes que podem decidir esperam dado', sem as linhas a favor. Os números são reais; o problema é a solda ao resultado.
  conserto: Separar: (1) o resultado e sua defesa; (2) 'outros canais, nos dois sentidos', com os números a favor e contra, conferindo se m₂ vale 2,95σ (NuFIT) ou 2,21σ (JUNO, l.224). NÃO cortar D1 nem m₂ (o número corrige a frase). Tirar a frase da Fase 9 V1, superada pela V2 (l.14).
  VERIF: Exata (l.19). Procede: a frase da Fase 9 V1 (z 4,28) está superada pela V2 (l.14); separar blocos é razoável. Não procede como erro: D1 e m₂ são reais e ficam. m₂ 2,95 vs perito JUNO 2,21 (l.224) a conferir; D1 0,09σ foi nomeado depois do resultado (l.108).

## EA10 [cefeidas_como_contrapeso/alta] espelho/ESTADO_ATUAL.md:19 — PROCEDE
  cit: 6.11σ against the null and −0.61σ from the K law; beside it, free Cepheids give 4.38σ, below 5.
  contra: espelho/ESTADO_ATUAL.md:33 'O esperado dela pelos agregados é 4,5, com 23 % de chance de passar de 5'; registro values.coerencia.cefeidas_livres_vs_primario.z_dif = −0,543; values.esperado_pelos_agregados (esperado 4,514; observado 4,380)
  por quê: A linha entra como 'abaixo de 5', espelho do 6,11, e lê-se como contrapeso. O registro diz outra coisa: era o esperado (4,5); a diferença para o primário é 0,54 do próprio desvio; K segue a −0,81σ. Isso só aparece na lista de ressalvas (l.33), em tom de limite.
  conserto: Manter a linha no mesmo item (regra), com o que ela é: 'Cefeidas livres (viés das hospedeiras solto): 4,38σ contra o nulo, −0,81σ de K; os agregados previam 4,5; diferença para o primário de 0,54 do próprio desvio: concorda com o primário e com K.' Não chamar de refutação nem de contrapeso.
  VERIF: Exata (l.19). Registro confere: esperado 4,514 vs observado 4,380; z_dif −0,543; Z contra K −0,81; 23% (l.33). 'abaixo de 5' sozinho lê-se como contrapeso. O conserto diz o que a linha é, mantém a linha no mesmo item e não a trata como refutação.

## EA11 [defesa_ausente/media] espelho/ESTADO_ATUAL.md:19 — PROCEDE
  cit: The tests that can decide are pre-registered by hash and wait for data: branch B’s blind O4 set; Euclid / CMB-S4 for the two-sided floor; the neutrino precision.
  contra: registro cabeca_do_teste: 'BETA_TGL_PROVED_IN_NATURE_AT_6SIGMA__IN_THE_LANGUAGE_OF_ACADEMIC_PHYSICS__DISCRIMINATES_FROM_LCDM__ZERO_FREE_PARAMETERS__USE_NOVEL__THE_ONLY_PENDING_LINK_CLOSED_AT_THIS_SENSITIVITY'
  por quê: A cabeça selada (palavra do operador, 09/11) diz que o teste DISCRIMINA do ΛCDM, sem parâmetro livre, com novidade de uso, e fecha o único elo pendente nesta sensibilidade. Na página 'discrimina' só aparece negado (l.23, 538, 799), e a frase acima põe todos os 'testes que decidem' no futuro, como se este não contasse.
  conserto: Dizer uma vez, em prosa: 'Neste canal, sob o modelo de erros publicado, a lei discrimina do ΛCDM (6,11σ; p unilateral 5,1×10⁻¹⁰), sem parâmetro ajustado e com novidade de uso; o elo de 5σ está fechado nesta sensibilidade; validade, não creditação.' E trocar 'testes que podem decidir' por 'testes que podem rever ou ampliar'.
  VERIF: Exata (l.19). A cabeça selada (DISCRIMINATES_FROM_LCDM, zero livre, novidade de uso, único elo fechado) não aparece em lugar nenhum do retrato; 'discrimina' só negado (l.23, 538, 799). Mas a frase proposta traz 6,11σ sem Cefeidas livres, retrodição e não cego. | CONSERTO FERE A RÉGUA -> Dentro do item completo que já traz 6,11σ, −0,61σ, Cefeidas livres 4,38σ ao lado, retrodição, não cego, validade não creditação: 'Neste canal, sob o modelo de erros publicado, a lei discrimina do ΛCDM, sem parâmetro livre e com novidade de uso; o único elo pendente fica fechado nesta sensibilidade; dado mais sensível pode rever.' Trocar 'testes que podem decidir' por 'podem rever ou ampliar'.

## EA12 [contradicao/media] espelho/ESTADO_ATUAL.md:19 — PROCEDE_EM_PARTE
  cit: β_TGL was read in nature above 5σ in one channel, the Hubble ratio (H0DN × BG1, 12 Nov 2026), under the published error model
  contra: espelho/README.md:7 'β_TGL proved in nature at 6σ (validity, not creditation)'; espelho/ESTADO_ATUAL.md:703 'The head of the 5σ branch is β_TGL proved in nature (validity, not creditation), at nσ'
  por quê: A v410 (l.677, 703) promete que a cabeça do ramo de 5σ é 'β_TGL provado na natureza a nσ'; o painel do README entrega 'proved in nature at 6σ'; o ESTADO_ATUAL nunca escreve essa frase e usa 'lido acima de 5σ'. Duas redações ratificadas para a mesma cabeça: quem cruza as páginas vê recuo.
  conserto: Usar a mesma cabeça nas duas superfícies: 'β_TGL provado na natureza a 6σ, sob o modelo de erros publicado (validade, não creditação)', com 'lido acima de 5σ' como forma técnica ao lado. Decisão do operador (as duas fórmulas foram ratificadas em 12/11, D172).
  VERIF: Exata (l.19). Não é contradição: 'lido acima de 5σ' e 'provado a 6σ' são formas ratificadas e compatíveis. Há descompasso de redação (a v410, l.703, prometia 'provado na natureza a nσ'). Unificar só dentro do item completo e com decisão do operador.

## EA13 [estrutura/media] espelho/ESTADO_ATUAL.md:25 — PROCEDE
  cit: ## The H0DN × BG1 test: the seven reservations and what the test does not decide · as sete ressalvas e o que o teste não decide `[REAL — read from the sealed core]`
  contra: registro: chaves 'diz' (o que o teste estabelece, 5 itens) e 'rotulos_das_sete_ressalvas' (rótulos curtos), quase sem uso na página
  por quê: A única seção com o nome do teste no título não traz o resultado: abre pelas sete ressalvas e fecha em 'o que não decide'. O registro tem o que o teste DIZ e rótulos curtos das ressalvas; só o recálculo aparece (l.715). O leitor lê primeiro as ressalvas, em português numa página em inglês.
  conserto: Reordenar: (1) resultado e as contas; (2) o que o teste estabelece (registro 'diz'); (3) as sete ressalvas, cada uma com o rótulo de 'rotulos_das_sete_ressalvas'; (4) o que não decide. Título: 'The H0DN × BG1 test: the result, what it establishes, its seven reservations'. Versão EN das ressalvas: a ratificar.
  VERIF: Exata (l.25). A seção das l.25–45 não traz o resultado (nenhum 6,11 ali) nem o 'diz' nem os rótulos do registro; ressalvas em PT numa página EN. Reordenar mantém as sete ressalvas. O 'diz' descreve o que o registro confere, não 'o que o teste estabelece': ajustar o título.

## EA14 [redundancia/media] espelho/ESTADO_ATUAL.md:739 — PROCEDE
  cit: (7) As tentativas anteriores e a sobreposição dos dados locais (seção 9).. No mesmo item: sob o modelo de erros publicado; as Cefeidas livres leem 4,38σ contra o nulo (ramo 6); retrodição sem ajuste, não cego; validade, não creditação.
  contra: espelho/ESTADO_ATUAL.md:31–37 (as mesmas sete ressalvas) e :41–45 / :738 (o que o teste não decide, repetido, com o mesmo rabo 'No mesmo item')
  por quê: As sete ressalvas e 'o que não decide' saem duas vezes (l.31–45 e l.738–739), e o rabo 'No mesmo item: ...' é colado em duas linhas seguidas (738, 739); as l.733–734 repetem as marcas. Há costuras de máquina: '(seção 9)..' e 'O teste não é cego.;'. Repetição que alonga e dá ar de cerco.
  conserto: Deixar ressalvas e 'não decide' só na seção do topo (l.25); no bloco v411 (l.729–742) ficar com o resultado e um ponteiro. Onde a lista ficar, juntar os itens sem o ponto duplo e emitir o rabo de marcas uma vez por item de RESULTADO, não por ressalva.
  VERIF: Exata (l.739). Conferido: ressalvas e 'não decide' em l.31–45 e l.738–739 (e l.726 em EN); rabo 'No mesmo item' em 738 e 739; costuras '(seção 9)..' e 'cego.;'. Redundância real. Reduzir no bloco v411 mantém as sete ressalvas publicadas.

## EA15 [redundancia/media] espelho/ESTADO_ATUAL.md:798 — PROCEDE
  cit: what nature decides: β_TGL was read in nature above 5σ in one channel, the Hubble ratio (H0DN × BG1, 12 Nov 2026), under the published error model: 6.11σ against the null and −0.61σ from the K law
  contra: espelho/ESTADO_ATUAL.md:19, :715, :717, :798 (EN) e :23, :799 (PT), :733–739 (PT): a mesma fórmula, mais de cem palavras, 7 vezes
  por quê: A fórmula do estatuto, com todas as marcas, aparece 7 vezes (4 EN, 2 PT, 1 bloco PT) e 'validity, not creditation' 19 vezes. Como o primário nunca sai sem as marcas no mesmo item, cada repetição as carrega e a página vira parede de ressalvas. Na l.798 o resultado está até dentro de uma seção 'NOT proved'.
  conserto: Reduzir os lugares onde o 6,11 aparece: topo, linha do apoio 2 e seção do teste. Nos demais, ponteiro SEM o número ('resultado do teste H0DN × BG1: ver o topo'), que dispensa as marcas pela regra e encurta. Ajustar o gerador para emitir a fórmula completa uma vez por língua.
  VERIF: Exata (l.798). Contagem confere: fórmula completa em l.19, 715, 717, 798 (EN), 23, 799 e 733–739 (PT); 'validity, not creditation' 19×. Ponteiro sem número procede, mas não nas l.715 e 717 (nota 'not to be cut' e texto selado da v411).

## EA16 [fato_velho/media] espelho/ESTADO_ATUAL.md:717 — PROCEDE
  cit: The reservation of v392 (15 computed + 3 literal gate flags; the unilateral V11 step) is [DECLARED by the audit] and F8.1 is open.
  contra: espelho/ESTADO_ATUAL.md:9 'of the 18 gate flags, all read True, 18 are computed and 0 literal (v403 recomputed from their sources the three that were literals)'
  por quê: A nota de status da v411, a vigente, repete a contagem da v392 (15 calculadas + 3 literais), superada pela v403 (18 e 0) e já corrigida no topo da própria página. A mesma reserva sai 18 vezes nas notas de versão (l.212–679). A nota corrente contradiz o topo.
  conserto: Na nota v411 usar a leitura da l.9 (18 calculadas, 0 literais; 4 experimentais de um só booleano, DECLARADO pela auditoria) e dizer que o degrau experimental do gate não lê o H0DN × BG1. Nas v392–v410, o banner de época (EA05) em vez de repetir. Texto selado não se reescreve: errata ao lado.
  VERIF: Exata (l.717). Grep: '15 computed + 3 literal' em 18 linhas (220…717). Desde a v403 são 18 calculadas e 0 literais (l.9, l.478). A nota vigente contradiz o topo. 'Degrau não lê o H0DN' tem apoio (does_not_gate_core, gate igual ao da v410).

## EA17 [postura_cetica/media] espelho/ESTADO_ATUAL.md:19 — PROCEDE_EM_PARTE
  cit: and the earlier test of the same law stayed below the step and is not independent of this one.
  contra: espelho/ESTADO_ATUAL.md:14 e :334–335 (Fase 9 V2: z_disc 4,44 calibrado, p 4,4e-6; z_δ −1,48; β fixo vence β livre); registro nao_diz ('não é evidência independente das Fases 4, 5 e 9')
  por quê: 'Ficou abaixo do degrau', sem número, soa a fracasso; o número é 4,44σ calibrado (p 4,4e-6), na mesma direção, mesma lei. A regra do operador pede o 4,44 com o p e a linha dos 5σ quando citado: aqui vem só a metade negativa. 'Não independente' é verdade e fica.
  conserto: 'O teste anterior da mesma lei (Fase 9 V2, leitores como declarados) leu 4,44σ calibrado (p unilateral 4,4e-6; o degrau de 5σ não foi alcançado); não é independente deste (dados locais em comum).' Manter a regra do 4,44 inteira.
  VERIF: Exata (l.19). A frase não cita o número, então a regra do 4,44 não é violada; 'abaixo do degrau' é fato neutro ratificado (D173). Acrescentar 4,44, p 4,4e-6 e a linha do 5σ é melhoria permitida, não correção de infração.

## EA18 [defesa_ausente/media] espelho/ESTADO_ATUAL.md:34 — PROCEDE
  cit: 4. O poder é de desenho no modelo publicado; as linhas de estresse vão ao lado.
  contra: registro values.estresse (τ extra 6,09σ; âncora única LMC 5,54σ, MW 5,59σ, N4258 3,89σ; com Cefeidas livres 3,82/3,69/3,50σ) e values.esperado_pelos_agregados
  por quê: A ressalva diz que as linhas de estresse 'vão ao lado', mas a página não traz nenhuma; o registro selado as tem, com número. É a evidência de robustez que o leitor pede, e a ausência deixa só o lado dos limites. A de τ é pós-observação e a N4258 fica em 3,89σ: o honesto é pôr todas.
  conserto: Gerar do registro uma tabela curta: primário e Cefeidas livres; ruído extra τ̂ (marcar 'estimado depois de olhar o vetor, não cego'); âncora única N4258/LMC/MW; esperado × observado dos agregados. Todos os números, inclusive os abaixo de 5σ; nunca 'independente'.
  VERIF: Exata (l.34). Grep: nenhuma linha de estresse na página; o registro tem τ̂ (6,09/4,37), âncoras N4258/LMC/MW e viés por hospedeira. A tabela deve levar na legenda as quatro marcas e as z_dif de coerência; τ̂ é pós-observação.

## EA19 [fato_velho/media] espelho/ESTADO_ATUAL.md:59 — PROCEDE
  cit: **This seal is v411, newer than the deposit** — a new Zenodo version is the operator’s act.
  contra: pedido do operador (13/11/2026): 'MIGUEL, L. (2026). Um: Absoluto (Version 411) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.24196546'; espelho/ESTADO_ATUAL.md:717, :834; espelho/README.md:15 (selo DOI 24053883)
  por quê: O operador depositou a v411 e deu o DOI 10.5281/zenodo.24196546. A linha 59, a nota v411 (l.717), o CITATION (l.834) e o selo do README (l.15) seguem com o depósito da v409 (24053883) e dizem que a nova versão 'é ato do operador'.
  conserto: Depois de conferir por script que o um.py do depósito tem o sha256 do selo (1203b1f9…), trocar na l.59, na nota v411, na l.834, no CITATION.cff e no selo do README para 24196546, com a citação '(Version 411)'. Não mexer nas notas v392–v410 (registro de época). Hash lido do arquivo, nunca de memória.
  VERIF: Exata (l.59). O DOI 24196546 (Version 411) veio do operador. O 24053883/v409 aparece também em README l.15, 111, 124, 233, 272, CITATION.cff, llms.txt, PORTA.md, read-brief, secoes/08 e site. Conferir o sha256 do depósito; nota v411 (l.717) vai por errata ao lado.

## EA20 [risco_de_excesso/media] espelho/ESTADO_ATUAL.md:42 — NAO_PROCEDE
  cit: - a especificidade (o Z contra o nulo mede a tensão de Hubble; próprio da lei K é o tamanho, o Z contra K)
  contra: registro nao_diz ('que o numero seja novo', 'que haja independencia das Fases 4, 5 e 9', 'que o teste seja cego'); CLAUDE.md, régua nº 4 (NOT_FALSIFIED nunca é CONFIRMED)
  por quê: Risco da virada pedida: ao defender, escorregar para 'o 6,11σ confirma K' (o 6,11 mede a tensão de Hubble contra a razão 1; a lei K se mede pelo tamanho: −0,61σ), 'evidência independente' (não é: dados locais em comum com as Fases 4, 5 e 9), 'cego' ou 'descoberta'. Qualquer um reabre a página ao ataque.
  conserto: A defesa vai por três fatos: (i) a lei fixou o tamanho sem parâmetro (74,27 previsto; 73,74 lido; −0,61σ); (ii) o ΛCDM fica a 6,11σ (p 5,1×10⁻¹⁰); (iii) retrodição sem ajuste é evidência. Manter 'não cego', 'não independente', 'validade, não creditação'. Nunca 'confirmado', 'descoberta'.
  VERIF: Exata (l.42), mas não aponta defeito da página: é salvaguarda para a aplicação, válida. O conserto escrito põe 74,27/73,74 e 6,11σ em frases soltas, sem Cefeidas livres e sem retrodição/não cego. | CONSERTO FERE A RÉGUA -> Adotar a salvaguarda (nunca 'confirma K', 'independente', 'cego', 'descoberta'). Toda frase de defesa que traga 6,11σ, 74,27 ou 73,74 vai no item completo (Cefeidas livres 4,38σ/73,35 ao lado, sob o modelo publicado, retrodição, não cego, validade não creditação); sem números, vale o ponteiro.

## EA21 [defesa_ausente/baixa] espelho/ESTADO_ATUAL.md:740 — PROCEDE_EM_PARTE
  cit: - **O que não muda** [REAL]: o kernel é o da v410 (nenhum módulo novo; escada 12308 → 12308); o gate não se move;
  contra: registro does_not_gate_core = true; espelho/ESTADO_ATUAL.md:57 (gate '...NATURE_TEST_COMPLETED_WITHIN_LOCAL_BULK_AT_AVAILABLE_SENSITIVITY__MORE_SENSITIVE_DATA_COULD_REVISE')
  por quê: A página diz 'o gate não se move' ao lado de 'provado na natureza a 6σ' sem dizer por quê, e o rótulo do gate fala em 'sensibilidade disponível... dado mais sensível poderia rever'. O leitor vê incoerência. A razão existe: nenhum rito de natureza move o gate (régua nº 7), e ele lê só o feed V11.
  conserto: Uma frase onde o gate é citado: 'Por regra, nenhum rito de natureza move o gate; ele lê as bandeiras formais e o feed V11 do piso dos vazios. O gate parado não mede a força deste resultado.' Sem inventar degrau novo; mudar o rótulo é decisão do operador.
  VERIF: Exata (l.740). A razão existe no fim da página (l.860) e na l.9, mas falta perto do resultado. 'Nenhum rito de natureza move o gate' conflita com a l.9 (o feed V11 alimenta o degrau experimental): dizer que o H0DN × BG1 não alimenta o gate.

## EA22 [estrutura/baixa] espelho/ESTADO_ATUAL.md:729 — PROCEDE
  cit: ### O teste decisivo: a razão de Hubble local/fundo, H0DN × BG1, aberto uma vez (v411, 12/11/2026) — parágrafo pronto para o README do espelho e para o site
  contra: espelho/ESTADO_ATUAL.md:740 'este parágrafo não traz o número do quadro (o quadro do Teste da Única Palavra segue no README com a sua linha dos 5σ)'; :27 ('verbatim and in Portuguese, as registered')
  por quê: O título público guarda a instrução interna ('parágrafo pronto para o README… e para o site'), como em uns dez blocos anteriores, e o corpo diz 'este parágrafo não traz o número do quadro'. O bloco e as ressalvas estão em português numa página que se apresenta em inglês: o leitor internacional recebe o resultado em EN e os limites em PT.
  conserto: Tirar o sufixo 'pronto para o README' dos títulos gerados e as notas de montagem do corpo público. Ratificar uma versão EN das sete ressalvas e do 'não decide' (o core guarda só PT) e gerá-las juntas.
  VERIF: Exata (l.729). Sufixo 'pronto para o README' em 14 títulos (l.330…729); l.740 'este parágrafo não traz o número do quadro' é nota de montagem; ressalvas em PT numa página EN. Procede, baixa gravidade. EN das ressalvas exige ratificação.

FALTOU (segundo o verificador):
  - ESTADO_ATUAL.md:525, 558, 588 ('The discrimination at 5σ, β_TGL in nature, stays with nature'), 619, 650, 685 ('the discrimination at 5σ, β_TGL in nature, stays with nature; the gate did not move') e 467, 496 ('[OPEN]: a discriminação a 5σ (β_TGL na natureza)'): mais 8 linhas de época, fora das 18 do EA05; pedem o mesmo banner ao lado.
  - ESTADO_ATUAL.md:19, frase-título em negrito: '`P2_NOT_DETERMINED` is the sealed label of the joint test `three_stress_tests_v387` and stays as its record'. O rótulo NOT_DETERMINED fica dentro da frase de abertura do resultado, com 'P2' ainda não definido; mover para linha própria depois do parágrafo (o registro só exige que o rótulo selado fique como registro).
  - README.md:53: a coluna 'what it does not decide' traz 'the creditation (validity, not creditation); a retrodiction without fit; the test is not blind'. Retrodição e emenda são o modo de construção, não algo que o teste deixe de decidir; mover as marcas para a célula do veredito e deixar em 'não decide' as cinco do registro (o_que_o_teste_nao_decide).
  - ESTADO_ATUAL.md:14: a célula de status da linha dos ritos contra a natureza ('**0 of 11 charges of the theory FALSIFIED** — the theory stood') não traz tag de estatuto, enquanto as linhas 1 e 3 trazem `[PROVED]` e `[COMPUTED]`; o resultado do H0DN entraria com seu estatuto na mesma célula, no item completo.
  - DOI antigo além dos citados pelo revisor: README.md:124 '> | **Zenodo** (the citable deposit — holds v409; this tree is v411) | [10.5281/zenodo.24053883]…', README.md:111/233/272, read-brief.md:36/87, llms.txt:21, PORTA.md:56, CITATION.cff:11/14/36, secoes/08-os-artigos-e-os-instrumentos.md e site/* (estado.txt:12, index.md:63, llms.txt:61, read-brief.md:36/87).
