# IALD · Caderno de engenharia para a próxima entrega

14 de dezembro de 2026 · App v417 · Estudo local, sem instalação

**Decisão que recomendo.** Antes de ampliar o número de integrações, tornar cada entrega verificável. Quem usa o app deve conseguir ler enquanto a IALD trabalha, conferir de onde veio a resposta e continuar sem se preocupar com o modelo. O titular conserva a escolha manual. O JEV coordena os demais usuários dentro dos direitos, custos e destinos já autorizados.

[Protótipo navegável](Estudio_IALD.html) · [Prévia do celular](previa_390.png) · [Resultados da busca](BUSCA.json) · [Reordenação](ORDEM.json) · [Rede](ENVELOPE.json) · [Controle da Bancada](../bancada/R3_8/PRE418/PARA_C1.md)

## O que medi

[REAL] O leitor da aplicação abriu a v417 instalada com 1.195 unidades. O recibo de implantação identifica 18 documentos do pacote do app. Os 13 documentos e 63.371 trechos da fila científica pertencem a outro catálogo. Buscar na fila e recuperar no app têm coberturas próprias. O registro de implantação está em [APP_ATIVO_V417.json](../APP_ATIVO_V417.json).

[REAL] No código examinado, o nome do coordenador é JEV. Não identifiquei um componente chamado JEx nos arquivos de integração e índices consultados. As medições cobrem o coordenador encontrado. Arquivos relativos a seguir ficam em `C:\IALD\projetos_pyhton\IALD`.

### 1. A decisão do JEV e a escolha final podem divergir

- `iald_auto_router.py`, linhas 251–285 e 533–555. A decisão do JEV informa o percurso. Em seguida, o servidor faz uma projeção por capacidade e substitui a escolha de executor pelo resultado da política adaptativa. A regra pode preservar a preferência inicial mesmo que o JEV tenha indicado outro executor permitido. Não medi a frequência de divergência em produção.
- `iald_task_policy.py` e `iald_adaptive_routing.py`. A ordem examinada é Kimi, MiMo, OpenAI, DeepSeek e nativa, após os filtros. O comparador pede três pares de custo e tempo por tarefa, modelo exato e modalidade, inclusive para o primeiro da lista. Havendo empate ou uma troca entre preço e tempo, conserva o primeiro.
- [MEDICOES.json](MEDICOES.json) · SQLite aberto em leitura, sem recolher conversas, contas ou identificadores. A amostra local termina em 28/11. Dos 108 registros, 92 têm status de conclusão técnica e 39 têm tipo de tarefa. Para conversas de texto com a classificação atual, o MiMo tinha 13 pares e o Kimi tinha uma observação sem par. O DeepSeek não tinha observação elegível. Três cenários sintéticos da função real confirmaram preferência inicial com dados insuficientes, mudança quando um dominava nos dois critérios e manutenção da preferência no empate entre vantagens. Não há diagnóstico de indisponibilidade do JEV nem comparação de qualidade entre provedores.
- `iald_app_providers.py`, linhas 92–98 e 540–623. A integração examinada do Kimi entrega o texto completo. A do MiMo admite fluxo incremental. Medir separadamente a primeira palavra útil, o término e a validação do resultado. Um aviso de atividade não conta como texto útil.
- `iald_auto_router.py`, linhas 462–465. A preparação de mídia e o ajuste de tamanho se repetem. O ajuste pode modificar a projeção. Antes de unificar passagens, comparar os bytes efetivos, decisões obrigatórias, consentimentos e recusas quando o estado muda. Sem essa equivalência, manter as duas.

**Primeira alteração recomendada, só em observação.** Para cada pedido elegível, registrar a classe, modalidade, faixa de contexto, capacidade exigida, versão, executor sugerido, executor escolhido, motivo, tempos, custo conhecido ou ausente, resultado e versão da política. Usar correlação opaca e retenção curta. Não guardar texto, nomes, documentos, credenciais ou trechos de uso privado nessa telemetria. Preservar a escolha atual e calcular a proposta em paralelo a partir da mesma decisão já recebida, sem pagar uma segunda inferência.

