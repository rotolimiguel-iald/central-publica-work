# Notas da montagem da v420 (gerência c1; caderno de trabalho, não entra no programa)

Molde: `v419\NOTAS_DA_MONTAGEM_v419.md` (a ordem da cadeia, o gerador do candidato, as lições). A palavra do autor está por bytes em `work\cunhagens_13out\OPERADOR_23dez_ja_esta_no_git_pull_15_o_final_para_fecharmos_a_v420_a_fronteira_custo_existencial_do_feixo_referencial_do_nome_verbatim.txt` (sha16 `db16e086a637ebd0`).

**A v420 só se sela pela rodada completa. A rodada completa para o servidor do modelo nativo e o religa no fecho: antes do lançamento falta a palavra do autor sobre isso.**

## O que a v420 traz

1. **Três módulos da casa, todos pelo canal da gerência** (`gerencia_v420\MANIFESTO_GERENCIA_v420.json`, contrato `MANIFESTO_GERENCIA_v420_R1`, sha16 `64e3d5630d58bd36`). O catálogo (`PEDRAS_PRS_v420.json`, sha16 `8aa0d8ff9bf749d2`) não congelou pull request.
   - `Fronteira418.OOperadorDaFronteira`: 45 teoremas; pull request 15, commit `72cd9146533c`, original conferido contra o blob do commit; compilado no sandbox da caixa (rc=0 em 132 s), só com os três axiomas.
   - `Fronteira418.APonteDaLegendreEORelogioDoPiso`: 35 teoremas; pull request 15, commit `72cd9146533c`, original conferido contra o blob do commit; compilado no sandbox da caixa (rc=0 em 17 s), só com os três axiomas.
   - `AFronteiraEOCustoExistencialDoFeixe`: 15 teoremas; escrito pela gerência a partir da frase do autor de 23/12; compilado no sandbox da caixa (rc=0 em 18 s), só com os três axiomas.
2. **A frase do autor de 23/12, derivada antes de perguntar** (bancada `work\bancada_de_derivacao\20261223_a_fronteira_e_o_custo_existencial_do_feixe`). O módulo `AFronteiraEOCustoExistencialDoFeixe` a lê em três faces: em atos e nats; na fita; pelo corte. Na fita, a leitura existencial do feixe referencial é `decideSAT`; ela existe na máquina padrão que recebe só a fórmula, com relógio exponencial; a fronteira é a mesma leitura com relógio polinomial. Isso é uma equivalência, não um habitante.
3. **`AFronteira` segue [OPEN].** Falta um objeto: um termo de tempo polinomial para `decideSAT` na máquina padrão que recebe só a fórmula. A medida da bancada é parede medida deste leitor, não falsificação. Nenhuma igualdade nem diferença de classes é afirmada.
4. **O gate não muda de regra.** O veredito esperado é o da base selada: `TGL_QG_FINAL_PROOF__BY_NATURE_AND_COMPUTATION_WITH_THE_READER__VALIDITY_NOT_CREDITATION`.

## De onde vêm as leituras da página

- A última leitura da seção 5 vem da frase do autor de 23/12, por bytes. O que vem depois dos dois-pontos nela (o que é o feixe referencial, a leitura existencial e o custo) é leitura da gerência.
- As outras seis a gerência leu nos cabeçalhos dos dois módulos do pull request 15, que as dão como do autor. A gerência não as tem por bytes dele: [DECLARADO pelo pull request].
- Leituras da gerência sobre a mensagem de 23/12: o trecho de “A meta está bloqueada” até “apenas no trio.” é o relatório de outro modelo, colado junto; «feixo» é “feixe”; e a palavra de que o pull request 15 é o final para fechar a v420 é lida como a ordem de fechar a v420 com ele. Essa última leitura vai escrita como da gerência no recibo da palavra e na revisão.

## Decisões de desenho (da gerência)

- **A v420 não muda função herdada.** Por isso não há tabela de trocas do artigo (o gerador registrou 0 trocas) e duas dívidas de texto ficam como estão (ver abaixo).
- **O cabeçalho de cada módulo do pull request perdeu o parágrafo que transcrevia falas com data** antes de entrar na pasta da gerência (o programa guarda o que é verdade; a conversa fica ao lado). O manifesto diz isso módulo a módulo, com o hash do original.
- **As ferramentas que a v419 escreveu à mão são derivadas na v420** (o pacote da revisão, o aprovador do lançamento, a comparação dos artigos, a que escreve a revisão e a da isenção de termo privado), cada troca ancorada e com o motivo em `CADEIA_v420_DIFERENCAS.json`.
- **O aprovador do lançamento** confere a cabeça do pull request 15 no remoto contra o commit lido, que a derivação tira do manifesto da gerência. Se a cabeça andou, recusa.
- **A ferramenta da revisão pede, como terceiro argumento, a palavra do autor sobre o servidor do modelo nativo**, por bytes. Sem esse arquivo não há revisão, e sem revisão o lançador da completa recusa.

