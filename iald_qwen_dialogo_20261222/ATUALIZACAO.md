# IALD Nativa · continuidade no chat

[REAL] Continuidade da Nativa P10. Uma referência inexistente em fetch_tgl interrompia a conversa. O servidor agora registra a recusa como resultado da consulta, mantém as leituras válidas e limita ciclos de pesquisa. Resultados protegidos são recusados antes da custódia. Revisão técnica distinta e 71 testes locais. A Qwen real respondeu sobre a importância da obra em 203.765 s apesar de duas referências recusadas. Após instalação, em diálogo isolado com o código do app e a Qwen real, apresentação em 82.385 s e pergunta curta subsequente em 98.007 s. Web HTTP 200, memória v418 e janela 1.048.576 preservadas. [OPEN] Piloto privado até reinício e sem teste físico. O texto gerado ainda pode superestimar a evidência científica. Duas mudanças de redação testadas e descartadas.

## Diagnóstico e correção

[REAL] A falha original ocorreu após consultar_acervo. O mesmo identificador em fetch_tgl produziu a rejeição de fonte inexistente no catálogo. Antes, essa exceção interrompia o fluxo. Agora a ferramenta orienta o uso de search_tgl e do fetch_id retornado, sem inventar ligação entre os dois catálogos. Erros de integridade continuam bloqueando.

[REAL] Um ensaio intermediário percorreu cinco consultas e encerrou sem texto. Outro encontrou conteúdo protegido. Os dois negativos foram preservados. O código instalado impede executar a mesma pesquisa mais de uma vez no mesmo turno, limita tentativas inválidas e redige com os resultados permitidos.

## Abrangência

- web — HTTP 200 após reinício. Validação de conversa em Flask isolado com função da versão instalada e Qwen real.
- ios_internal — Backend compartilhado. Sem nova compilação ou inspeção física.
- ios_external — Backend compartilhado. Sem mudança de elegibilidade ou nova distribuição.
- android — Backend compartilhado. Nenhum APK, AAB ou envio à loja nesta entrega.
- links — Sem alteração de convites e links.

## Limites

- O roteiro empregou conta simulada, memória temporária isolada, instrução de loja e ferramentas científicas locais. Sem consulta a casos privados ou reenvio da mensagem original. A prova do serviço vivo é de saúde, identidade e implantação, sem envio autenticado pelo iPhone ou navegador.
- A primeira etapa mantém enable_thinking. A redação de recuperação usa o mesmo modelo sem ferramentas nem raciocínio adicional. A janela admitida não indica ocupação de um milhão de tokens.
- A detecção de repetição compara nome e argumentos JSON normalizados na mesma execução. Consultas redigidas de forma diferente podem custar novas rodadas. Os tempos medidos variam conforme o contexto e não garantem latência ou exatidão.
- Pesos, acesso, carteira, fonte científica e gate intactos. O perfil v417 P10 continua experimental, exclusivo do operador e vinculado à inicialização atual.
- O teste com a pergunta curta da etapa instalada concluiu tecnicamente, mas o texto tratou estatística como confirmação física. O ensaio com consulta ao catálogo distinguiu os conceitos. A correção de continuidade não atesta a precisão das afirmações científicas.
- Duas alterações adicionais de orientação foram descartadas, sem implantação. Em ambos os testes de recuperação, o primeiro encerramento vazio foi simulado, seguido de redação real da Qwen. A etapa 4 misturou temas sem justificar equivalência e a 5 citou v408 com memória v418. As respostas dos ensaios foram registradas com amostras de até 1.350 caracteres e contagem total.
- O roteiro sintético emprega a pergunta aproximada descrita pelo titular. A leitura local que originou o erro foi reproduzida separadamente com os parâmetros técnicos do incidente. Nenhum reenvio do diálogo do usuário.

[Recibos e hashes](DELIVERY.json)
