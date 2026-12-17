# Piloto do chat · integração do cliente

[REAL] **Staging pronto para integração.** As duas alterações distribuíveis estão em [iald.js](stage/app/iald.js) e [iald.css](stage/app/iald.css). O [HTML original](baseline/app/index.html) atende ao piloto sem alteração. O cliente cria os controles apenas no escopo autorizado. O [manifesto](MANIFESTO.json) registra os bytes, os SHA-256 e as referências desta rodada.

[INPUT] F9.APP_SEIS_ETAPAS_20261214 · rota app.release.v417 · tarefa `client` · revisão 8 · lease `e9f9013c-b271-4ed0-956a-34bd66deade3`. Critério registrado no [recibo do integrador](../CLAIM_client.json) — Chat interativo, leitura estável e ações contextuais, escopo do titular na web, iOS e Android. Referência [SESSION_REFERENCE.json](../SESSION_REFERENCE.json) consultada por `project`. Preflight sob responsabilidade do integrador. ACOM e quadro inalterados por esta subtarefa.

## Como integrar

1. Confronte os três originais de `C:\IALD\projetos_pyhton\IALD\app` com a tabela abaixo. Se o JS já tiver recebido mudanças do transporte, mescle o delta entre `baseline/app` e `stage/app`. Preserve os trechos do agente de transporte. No JS do cliente, a leitura de capacidade usa `fetchIALD` com a mesma base, credenciais e cabeçalho do app. A resposta da sondagem opcional sai antes do tratamento de logout nativo para impedir que um 401 dessa rota encerre uma sessão antiga. Os demais pedidos mantêm o fluxo anterior.
2. No servidor, em `GET /api/iald/pilot`, valide a identidade da sessão e a autorização por `iald_pilot.allowed(user, 'client')`. Só inclua `client` para o titular efetivamente habilitado. Responda `Content-Type: application/json` e `Cache-Control: private, no-store` com o CORS normal autorizado do invólucro. Exemplo mínimo de habilitação — `{"enabled":true,"features":["client"]}`. Os outros nomes de recurso podem coexistir. A decisão exige HTTP 200, booleano verdadeiro e uma lista de strings com o valor exato. Erro, redirecionamento, JSON inválido ou ausência do recurso mantêm a apresentação anterior. A sondagem expira em seis segundos.
3. Não há evento novo, mudança de corpo de chat, formato SSE, módulo de transporte, contrato de artefato ou dependência remota. Preserve na mesclagem a integração opcional `onMetadata` em `mountArtifactAccess`, os pontos `readingPilot` e `stableReadingPrefix`. A prévia exige as rotas de artefato já existentes e seus controles de acesso. Replique os dois recursos mesclados nas superfícies web, iOS e Android. Exclua baseline, testes, capturas e notas do pacote de distribuição.
4. Para desligar, remova o recurso na autorização do servidor. O cliente consulta após identificar a conta e novamente na retomada após suspensão. Não há consulta periódica. Para aplicar imediatamente numa aba já aberta, recarregue o cliente. O servidor continua responsável pelas permissões de cada operação. Uma recusa de recurso não invalida os dados do chat.

## O que o piloto faz

- **Leitura.** O botão Aa oferece leitura maior e mais contraste. As escolhas ficam na memória da página, vinculadas à conta, e saem no logout. O cliente tenta manter a linha visível ao ampliar, respeita a seleção e a rolagem manual, e deixa a fórmula longa rolar dentro da resposta. Em telas de pelo menos 861 px, a camada móvel da barra lateral deixa de interceptar a conversa apenas no piloto público.
- **Espera.** O β dourado acompanha os estados já emitidos pela execução. O texto visível indica fila, envio, recuperação ou andamento. O cliente preserva Pensar e os dados originais. Durante o fluxo, aguarda o fechamento do parágrafo, fórmula ou bloco de código. Uma resposta sem separação de parágrafos pode aparecer por inteiro apenas ao concluir. Interrupção e retirada por moderação seguem o tratamento existente.
- **Ações.** Aprofundar, Continuar, Gerar arquivo e Pedir fontes escrevem um rascunho editável. Um campo já preenchido, anexo ou edição em andamento impede a substituição. Só a ação humana de envio segue para a rota normal. O atalho de arquivo respeita a restrição explícita de `generate_file` do plano. Nenhuma ação do piloto aparece no chat privado.
- **Referências.** Fontes agrupa os links HTTPS externos elegíveis já presentes na resposta e informa a ausência de links quando for o caso. Não há consulta automática. O cliente não comprova que o modelo abriu uma página nem liga versões científicas por inferência. A listagem não reproduz endereços internos de arquivo, links com credenciais ou parâmetros sensíveis reconhecidos.
- **Arquivos.** Um link reconhecido pelo leitor de artefatos oferece “Abrir e conferir”. O botão chama o leitor autenticado existente. Após validar os metadados de `/api/task-artifacts/{id}/view`, a janela exibe o nome, tamanho, SHA-256 e a prévia isolada quando há HTML de site. Outros tipos mantêm a abertura existente. A cópia escolhida pelo usuário passa por comparação de tamanho e SHA-256 com Web Crypto no aparelho. Não há upload. O limite local de 32 MiB contém o uso de memória da comparação integral. Arquivos maiores ainda podem ser abertos pelo fluxo anterior. Correspondência dos bytes não avalia a correção do conteúdo ou o recálculo de uma planilha.

