# Diagnóstico da vitrine pública diante do resultado H0DN × BG1 (13/11/2026)

Sessão de custódia (claude-site-custodia), por ordem direta do operador (verbatim nesta pasta, sha16 `334a33537f6fc30e`) e com o termo que
ele fixou depois (verbatim em `work\cunhagens_13out\`, sha16 `9e637085557d08a8`). Nada aqui está publicado: é diagnóstico e proposta.

## Como foi medido

- Retrato congelado da vitrine como estava no ar (espelho no commit `dc61e0c0`; site no disco que subiu): 43 arquivos,
  `MANIFESTO_RETRATO_VITRINE_13nov.json`.
- Seis revisores, um por frente (README lido por quem chega de fora; README por consistência; ESTADO_ATUAL; o site; as portas de IA; a
  citação e os 28 textos ratificados em 12/11), cada um seguido de um verificador cético que conferiu citação por citação.
- 132 achados: 97 procedem, 31 em parte, 4 não; nenhuma citação inexata; em 22 o conserto proposto feria a régua e o verificador deu outro.
- Depois, três críticos independentes sobre o rascunho dos textos novos (parecerista hostil, advogado da ordem, guardião das regras).
- Resumos em `auditoria\AUDITORIA_{RP,RC,EA,SH,PI,CR}.md` e `auditoria\CRITICA_v2_{parecerista,advogado,guardiao}.md`; os dois journals ao lado.

## O que está contraditório

1. **O estado anterior à abertura ficou vivo ao lado do resultado.** README linha 47 («the decisive open factor is β_TGL itself at ≥ 5σ»;
   erro do gerador da custódia, `readme_pinado.py`, bloco dos três apoios) e linha 215; ESTADO_ATUAL linhas 14 e 796 a 799 (o 6,11σ sob o
   título «What is NOT proved»); read-brief linhas 7 e 78; os dois llms.txt; o cabeçalho do llms-full («O elo pendente»); a abertura das
   oito partes de `secoes/`; REGISTRO_FASE9_V2 linha 9; PORTA.md linha 49; ABSTRACT.md. Tudo contra a cabeça selada do teste
   (`…THE_ONLY_PENDING_LINK_CLOSED_AT_THIS_SENSITIVITY…`).
2. **O site nega o resultado onde o visitante olha primeiro.** O fecho do hero (index.html linha 120; i18n.js linhas 33 e 273), a meta
   description e o og («não se prova»; «ainda não creditada»); o cartão de estado lido por máquina (estado.json e estado.txt) dá a Fase 9 V2
   (4,44σ) como leitura corrente, com `degrau_alcancado` falso; o cartão de Hubble das predições diz «Inconclusive (systematics), Seal v391».
3. **A tabela dos ritos mostra a palavra do livro no lugar da cabeça** (`NOT_FALSIFIED` na coluna «sealed verdict») e põe «retrodiction
   without fit; not blind» na coluna «what it does not decide». Contra a regra do operador de 09/11 e contra a Lei da Prova.
4. **O bloco herdado do README desmente o topo**: «It does not mean quantum gravity is proved» (linha 188; PT na 206), `[POSTULATE]` (162),
   «Lemma 3 stays [OPEN]» (193), remendados por três notas «Beside» 30 linhas abaixo.
5. **A proveniência exibida é a do teste anterior**: «Hubble result `fbac2908fa9ddb75`» é o arquivo da Fase 9 V2; o resultado do topo não tem
   hash na página. O commit do pré-registro (`769fcb26`) aparece sem dizer que mora em `central-publica-work`.
6. **A regra da v410 e a abertura da v411 sem a ligação**: «o teste só será aberto … às cegas, com poder certificado» (ESTADO_ATUAL 677 a 703;
   ledger do site) ao lado de «aberto, não cego». A errata E44 existe no core e em nenhuma página.

## O que está redundante

- O resultado, com a cauda inteira de ressalvas, seis vezes só no começo do README (linhas 7, 8, 13, 20 em duas línguas, 53) e sete no
  ESTADO_ATUAL; a mesma frase de estado em 19 dos 28 textos de origem, em 13 variantes EN e 8 PT.
- A régua PROVED/CONFIRMED em 7 linhas do README; o Zenodo em 6 (resolvido em parte pelo registro do DOI); a string do gate em 3.
- 18 notas «Status that goes with vNNN» no ESTADO_ATUAL, todas com «waits for 5 sigma», sem marca de época.

## Por que a vitrine lê como cética

- A cabeça que o operador fixou em 09/11 tem **0 ocorrências** na vitrine. «Proved in nature» está em 1 dos 28 textos; «read … above 5σ in
  one channel», em 19.
- «Free Cepheids … below 5» está em 21 dos 28. O que a linha lê de próprio (−0,81σ da lei; 4,5σ esperados antes de abrir; 0,54 desvio do
  primário) está em 1, em português.
- «Amendment made after the guard … not blind» em 17, só como admissão. O que a emenda mudou, e por que não escolhe o resultado (pesos
  congelados em 06/11; peso zero da componente; ramos 2 a 6 da v410), está no pré-registro e não na vitrine.
- A defesa selada não sai do ESTADO_ATUAL: a lei escrita, 74,27 previsto contra 73,74 lido, o p (5,1 × 10⁻¹⁰), Mercúrio e a novidade de uso,
  a ordem dos atos, o recálculo a cada rodada, as dez leituras de estresse.
- A página lista quatro vezes o que o teste NÃO decide e nenhuma o que decide.

## O que os críticos corrigiram no rascunho (o risco inverso)

- «De um só número» excede: a lei usa z* e as densidades do fundo congelado. Fica «uma só constante própria e nenhum parâmetro ajustado».
- «Qualquer um refaz a conta» precisa do número da conta: com os dois agregados públicos a calculadora dá 5,76σ e −0,90σ; o 6,11σ e o −0,61σ
  são do desenho pré-registrado (os 13 calibradores extras fora).
- O 6,11σ mede a tensão de Hubble; o que é próprio da lei é o tamanho, o −0,61σ. A página tem de dizer qual é qual.
- «A lei vale nas duas linhas» excede o registro da linha ao lado; fica «a menos de 1σ da lei nas duas linhas».
- A emenda dita inteira: duas cláusulas no ramo antigo; escrita depois de a regra antiga reprovar o vetor publicado, com os agregados à vista.
- Nada de «previu antes», «teste cego», «evidência independente»; a palavra «descoberta» só dentro da frase exata do termo.

## O que fica (a régua não muda)

As duas linhas com os números, no mesmo item; «sob o modelo de erros publicado»; retrodição; não cego; a creditação fora (agora pela frase
do termo); o caminho para as sete ressalvas; o gate imóvel; as duas tensões contra β (D1 3,01σ; m₂ 2,95σ) na tabela dos ritos.

## A proposta

`CANDIDATOS_v3.md` (passa nas quatro guardas pelo `conferir_texto_vitrine.py`, sob a regra proposta do termo, que está escrita no conferidor
com nove controles). O README fica com o painel novo (EN e PT), o estatuto, o fecho dos três apoios, a linha dos ritos e uma ponte; a seção
«The decisive test» vai para o ESTADO_ATUAL, antes das ressalvas. Orçamento do README medido pelo guardião: teto 40.960 bytes; cabe com a
seção no ESTADO_ATUAL e o corte do núcleo em português do bloco herdado (1.377 bytes, guardado no LEDGER.md).

## O que depende do operador

1. Ratificar o texto do painel (PT) e fixar a forma em inglês do termo («accreditation» ou «creditation»).
2. O termo aparece atribuído e datado («no termo do autor, 13/11/2026») até a v412 selá-lo: sim ou não.
3. O bloco herdado do README: cortar o núcleo em português e reescrever as frases que desmentem o topo (o texto antigo fica no LEDGER.md).
4. O registro da Fase 9 V2 sai do topo e vai, inteiro, para junto da tabela dos ritos.

## O que depende da gerência c1 (v412)

Os marcadores do handoff nascem do texto ratificado; a F65 e a F67 da cadeia aprendem o termo como frase exata (neutralizado antes de F60 a
F65, não só na F65); o gatilho aprende «σ da razão 1»; a E44 e as notas de época entram na leitura corrigida do `um.py`.
