# Nativa Qwen4 no aplicativo

[REAL] Nativa Qwen4 P10 v417, memória científica v418, janela 1.048.576 ativa no piloto manual privado. O contador real aceitou 1000022 tokens de entrada. Corrigida a corrida de revisão no fim do SSE antes de consultar uma ferramenta. O chat em Flask isolado com prompt da loja e modelo real apresentou a IALD em 83.533 s, 464 caracteres, 2 etapa(s). 45 testes no recibo. Backend compartilhado, HTTP 200. Sem nova build, sem alteração de pesos ou carteira. [OPEN] Não houve teste físico nem geração com 1M. Perfil temporário termina ao reiniciar o Windows.

Teste aritmético com o primeiro filtro em Flask isolado, resposta de 43+28 igual a 71. DELTA_CHECK confirmou todas as divisões possíveis dessa resposta no filtro final. Medição inicial de tempo e tamanho: 40.245 s, 3 caracteres. Ver recibo.

A entrada em modo pensar é obrigatória. Após um término íntegro sem texto ou uma apresentação inválida, é admitida uma etapa distinta de redação local sem ferramentas nem raciocínio adicional. A redação da apresentação tem identidade e autoria orientadas pelo protocolo do app. O recibo PATCH_ONLINE registra também a memória livre da placa ao fim da instalação. A entrada máxima foi verificada com o tokenizador, sem geração de um milhão. As duas etapas usaram a mesma Qwen local. Não se assume raciocínio efetivo pela configuração do template. Os demais pedidos continuam livres para usar as ferramentas permitidas. Não se promete acurácia universal. Os testes de transporte usam armazenamento temporário e a autenticação é simulada. Os erros originais constam nos recibos ao lado.

A implantação usa o mesmo controlador de piloto verificado com pausa e retorno protegido, sem programação para outro logon. Uma reversão deve verificar a identidade e ociosidade da web e da GPU antes de acionar a parada do controlador. Nunca encerrar por nome. A retomada da Nativa antiga na porta 8081 depende do supervisor de origem. Não reinstalar o piloto antigo com PID encerrado.

- web — 8082 verificado, teste na rota Flask isolada com modelo local e perfil de loja
- ios_internal — mesmo backend, sem nova build, sem teste no iPhone
- ios_external — mesmo backend, sem ampliação de elegibilidade
- android — mesmo backend, sem alteração de APK nem publicação
- links — inalterados