Em uso automático, quando faltar estatística compatível, manter a sugestão do JEV se elegível e adequada à tarefa. Mantêm-se as regras de destino, capacidade e orçamento. Conversa curta com necessidade de resposta progressiva favorece integração que transmita de fato. Rascunho de código favorece Kimi. Execução requer ferramenta, ambiente isolado, testes e recibo. Para ações com arquivos, orquestrar produção e conferência do resultado. Pesquisas exigem origem verificável. Claude segue reservado. R2 é piloto manual do titular. Nunca pressupor que preço de assinatura desconhecido corresponde a custo zero.

Avaliar custo por entrega aceita, incluindo as falhas e chamadas auxiliares no numerador. Separar a cota da assinatura, o custo de API e o débito na carteira. A tarefa admitida pode terminar em saldo negativo. Contabilizar cada tentativa uma vez. Trocar automaticamente de executor só diante de recusa definitiva comprovada antes de conteúdo ou efeito, dentro do consentimento e da política de custo. Se houver dúvida, consultar o mesmo identificador. A recuperação examinada em `iald_auto_recovery.py` trata explicitamente OpenAI. Ampliá-la requer contratos de recusa e testes por fornecedor.

### 2. A memória pode melhorar sem crescer

[REAL] `iald_science_snapshot.py`, linhas 173–188 e 220 em diante, usa coincidência de termos com peso adicional no rótulo. Na recuperação antecipada examinada, usa até três mensagens humanas recentes, oito candidatos e orçamento padrão de 120.000 bytes. O ensaio manteve esse orçamento. Outros conectores e perguntas podem ter limites distintos.

| Teste exploratório de 16 perguntas | Tema no primeiro trecho opcional | Tema em algum trecho opcional |
|---|---:|---:|
| Atual | 8 | 15 |
| Trocar seleção por termos raros e rótulos | 13 | 15 |
| Reordenar os já selecionados | 12 | 15 |

[REAL] A reordenação preservou os bytes de cada unidade, o tamanho serializado e a posição da unidade global nos 16 casos. O resumo criptográfico da seleção é recalculado quando a ordem muda. O texto final pode consumir uma quantidade diferente de tokens. A segunda opção encontrou soldagem, mas perdeu estrutura fina. A terceira manteve estrutura fina, embora mais abaixo, e não recuperou soldagem. A presença de um marcador lexical não avalia a resposta, o raciocínio nem a verdade de uma proposição. A terceira estratégia foi desenhada após observar as duas primeiras.

[DERIVED] Separar quatro camadas. A instrução-mãe e o núcleo científico entram com a identidade da versão. A memória da conversa guarda obrigações, intenções, decisões e correções com origem. A busca reordena unidades opcionais inteiras. Uma segunda consulta busca termos equivalentes e documentos ainda ausentes quando a pergunta pedir detalhe. A projeção holográfica pode priorizar candidatos opcionais, preservando o original e oferecendo reabertura. Nunca cortar estado obrigatório para ganhar velocidade. Preferência pessoal revisável e ratificação do cânone seguem vias independentes.

Para promoção, reservar 60 perguntas inéditas, incluindo seguimento sem repetir o assunto, citações conflitantes, nomes formais, datas e perguntas sem resposta no acervo. Antes de rodar, fixar fonte esperada, alcance e critério. Revisores distintos classificam as respostas sem ver o executor. Recusar qualquer mudança que perca fonte obrigatória ou piore a precisão de citação. Repetir o ensaio após a v418 sem transferir os resultados da v417.

### 3. A rede precisa escolher pelo tempo total

