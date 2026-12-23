# Integração do GPT-6 Luna e piloto MiMo Flash
19/12/2026 · IALD · F9.APP_LUNA_FLASH_20261219

## Recomendação
[DERIVED] Conservar o Flash como opção econômica para uma resposta direta, com o contexto científico habitual. A complexidade do acervo justifica o cuidado na escolha do modelo. O tamanho da entrada, por si só, não determina quanta análise uma pergunta exige.

## O que mudou
[REAL] O servidor compartilhado carrega GPT-6 Luna pelo endpoint /v1/responses. A chave restrita existente do projeto IALD recebeu a permissão de escrita em Responses. Chat Completions foi preservado. O adaptador pede store=false e esforço low, preserva eventos de ferramenta em série e só aceita a identidade de modelo prevista. A opção rápida continua desativada. O esforço solicitado não garante um número mínimo de tokens de raciocínio.
 
[REAL] O JEV jev-1.16.0 mantém os filtros de acesso, consentimento e orçamento. O piloto só considera o MiMo 2.6 Flash no automático do titular quando a rota já escolheu MiMo, a confiança é suficiente e o pedido inicial é textual, simples e direto. A instrução de sistema do aplicativo não conta como turno anterior. Exemplos elegíveis incluem saudações, algumas traduções e perguntas factuais específicas. Não existe botão novo. MiMo manual continua Pro. Anexos, ferramentas, busca, continuidade, comandos de pesquisa e desenvolvimento científico ficam fora desse piloto. O fluxo privado não foi alterado.

[REAL] O pacote ativo continua em v418. O servidor carregou 37.593 blocos Lean em RAM na inicialização, em 47.031 s. A identidade científica instalada coincide com a anterior. Os dois ensaios MiMo usaram o mesmo núcleo de 101100 bytes e o mesmo contexto recuperado, totalizando 182034 bytes de sistema. A capacidade de consulta do acervo permanece disponível na IALD. Cada execução usa o núcleo e os trechos recuperados dentro da janela vigente. O piloto Flash recebe o material já carregado e responde sem ferramentas. Janela do Luna configurada em 480000 tokens antes dos limites por conta e das reservas de saída.

## Medições
[REAL] O teste perguntou versão, autoria e Meia-Nat. As duas respostas foram iguais por SHA-256, com pensamento ativado e sem leitura de cache registrada.

| MiMo 2.6 | Entrada | Saída | Primeiro texto | Duração | Custo estimado |
|---|---:|---:|---:|---:|---:|
| Flash | 65136 | 133 | 9.87 s | 10.324 s | US$ 0.00916 |
| Pro | 57565 | 123 | 12.308 s | 12.624 s | US$ 0.02515 |

[DERIVED] Nesta única comparação o custo estimado caiu 63.59% apesar da contagem de entrada maior no Flash. Os preços são estimativas pelos [valores do fornecedor](https://mimo.mi.com/docs/en-US/price/pay-as-you-go). Um par de perguntas iguais não comprova vantagem geral de qualidade, latência ou gasto mensal.

[REAL] No Luna, uma ferramenta fictícia retornou seu marcador ao modelo em uma segunda chamada. Na versão final do adaptador, houve 61.061 tokens de cache para 61.104 de entrada no segundo passo. O teste literal de v418 nesse passo ficou inconclusivo. O texto não foi guardado e o motivo da divergência permanece desconhecido. Um ensaio independente com formato numérico retornou 418, o marcador e o autor corretos, com outra quantidade de trechos recuperados. A API reportou zero tokens de raciocínio nesses exemplos curtos. A imagem sintética de duas cores também foi reconhecida. Documentação do [modelo](https://developers.openai.com/api/docs/models/gpt-6-luna) e [tarifas](https://developers.openai.com/api/docs/pricing).

## Decisões do JEV
[REAL] Foram feitas quatro chamadas reais ao JEV 1.16.0, uma por cenário sintético, sem enviar conversas nem acionar o executor depois da decisão. O ensaio usa o perfil elegível local, métricas vazias e sem o catálogo adicional do operador. São decisões da política integrada da IALD. A preferência local por Kimi e depois MiMo também participa da seleção.

| Cenário | Executor final | Observação |
|---|---|---|
| Saudação com cinco opções | Kimi | Preferência do servidor aplicada com confiança de executor 0,51 |
| Tradução entre MiMo e Luna | MiMo Pro | Quase empate, confiança de executor 0,02 |
| Correção ortográfica apenas com MiMo | MiMo Pro | Confiança de memória 0,52, abaixo do mínimo. A política preservou a consulta às fontes |
| Mesma saudação apenas com MiMo | MiMo Flash | Caminho direto com memória carregada, sem ferramentas |

[REAL] A revisão automática impediu o envio do catálogo interno de capacidades e protocolos do operador à TypeSafe. O filtro de funções do titular foi exercitado localmente com dez casos sintéticos, rede bloqueada e JEV simulado. O cenário completo com esse catálogo não foi validado no provedor. O primeiro ensaio local com opção única trazia a identidade de outro modelo e foi recusado antes de qualquer chamada. A primeira versão do teste de perfil também parou localmente por variável ausente, corrigida no segundo script. Esses problemas pertenciam aos ensaios.


## Verificação e disponibilidade
[REAL] Revisão independente aprovada depois da correção de validação de identidade e execução serial. As três suítes de 13, 11 e 7 testes passaram. As 74 verificações antes e 75 depois da troca têm casos em comum, incluindo 10 decisões simuladas. Dez módulos conferidos, nove cópias dos antecessores e um novo adaptador. Apenas o processo web da IALD foi reiniciado pelo supervisor com a fila ociosa. O retrato financeiro agregado se manteve igual. Login público e local HTTP 200. Consulta anônima à rota protegida HTTP 401. A verificação do vínculo do piloto em processo separado recusou o perfil sem registro e confirmou o titular depois do registro do leitor de identidade.

| Canal | Resultado |
|---|---|
| Web | Backend instalado e acesso conferido |
| iOS · Equipe e Piloto | Mesmo backend, cliente sem alteração |
| Android | Mesmo backend, cliente sem alteração |
| Lojas, links e convites | Sem novas compilações ou distribuição, links e convites preservados |

[OPEN] Não houve teste físico no celular ou conversa nova pela interface autenticada. Os testes do provedor, do roteamento e das ferramentas valem nos casos medidos. Permanecem em aberto a qualidade em derivação longa e o custo por resposta aceita em uso prolongado. A reserva prévia não mede separadamente o raciocínio cifrado reenviado. Para imagens, usa uma estimativa conservadora. Os preços da aplicação não são uma fatura. Nenhum original científico ou dado privado de caso foi modificado.