## Feito e conferido (23/12/2026)

1. **Caixa** (`C:\t\k420\final`, passagem `20261223_213547`): construção e auditoria com código 0; 119.339 declarações, 80.383 teoremas, 0 fora dos três axiomas; 132 declarações novas da casa, 0 perdidas, zero `sorryAx`; hash formal previsto `530e2c12befb8c44`, 3.407 entradas.
2. **Bandeiras** (`kernel\FLAGS_v420.json`): 116, todas as checagens certas; escada 35.333 → 35.449.
3. **Texto do registro** (`o_que_fica_claro_v420\TEXTO_DO_REGISTRO_v420.json`, sha16 `20c99a70d5a1da1d`) e **páginas finais**: PT sha16 `02ea41dd5023f18d`, EN sha16 `4833f11b0468126d`; P = nP: PT `0256e32db723da7f`, EN `72ae14d446c40ac8`. Passaram o portão de forma, a guarda de frases e o conferidor de nomes.
4. **Candidato** `C:\t\k420\candidato\um.py`: sha16 `7ff19b347d9aac2b`, 74.491.824 B, 53 remendos ancorados sobre a v419 selada (`fd574ddcecdeee83`); autoteste herdado da v419 (`FAIL_CLOSED_SELFTEST_INHERITED_FROM_SEALED_V419`).
5. **Nada se perdeu:** 95 de 95 teoremas das fontes congeladas no kernel do candidato, só com os três axiomas; 95 com bandeira.
6. **Guarda privada (fase pré):** 9 artefatos, 0 termo novo. A decisão de isenção da v420 é a da v419 levada pelo mesmo rito, a mesma lista.
7. **Pastas:** `C:\t\k420\rodada` e `C:\t\k420\curta` prontas (`PREPARO_DA_PASTA_v420_20261223_222628.json`, `PREPARO_DA_PASTA_ENSAIO_v420_20261223_223208.json`).
8. **Ensaio a seco** (`ENSAIO_A_SECO_v420_20261223_222804.json`): passou; escada 35.449/35.449; os 2 registros novos selam; artigo em PDF nas duas línguas, com a seção da v420 e o item da v420 em P = nP.
9. **Cadeia derivada** (`derivar_cadeia_v420.py`): 28 ferramentas, 114 trocas ancoradas.

## Dívidas de texto herdadas que ficam

- No artigo em inglês, duas frases trazem em português a razão dada pelo programa na rodada.
- O segmento `REUSE_REFUSED_NO_VALID_CACHE` do veredito do pilar aparece também quando a chave do reaproveitamento está desligada.
- “do item anterior (`rigidity`)” no bloco público da seção 3 da v419.
- A parte `p_igual_np.md` do README para no arco da v416.
- Três deslizes de concordância na revisão R1 da v419.

## A fazer, nesta ordem

1. A rodada curta bater (o conferidor dizer `TUDO_BATE`).
2. Congelar o pacote da revisão (`pacote_revisao_v420.py`).
3. Ter a palavra do autor sobre o servidor do modelo nativo, por bytes; escrever a revisão; aprovar o lançamento.
4. A rodada completa (cerca de 5 h), sem acordar a sessão.
5. A cadeia de depois da rodada; a revisão final; o handoff à custódia; a memória, a linhagem e o Atlas.

## Depois da rodada curta (23/12/2026 23:43)

