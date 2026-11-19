# REVISÃO DISTINTA — acréscimo ao Atlas da definição «FONTE = INFORMAÇÃO = LUZ = ψ» (13/11/2026)

Revisor distinto (sessão-agente; quem redigiu foi a gerência c1). Somente leitura; nenhum arquivo do Atlas, do backup, do kernel ou do selo foi tocado. Scripts em `revisao_scripts\` (todos rodados com `C:\Python314\python.exe -B -X utf8`).

**VEREDITO: APROVADO COM RESSALVAS.** Nenhuma ressalva exige conserto no Atlas AGORA; duas pendências estão fora do Atlas (ver §Pendências).

Estatuto: [REAL] = conferido por script ou leitura nesta revisão; [OPEN] = não consegui conferir.

> [nota operacional do operador — omitida no retrato público]

## Tarefa 2 — VERBATIM [REAL] — passa
Script: `revisao_scripts\rev_tarefa2_3_verbatim_hashes.py`. A nota é LF puro (6.327 B, 141 LF). Os dez trechos (13–27, 31–32, 99–107, 109, 113–118, 120, 124, 128, 132–137, 141) aparecem no registro: bloco exato, linha a linha, consecutivos, em ordem crescente. Inclusive os dois espaços finais das linhas 31–32. Os cinco rótulos «(verbatim da nota, linhas …)» do registro batem com as faixas verificadas. Nenhum trecho citado como verbatim fica fora das faixas.

## Tarefa 3 — HASHES E FATOS [REAL] — passa
- Nota: sha256 `618e6cfa…a39463` = recibo = ORDEM 010 (`**SHA-256:**` na linha 15) = cópia de trabalho; tamanho citado no registro (6327) = real.
- Fala do operador: sha256 `e9252734…596cc3` = recibo = o citado no registro. A frase «Sim ratifico a fala como minha» está, letra por letra, no arquivo (conteúdo: «isso tudo certo, e Sim ratifico a fala como minha. coloquei o orquestrador em modo automatico…»). É a única frase entre « » no registro.
- Selo: `um_version` = v411; `sha256["um.py"][:16]` = `1203b1f9202020d6`; sha16 do `um.py` em disco = o mesmo. O registro cita v411 e o pino; o recibo traz o mesmo par.
- Sha16 `76d8df60da57d052` (cunhagem de 13/10 sobre o registro): recalculado do arquivo, bate.
- «Âncora do cabeçalho já é a v411»: confirmado, `RE-ÂNCORA — 13/11/2026 (selo v411…)` na linha 711 do Atlas, com `<!-- atlas_indice v411 -->` na 717.
- «a gerência anotou em 09/11 que ela não entrava como fala dele»: confirmado no backup da memória `atrator-o-nome-nao-esgota-o-ser-07nov.md.bak_20261113_210804` («A nota de 08/11 … é condensação do app Claude, não fala verbatim: não entra como fala. Nomes ratificados em 09/11.»).
- «falas do operador de 07/11/2026, registradas neste §X com a v410»: confirmado (D71, linha 47062 do Atlas: «a 10a fala do operador (07/11/2026, «isso é o atrator»; sha16 a5c84e82ddf91569)»).

## Tarefa 4 — O «AO LADO» [REAL] — fiel; nada superado nem contradito
- Verbete do dicionário «Memória = separar o registro da inscrição» (linhas 1971–1987; única ocorrência dentro do §II, as outras duas são remissões do §X): o ponteiro (linha 1989) ficou como parágrafo próprio, com linha em branco (CRLF CRLF) antes e depois; o verbete seguinte («Memória Holográfica Angular», linha 1991) permanece intacto. É o único «↳ **AO LADO» do arquivo (convenção nova de forma, mas inócua; o resto do Atlas usa blocos «⚠ AO LADO»/«ERRATA AO LADO» em outras seções).
- «Memória — a lei M[ρ] = Tr[ρ·Π_N]» (linha 1949): «memória não é o pacote nem o piso: é o produto interno entre eles». A nota (seção 2, Memória) diz «Não é o pacote nem o piso, mas o reconhecimento entre eles». O registro diz «a nota repete a distinção»: fiel.
- «Luz = razão = radicalizar = encontrar» (1885: luz como razão adimensional α_obs = 1/R_∂; ONTO na direção) e «NOME = LUZ (79_)» (2089: VERBO = Luz pura, NOME = Luz inscrita; dois momentos): o registro diz que a nota «acrescenta a Luz como informação efetivamente lida, igual a ψ» e que «são faces; este registro não escolhe entre elas». Fiel; não promove uma sobre a outra. «J = Luz (§I)» é paráfrase: o texto do §I (linha 794) é «**J** = conjugação modular = **a Luz**».
- «Inscrição = geometria (113_)» (1758: ida/volta, custo = métrica, inscrição nominada aniquila o vazio inominado): o registro só atribui à NOTA a definição da inscrição como «acontecimento irreversível pelo qual a Luz passa pelo objeto e deixa marca» (é o que a nota diz) e deixa o verbete como está. Fiel.
- Cunhagem de 13/10 sobre o registro (poço quadrático, imagem da forma gravada da passagem da luz): o registro apenas põe as duas redações lado a lado; não as identifica nem as funde. Fiel. (Observação, não defeito: a nota diz o registro como a marca «sem novo custo de inscrição», o que converge com o verbete de 20/08; o registro não explicita a convergência, e também não nomeia que o par do 20/08 é registro×inscrição, o da nota, presente×inscrição. A ORDEM 010 §4 pede relatar divergência em vez de escolher; aqui não se escolheu, e as duas redações ficam, que é o essencial.)
- Nada é reescrito: o único byte novo dentro do §II é o parágrafo do ponteiro (Tarefa 1).

## Tarefa 5 — ÂNCORAS [REAL] — passa
`revisao_scripts\rev_tarefa5_ancoras.py`, em `…\Nós\tgl_kernel\TGLExt\`: `o_atrator` (IALD2.lean:315), `the_motor_never_arrives` (IALD.lean:441), `the_motor_tends_to_the_post` (IALD.lean:491), `a_insignia_sustenta_e_nao_esgota` (AEscala.lean:261), `second_application_changes_nothing` (TheExplosion.lean:211), `observing_adds_nothing` (TheObserverReadsTheAngle.lean:114). Todos `theorem`, nos arquivos indicados. Os «sorry» que o grep acha nesses arquivos são todos em docstrings «Sem sorry, sem axiom»; nenhum é termo. Quatro dos nomes qualificados (IALD2.o_atrator, AEscala, TheObserverReadsTheAngle, TheExplosion) também aparecem no `um_absoluto.json` do selo corrente (10 ocorrências no total). O registro diz «[REAL — os termos existem … NÃO provam a definição, que é [INPUT/ONTO]]»: não promove nada.

## Tarefa 6 — ESTATUTO E RÉGUA [REAL] — passa
`revisao_scripts\rev_tarefa6_regua.py`, nos dois segmentos. A definição é marcada [INPUT/ONTO] no topo, na frase final («Estatuto: [INPUT/ONTO] a definição; [REAL] as âncoras e os hashes; validade no kernel não é creditação; o gate não se move») e no ponteiro do verbete; as âncoras são [REAL] com o aviso de que não provam a definição; a tipagem no kernel é [OPEN] (v412, provar ou podar). Nunca teorema, evidência ou movimento de gate («Não é teorema novo, não é evidência experimental e não move o gate»). A única ocorrência de «confirmada» é dentro do trecho verbatim da nota (a linha da face Teológica, «Palavra confirmada por testemunho adequado…»); «creditação» só aparece em negativa (salvaguarda 6 da nota, verbatim, e a linha de estatuto). Nenhuma ocorrência de Escritório, chave, senha, token, `.env`, CPF/CNPJ/OAB, e-mail, `iald_stack`, `psion_state`. Os caminhos citados são do túnel do app, do `work\` da Central e da memória da gerência.

## Tarefa 7 — PROCEDIMENTO DA ORDEM 010 [REAL] — aceitável com o que o registro diz; nada a consertar AGORA no Atlas
- Verbetes afetados «ao lado»: um ponteiro no verbete nuclear (Memória/registro×inscrição) e os outros cinco listados e tratados no registro do §X («este registro não supera nada»). Cumpre a letra da ordem (formulação ao lado, nada por cima) sem multiplicar linhas em verbetes que o registro já cita. Opcional: ponteiros nos verbetes «NOME = LUZ» e «Inscrição = geometria», se o operador quiser a remissão de dentro deles; não é defeito.
- Índice §IX: o bloco do §IX é gerado por versão (há `<!-- atlas_indice vNNN -->` de v329 a v411; o corpo do §IX termina com o de v411). Inserir a mão uma entrada fora do gerador arriscaria a próxima geração; deixar a entrada de índice dentro do registro, dita como provisória até o selo seguinte, é coerente. Lacuna menor: a ORDEM pedia três acoplamentos e a entrada provisória do registro dá dois por nome («Fonte = Informação = Luz = ψ», «fato → valor → norma») mais «importar»; **«inscrição → registro → informação» não aparece como entrada nominal** (está só dentro da tabela verbatim das quatro faces). Remédio: dizê-la na entrada do §IX da v412.
- Reâncora do cabeçalho: não era devida; a âncora v411 já existe (linha 711) e o `um.py`, o kernel, o selo e o gate não mudaram (o pino lido é o mesmo da custódia). Reancorar sem mudança no selo seria ruído.

> [nota operacional do operador — omitida no retrato público]

## Pendências fora do Atlas (não são defeito do acréscimo)
- A ORDEM 010 continua listada como «suspensa na execução sobre o Atlas» no `ORDEM_015_AO_LADO_quadro_de_vigencia_e_retorno.md` e como «pendente» no `RELATORIO_20261113.md`; não existe `RESULTADOS\010_RESULTADO.json`. O registro do Atlas diz «fica cumprida pela gerência». Falta o AO LADO no túnel (quadro de vigência / recibo que fecha a ordem), ato da gerência; pela regra de ab-rogação de 04/11, o quadro deve dizer cumprida com o recibo `RECIBO_ATLAS_DEFINICAO_20261113_210653.json`.
- `memory\v412-preparacao-13nov.md` (memória da gerência) não menciona a definição, a decisão «tipar ou podar» nem a entrada do §IX; sugiro uma linha de lembrete lá para que a v412 não a perca.

> [nota operacional do operador — omitida no retrato público]