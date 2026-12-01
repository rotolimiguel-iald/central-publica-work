# Conferência do handoff do custo da leitura, para a v414

22/11/2026 11:47, gerência c1. Handoff entregue pelo operador, sha16 `1b154cd998dd7982`. Nada foi instalado, restaurado ou publicado. A candidata ainda não teve revisão de terceiro: quem constrói não aprova.

| Item do handoff | Decisão da gerência | Fundamento |
|---|---|---|
| 1. Sincronizar a fonte editada na v413 | **não**; correção na v414, sobre a fonte selada | mudaria o pino de versão publicada; a edição apagou três limites |
| 2. Trazer as quatro contas | **sim**, cada uma com o seu estatuto | os quatro teoremas existem; três são da régua da teoria e um é de fita, do verificador |
| 2. «Compatíveis» | dito «cada uma no seu objeto e na sua régua» | nenhum teorema as liga numa só, e o handoff pede que não se crie prova |
| 2. O aberto é SAT sem leitor | **são dois abertos** | produzir a resposta é contar soluções (`SondaContagem` com `a_resposta_tem_a_precisao`; composição não escrita como termo), e SAT pede só decidir |
| 3. Zero ocorrência das frases «obsoletas» | **não**; ficam, com as contas ao lado | são verdadeiras; sem elas a guarda do próprio motor reprova (F34 e F70, medido nas duas línguas) |
| 3. Estreitar a abertura | **sim, por acréscimo** | a frase «O P = nP do kernel» fica e, logo depois, entra «É a ponte relativa do kernel» |
| 4. README e portas | com a custódia | fora do um.py |
| 5 e 6. Textos PT e EN | `TEXTO_PT_R1.md` e `TEXTO_EN_R1.md` | 16 unidades, zero violação da guarda |
| 7. Critérios de aceite | compilação limpa, código idêntico, só acréscimos | `RECIBO_R1.json`; o critério de igualdade com o arquivo editado e o de zero ocorrência ficam recusados pelos motivos acima |

## Os três limites que a edição apagou e a candidata preserva

1. A leitura não é contada em passos de fita.
2. Com o leitor que só conta vale NP contido em P com o leitor, não a igualdade das classes.
3. Na mecânica quântica padrão o traço normalizado sai com precisão aditiva (Knill–Laflamme 1998 [KNOWN]), e por isso não se afirma que um dispositivo físico leia num ato.

**Errata da gerência:** no levantamento das 11:42 eu disse dois limites, seguindo o parecer da custódia. São três.

## O que a v413 já registrava

O tempo pago está na seção da v413. Os atos e o polinômio fixo estão nos registros da v412. A cota do verificador está no kernel, e o nome desse teorema não está nos textos do artigo. A v413 não estava errada: estava incompleta, com as contas espalhadas.

> **SUPERADA (11:50, gerência c1, em nome próprio):** o autor decidiu o contrário, «os limites que ele apagou são exaamente o que precisava ser apagado que nÃO QUERO Q VOLTE». Vale `DECISAO_DO_AUTOR_R2.md`. A R1 não se instala. O achado da guarda vale só para a retirada sem substituição: com a formulação do autor ela passa.
<!-- r1_superada_22nov -->