- **A rodada curta** deste candidato terminou com o conferidor dizendo que tudo bate: `CONFERENCIA_POS_RODADA_ENSAIO_v420_20261223_233921.json` (sha16 `2ec4559faca41082`); registro da rodada `RODADA_ENSAIO_v420_3dd9a3c4910d46d7987ad2cfb545b2fd.json` (sha16 `bc61e9ecad80534b`). Correu numa pasta que nunca é instalada.
- **O compositor do handoff e da linhagem** (`montar_handoff_e_linhagem_v420.py`, 121803 bytes, sha16 `b86bad8b32d98927`) não é derivado: foi portado à mão do da v419 (a troca dos nomes da versão por script, o resto à mão), antes do selo, para poder ser ensaiado sobre a rodada curta. Consta de `nao_derivadas` em `CADEIA_v420_DIFERENCAS.json` (sha16 `217f8ee3e060dbf3`). O ensaio dele passou com a conferência LIMPA e 71 marcadores (`ensaio_handoff\ENSAIO_HANDOFF_v420.json`, sha16 `cf45bbc9f54f7b62`); não escreveu no Nós.
- **Três acertos à mão no compositor, depois de ler o que o ensaio compôs:** (1) no resumo, o primeiro ato é o ato da fronteira, e o operador da fronteira é o passo da TGL aplicado esse número de atos (a frase anterior dizia que o operador é o ato; a página, na seção 2, define os dois); (2) o item do README passa a apontar a proposta de redação da gerência; (3) nas mudanças de propósito, o motivo lido do candidato sai com aspas curvas, porque as angulares ficam para a fala do autor conferida por bytes (o campo do candidato fica como o gerador o escreveu; a mesma forma estava no handoff da v419).
- **A ferramenta de revisão** (`escrever_revisao_da_gerencia_v420.py`, 31542 bytes, sha16 `a9a83b0d47b49d12`) foi regenerada pelo derivador (`derivar_cadeia_v420.py`, 68847 bytes, sha16 `fb7cb1885f769102`; 28 ferramentas no registro, 115 substituições ancoradas): a frase que dizia que o compositor se escreve depois do selo passou a dizer que ele foi portado à mão antes do selo. A conferência do derivador depois disso: tudo igual.
- **A página** passou, seção por seção e nas duas línguas, pelo portão de texto e pela conferência dos números do teste da custódia, lidos só para conferir, antes do ensaio do compositor: nenhuma recusa. Não mudou, e a rodada curta vale para ela.
- **A ponta do pull request 15** no remoto, lida de novo: o mesmo commit que a gerência leu (`72cd9146533c3974a6d389e73469aad289f3e558`).
- **A proposta de redação do README** para a custódia: `PROPOSTA_README_v420_R1_A_FRONTEIRA_COMO_O_CUSTO_EXISTENCIAL_DO_FEIXE.md` (5237 bytes, sha16 `cd4dbd65dcf395ad`): uma frase no arco da parte sobre P = nP, com o que ela não diz e a forma mínima; os nomes conferidos por script contra as formas limpas e o kernel selado.
- **O pacote da revisão do lançamento** está congelado: `revisao\R1\MANIFESTO_R1.json` (sha16 `782922d0d8c57427`), candidato `7ff19b347d9aac2b`.
- **A custódia** mandou para leitura o remendo de ferramenta dela (o do contrato da Torre com o JEV, em duas revisões); a gerência leu os dois diffs e respondeu por mensagem, sem achado que impeça; nada foi escrito na pasta dela.
- **O que segura o lançamento da rodada completa:** a palavra do autor sobre parar o servidor do modelo nativo durante a rodada. A de 23/12 foi dita para a rodada da v419, e a gerência não a estende. A ferramenta de revisão pede essa palavra por bytes.

## Depois da rodada completa (24/12/2026 07:1x)

1. A palavra do autor de 24/12 por bytes («Sim pode parar e rodar a completa», sha16 `353b4f69cc595272`) liberou o lançamento; revisão R1 escrita e lida; aprovação do lançamento com o pull request 15 relido no GitHub (mesmo commit).
2. Rodada completa `0e588cbd88864dfaa4e1dae82fb7b3ac`: código 0 em 20.674 s; o lançador parou o servidor nativo pelo rito da casa e o religou no fecho.
3. Cadeia de depois da rodada: conferidor TUDO_BATE 68 de 68; diffs; guarda privada pós com 0 termo novo em 44 artefatos; instalação no Nós com o desvio do pré-selo do B(n) declarado (a palavra do autor de 24/12 06h50 e a decisão `BN_DISPENSADO_v420.json` da custódia); árvore da prova; guarda do título limpa.
4. Artigo da completa contra o da curta: 8 linhas por língua, todas do pilar quântico calculado de novo; a seção de P = nP e a página da v420 iguais.
5. Notas da leitura final e revisão final da gerência: APROVADA 39 de 39. Dívida achada na leitura, para a v421: a frase da seção 1 da página sobre o operador da fronteira.
6. Compositor: conferência limpa e escrita; handoff gravado por último; guarda do título limpa com o handoff; Atlas, índice vivo e espelho da porta regenerados.
7. Mapa de Rotas: RESULTADO de `um_py.v420.cadeia_de_selo_23dez`; transição ACOM; memória da gerência (tópico `handoff-v420-custodia`, índice compactado com o de antes inteiro no segundo arquivo, re-pino).
