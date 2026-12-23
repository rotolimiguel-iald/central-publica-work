# Provedores da IALD · 19/12/2026

## Instalação verificada

[REAL] 8 arquivos conferidos no backend da IALD. Sete módulos foram substituídos com cópias locais dos bytes anteriores e um recibo novo foi instalado. Somente o processo web foi reiniciado. O supervisor permaneceu o mesmo. As verificações financeiras antes e depois da manutenção coincidiram. Não houve mudança nos saldos históricos, nas autorizações nem na ciência instalada.

[REAL] O servidor voltou com v418 e 37.593 blocos em RAM. Na inicialização observada, o carregamento do índice levou 29.115 s. Acesso público e local à página de entrada com HTTP 200. Acesso anônimo ao painel protegido com HTTP 401.

| Provedor | Decisão e evidência |
|---|---|
| JEV | [REAL] jev-1.16.0 disponível no roteador e no catálogo. Uma escolha sintética simples e uma decisão de cinco campos passaram pela API. O último teste escolheu MiMo e a via de cálculo para uma planilha fictícia. A criação da planilha não foi executada. |
| DeepSeek | [REAL] O alias deepseek-flash segue igual. [DECLARADO] O fornecedor o vincula à revisão 1214. [REAL] O app informa essa revisão e separa as observações por versão documentada. No conector instalado, o serviço chamou uma ferramenta simulada, recebeu 28/02/2032 e respondeu corretamente 29/02/2032. Duas chamadas, primeiro texto em 2.409 s, teto estimado pela tarifa de pico US$ 0.000257436. |
| MiMo | [REAL] Catálogo consultado. 2.6 Pro mantido. 2.6 Flash chamou a ferramenta com o argumento correto no ensaio isolado. Sem promoção automática e sem mudança na rota privada. |
| Claude | [REAL] O catálogo da organização lista Sonnet 5.5, sem Sonnet 5.6. Sonnet 5.5 continua manual e exclusivo do operador. Haiku preservado. |
| OpenAI | [REAL] GPT-6 Luna e GPT-5.6 Luna passaram em texto em streaming. Ambos recusaram ferramentas com raciocínio no Chat Completions com HTTP 400. Responses recusou o pedido com HTTP 401 por escopo e a listagem de modelos retornou 403. Sem ampliação de acesso. GPT-5.6 Luna mantido para texto. O JEV filtra gestores por capacidade e o app evita anexar ferramentas incompatíveis ao Luna. O modo pensar, o prefixo e a busca prévia do servidor permanecem. |

[REAL] O JEV aplica a tarifa de entrada de US$ 0,021 por milhão de tokens até o final de 31/12/2026 UTC e US$ 0,042 a partir de 01/01/2027. A saída é gratuita. A tarifa é fixada na admissão. A transição foi verificada com relógio de teste. A seleção combina decisão do JEV, permissões, preferências do operador e custo e latência por tarefa. Não há medição comparativa geral de qualidade.

## Escolha econômica da OpenAI

[DERIVED] Recomendo o GPT-6 Luna para o próximo passo. Para 50.000 tokens de entrada e 1.000 de saída, preços padrão de contexto curto, sem cache, gravação ou extras, GPT-6 Luna custa US$ 0.0055 e GPT-5.6 Luna US$ 0.0112. A economia projetada é 50.9%. Acima de 272.000 tokens de entrada a tabela do GPT-6 Luna muda. Para combinar ferramentas e raciocínio, será preciso conceder acesso à Responses e validar um adaptador que preserve o histórico de chamadas, o streaming, o cálculo de custo e o uso da memória. Nenhum acesso foi ampliado. Não há afirmação de economia já realizada.

## Disponibilidade

[REAL] Web, iOS interno, iOS externo e Android utilizam o backend comum. Mudança exclusiva do servidor, sem recursos móveis alterados ou novas compilações. TestFlight, lojas, links e convites preservados. [OPEN] Nenhum teste físico, nova verificação de loja ou conversa autenticada com usuário real. Não se alterou a Bancada, a fila científica ou o modelo em treinamento.

[REAL] Revisão independente do pacote aprovada. Bateria pós-instalação com 42 verificações, incluindo integridade, contrato e três decisões locais simuladas. Ensaios reais das APIs usaram dados fictícios, separados da carteira dos usuários. O pacote científico foi verificado localmente. Os recibos contêm os limites de cada teste.

## Fontes dos fornecedores consultadas em 19/12/2026

- [Lançamento JEV 1.16](https://typesafe.ai/blog/jev-1-16) e [preços](https://typesafe.ai/pricing)
- [DeepSeek 1214](https://api-docs.deepseek.com/news/news261214/) e [alias e preços](https://api-docs.deepseek.com/quick_start/pricing/)
- [Xiaomi MiMo](https://mimo.mi.com/docs/en-US/updates/model) e [preços](https://mimo.mi.com/docs/en-US/price/pay-as-you-go)
- [Modelos Anthropic](https://platform.claude.com/docs/en/models/overview)
- [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna), [GPT-5.6 Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna) e [tarifas](https://developers.openai.com/api/docs/pricing)