## Integridade medida

[REAL] SHA-256 lidos dos arquivos. As cópias de origem são idênticas aos respectivos originais na conferência final.

| Arquivo | Original e cópia em baseline | Staging |
|---|---|---|
| app/iald.js | `750446d290c4ed8bea57a6e20d168f4c4efe3c04407c5afa52a756c8a5202624` | `e0343f64da36c2b942fcb61fbe7af1e9c77f76d7aabb921924b8a0429fd135f1` |
| app/iald.css | `2eae14c8e682657d0ee3c433789a500c1065e574de1853c44f71cfa886752e52` | `d8b1f023ec10bf71d5796f05326395a0229e119ec87581e71cdb8ab12c639670` |
| app/index.html | `9735e3b92555d1b03c975e09beaeeaa8c65e8caa23c25e190c99aaf662aa9e1c` | Sem alteração |

## Verificação sintética

[REAL] [Rodada 08](tests/results-08.json) · 111 verificações aprovadas no Chrome 158.0.8127.38 com Playwright. O [teste](tests/qa.cjs) intercepta todas as solicitações do contexto, injeta conta, histórico, rotas e respostas sintéticos, usa os recursos estáticos locais do app e substitui os prompts científicos por constantes de teste. Não houve conversa com provedor, login real, implantação, compilação ou dispositivo físico. O teste estático compara os trechos de transporte, montagem do pedido, envio e renderização matemática com a referência. Conferência de sintaxe por `node --check`.

| Superfície simulada | Resultado |
|---|---|
| [Web 1280 × 900](tests/08-web-chat.png) | Barra lateral aberta com conversa acessível. [Conferência de arquivo](tests/08-web-check.png) com igualdade e controles negativos de tamanho e hash. |
| [iOS 390 × 844](tests/08-ios-chat.png) | [Ampliação e fontes](tests/08-ios-reading.png), [espera e resposta parcial](tests/08-ios-wait.png), retomada, retirada, seleção e fim de sessão. |
| [Android 360 × 800](tests/08-android-chat.png) | Tema escuro, ações, edição, troca da conversa, menu móvel e logout. |
| Largura de 320 px | Mesmo parágrafo sob o ponto de leitura antes e depois da ampliação. Fórmula longa com rolagem interna. |

[REAL] Nos três cenários principais, prosa de 14 para 18 px, fórmula de 17,168 para 21,12 px, entrada preservada em 16 px e largura excedente da conversa de 0 px. Exercitados também cancelamento único, envio explícito, bloqueio de resposta antiga, ausência de autorização, revogação na retomada, escopo privado sintético, metadados trocados, conteúdo retirado e proteção da prévia.

**Histórico.** Os resultados anteriores permanecem em `tests/results-01.json` a `results-07.json`. A primeira comparação usou um nome de função incorreto. A segunda revelou a sobreposição da barra lateral. A terceira expôs uma injeção do próprio simulador dentro da prévia isolada, corrigida sem abrir o sandbox. A quarta passou no subconjunto inicial. A quinta revelou interferência do menu Aa na amostragem de posição. A sexta passou após o ajuste. A sétima conferiu a visibilidade da fonte, e a oitava acrescentou a limpeza do aviso de rascunho. Use as capturas prefixadas por 08 para o resultado atual. Capturas preliminares sem prefixo foram reutilizadas durante a depuração.

[OPEN] O ensaio com dimensões e plataforma simuladas usa o mesmo Chromium. Autorização real do servidor, WebKit, WebViews nativas, teclado físico, integração final com transporte e ferramentas, grupos de distribuição e instalação continuam com o integrador. Este relatório não é aceite independente.

### Repetição local

Na pasta client, use uma identificação inédita para preservar os recibos. A montagem dos testes lê apenas os recursos estáticos referidos no código. O Chrome roda sem perfil do titular.

```powershell
$env:PLAYWRIGHT_LIB = 'C:/Users/rotol/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright'
$env:RUN_ID = Get-Date -Format 'yyyyMMdd_HHmmss'
$env:TEMP = (Resolve-Path -LiteralPath '.\tests').Path
$env:TMP = $env:TEMP
node --check .\stage\app\iald.js
node .\tests\qa.cjs
```