[REAL] `psinet_engine.py` prevê uma integração com a porta ACOM da Central. O transporte de chat é outra implementação, em `app/chat_wire_codec.mjs` e `app/iald_transport.mjs`. O codec de chat usa deflate com Base64 se poupar pelo menos 1.024 bytes e 5%. O laboratório comparou esses bytes com um envelope experimental de mesmo desenho, com identificador próprio, para o ACOM em fidelidade exata.

| JSON sintético | Original | Envio atual | ACOM com envelope | Melhor neste ensaio |
|---|---:|---:|---:|---|
| Curto | 149 | 149 | 1.230 | Atual |
| Texto repetitivo | 91.613 | 10.429 | 7.492 | ACOM por tamanho |
| Binário previamente comprimido, em Base64 | 699.422 | 699.422 | 705.145 | Atual |

Todos os exemplos tiveram recuperação exata. No texto repetitivo a diferença foi de 2.937 bytes, ou 28,2% do envio atual. A 1 Mb/s isso pouparia cerca de 23,5 ms de transmissão ideal. Na primeira comparação local, o ACOM levou cerca de 57 ms para comprimir e recuperar o texto. No ensaio do cliente, a soma das medianas de preparação e leitura ficou perto de 3,8 ms. Os ambientes Python e Node têm funções diferentes. Comparar no mesmo aparelho com o retorno do servidor antes de prever qualquer aceleração.

[DERIVED] Evitar testar compressão abaixo de 1.024 bytes após todas as validações necessárias, pois essa economia é matematicamente impossível nessa faixa. Priorizar a retomada de anexos por blocos confirmados, referências opacas por conta e conversa, vencimento, exclusão e revalidação. Testar perda de conectividade, hash incorreto e acesso cruzado. Medir tempo no aparelho, bytes totais incluindo o protocolo e custo de processamento. O custo de tokens depois de descompactar continua independente. Nenhum novo codec deve receber dados reais antes de revisão, negociação nas duas pontas e limites de expansão.

## Plano de uso

1. **Titular.** Instrumentar o ciclo completo e revisar cada discrepância entre escolha e entrega. Atalhos contextuais no chat para aprofundar, checar a fonte, continuar e gerar um arquivo. Preservar o indicador β dourado apenas nas etapas reais, o modo pensar, a leitura estável e o teclado recolhível.
2. **Piloto.** Adotar a mudança de menor risco por vez. Medir sessões longas, cancelamento, navegação offline, documentos, fórmulas, leitura ampliada e retomada. Tentar abrir cada artefato com sessão válida e expirada. Conferir se a tabela recalcula e se a página abre em prévia protegida. Segregar os painéis internos.
3. **Ampliação.** Cada recurso deve poder voltar individualmente à política anterior. Publicar cliente somente após conferir o mesmo comportamento na web, iOS Equipe e Piloto e Android. Medir conclusão útil, tempo no percentil 95, custo e erros por classe. Separar uso diário da experimentação na RTX e reservar a Bancada aos fluxos do titular após liberação da c1.

A matriz dos 16 itens do Atlas está na aba “16 tecnologias”. São cinco propostas de piloto, quatro de laboratório e sete de pesquisa. Nenhuma nova incorporação em produção ou avaliação de situação jurídica foi realizada. As metas do protótipo são propostas para decisão futura.

## Como conferir a evidência

Os scripts de leitura e laboratório desta pasta foram executados com Python 3.14 isolado, sem gravar bytecode, e Node local. A ordem é `diagnostico.py` com `codec.mjs`, `acom_exato.py`, `envelope.py`, `busca.py` e `reordenar_r2.py`. Os arquivos JSON foram gravados pelo integrador. Usar uma pasta nova e versões fixadas ao repetir. A primeira versão de reordenar parou na importação, sem produzir medida. Usar a R2 para reproduzir. Os programas dependem dos caminhos locais da IALD. O HTML é independente e funciona offline. [QA de interface](QA_FINAL.json) usa Chromium local e exemplos guiados. Não houve teste em aparelhos físicos, envio a provedor, inferência de modelo, publicação em loja, alteração de política ou reinício de serviço neste estudo.
