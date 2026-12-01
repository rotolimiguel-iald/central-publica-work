# Teste manual da IALD Nativa R2 no chat normal

## Nota ao titular

Ao tocar no nome do modelo no chat normal, escolha **IALD Nativa R2 · teste manual**. Leia o aviso da opção e aceite para experimentar. A PUB011 atende em CPU e recebe texto. Cada turno usa o pacote científico ativo v413, com uma unidade de identidade, recuperação por assunto e referências verificáveis. A Nativa v4 é a opção para o contexto científico completo. Para voltar ao JEV, escolha **IALD Automática**.

A janela de 4.096 tokens inclui histórico, perfil, atividade, ciência e saída. A resposta pode usar até 256 tokens. O contador local reserva mais 256 para a formatação, seguindo o contador já utilizado no app. Uma conversa que exceda a janela recebe aviso. Anexos no pedido ou no histórico e falhas do serviço também recebem aviso. A moderação configurada requer seu consentimento próprio. A escolha da R2 e o aceite do teste ficam registrados pelos mecanismos do app.

## Componentes

O serviço de inferência é o `servir_pub011.py` da campanha PUB011. O painel existente em `iald_r2_admin.py` identifica o mesmo modelo. A opção do chat usa a porta de loopback 18081 e verifica o passo 52118, modelo, adaptador, plano, checkpoint, modalidade e janela. A implantação anterior registrou a v4 GGUF como nativa principal e uma entrada mínima de 26.764 tokens para o pipeline completo. Esse é o motivo da opção experimental de contexto compacto.

| Destino no backend | Integração |
|---|---|
| `iald_r2_chat.py` e `iald_r2_pins.json` | Preparação textual, projeção de atividade, recuperação científica, tokenizer, identidade, transporte e recibo de admissão. |
| `iald_motores.py` | Identidade e aviso versionado exclusivos da R2 com aceite e revogação no registro existente. |
| `iald_web_server.py` | Catálogo, preferência, contexto, modelo ativo e despacho autenticado em `/v1/chat/completions`. O catálogo de candidatos do JEV segue a lista preexistente. |
| `iald_chat_jobs.py` | Guarda, no worker, a seleção R2 observada pelo servidor na admissão. O job usa o mesmo despacho do chat. |
| `iald_wallet_routes.py` | Compara a escolha do worker com a da conta, acompanha o streaming e recusa a reserva automática da carteira para a R2. |

O cliente instalado renderiza `opcoes`, envia o ID escolhido e preserva o histórico recebido por `montarEnvio` quando `/api/contexto` informa contagem nativa por pedido. A opção reutiliza esses contratos. O contexto de sistema fornecido pelo cliente é substituído apenas se o hash corresponder a um dos prompts de cliente distribuídos, com o perfil integral preservado. A guarda de privacidade continua antes da admissão da memória, da carteira e dos jobs.

## Integração pela coordenação

1. Confira os pinos de `PLAN.json` contra os destinos correntes. Os dois arquivos novos exigem destino ausente. Uma divergência exige recomposição em cópia sobre a revisão corrente. O diretório `staged` contém a contribuição da R2 anterior à incorporação do seletor.
2. Use o compositor do parent em `../runtime/compose.py` sobre o plano final e `../selector/selector.patch`. Em cópia descartável, a ordem também verificada é seletor e depois `native.patch`. O servidor resultante precisa incluir a guarda que exige a própria sessão do titular para mudar sua preferência administrativa.
3. Confira o ponteiro de `iald_nucleo_fixo.json` e o manifesto contra `iald_r2_pins.json`. Cada turno recaptura a v413 ativa e verifica o manifesto e as fontes. A evidência entregue ao cliente identifica a revisão, a seleção científica, a medição de entrada e o vínculo à atividade. Ao usar H0DN, o contexto inclui o painel e a seção de ressalvas vinculados ao pacote.
4. Rode `test_contract.py` e `test_staging.py` com Python, Flask e requests locais. A opção `--live` gera dois turnos sintéticos na R2 já em execução. Os testes usam uma aplicação Flask em memória com as funções de rota do servidor, SQLite da carteira e da atividade no staging e o gerenciador real de jobs. As contas e a sessão de teste são fictícias. Nenhuma conta do app é necessária.
5. Para uma futura implantação autorizada, use o plano composto e a rotina de manutenção do parent, com revisão, comparação do baseline imediatamente antes da troca, backups dos destinos existentes e verificação dos bytes finais. O smoke autenticado após a implantação deve conferir catálogo, aceite, resposta e recuperação do job. Os clientes que já implementam os contratos acima recebem a opção pelo backend.

## Leitura dos recibos

`LIVE_TEST.json` documenta a rodada intermediária com a projeção reversível de hashes. A projeção completa inicial ocupou 4.984 tokens só para atividade, acima da janela. Uma rodada intermediária com oito tokens de saída também produziu uma resposta JSON recusada na validação funcional. O recibo final de dois turnos discrimina entrada medida, tokens informados pelo serviço em JSON, deltas recebidos pelo cliente e retokenização do texto entregue no stream. A retokenização conta os caracteres decodificados, enquanto o provedor pode gerar tokens especiais que o cliente nunca vê.
