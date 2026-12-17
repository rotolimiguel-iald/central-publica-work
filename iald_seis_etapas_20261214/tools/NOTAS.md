# Conferência das entregas do titular

[REAL] Staging de `F9.APP_SEIS_ETAPAS_20261214`, requisito `tools`, rota informada `app.release.v417`. O `project` da referência compartilhada devolveu revisão 8, requisito em andamento, sem pausa e com o mesmo lease de `CLAIM_tools.json`. O integrador conserva o preflight, as transições e a revisão independente. Nenhuma alteração no quadro, na memória comum, na produção ou no cliente.

[INPUT] Referências do integrador

- G = `C:\IALD\Central de Patentes\work\iald_seis_etapas_20261214`. Consulte `G\SESSION_REFERENCE.json` e `G\CLAIM_tools.json` na mesma missão.
- A = `C:\IALD\projetos_pyhton\IALD`. Os caminhos de `stage` são relativos a A. `baseline` contém somente cópias de leitura para conferir diferenças e executar os testes. Não instalar as cópias.
- `C:\IALD\Central de Patentes\work\iald_v417_20261214\EXPERIENCIA\CADERNO.md`, seção 1 e plano de uso. A entrega verificável mantém separados a produção do arquivo, sua inspeção e o aceite.
- `C:\IALD\MEMORIA_IALD\README.md`, `MISSION_PROTOCOL.md`, `ACTIVITY_PROTOCOL.md` e `C:\IALD\GESTAO_DE_TOKENS.md`. Leitura pontual da régua no Atlas, seção VII, e do índice vivo. A tarefa é de engenharia de servidor.

## O que integrar

[REAL] Há dois arquivos novos e uma alteração em `iald_task_session.py`. Integrar em conjunto depois de comparar os hashes de origem. O módulo do integrador `iald_pilot` deve aceitar a identidade de sessão no servidor e validar titular, vínculo, geração e flag. Somente o valor booleano `True` de `iald_pilot.allowed(user, "tools")` habilita o piloto para `luiz`. Falta do módulo, exceção, outro usuário, revogação ou falha na autorização da tarefa suprimem o campo do piloto. Não acrescentar flags a argumentos do modelo. Nenhuma ferramenta, permissão, dependência de rede, emissão de ticket ou execução foi acrescentada.

### Caminho automático das tarefas

1. `iald_task_bridge.make_scope` já cria `TaskSession`. Mantida a entrada do servidor em `_new_app_task_scope`. As operações `create_artifact`, `read_task_artifact`, `delegate_task` e `execute_python` acionam a revisão após a operação original. Usam o pedido serializado original e o armazenamento da sessão. Uma exceção anterior ao retorno segue o tratamento original de falha ou incerteza. Não há repetição de operação cara.
2. `steps[ident]["verification"]` fica no diário original de `.iald_runtime/task_runs`, vinculado ao SHA-256 do pedido normalizado e à tarefa. Retornos de ferramenta do piloto recebem um resumo `verification` se couberem no limite de 24.000 caracteres. O objeto original permanece em cache sem o resumo. A reapresentação confere o vínculo e a autorização e conserva a data da observação anterior. Uma leitura explícita refaz a inspeção. Uma falha de conferência não reclassifica o estado original de produção ou execução.
3. Para a UI, usar `checks.delivery_receipts(task_scope, user)` antes de fechar o controle da tarefa, no caminho autenticado. Retorna cópias verificadas, uma lista vazia quando não há recibo ou `None` fora do piloto. Não enviar `scope.record`, histórico, identidade, argumentos, trechos ou tickets. Não criar endpoint de leitura do diário por caminho fornecido no cliente. O gerenciador da tarefa recebe somente o resumo. O diário não é uma assinatura digital.
4. Cada `receipt_sha256` cobre o JSON sem esse próprio campo, UTF-8, `sort_keys=True`, `ensure_ascii=False`, `allow_nan=False` e separadores `(",", ":")`. Um administrador capaz de reescrever os bytes e recalcular o hash está fora da garantia.

### Pontos do servidor que dependem do integrador

[OPEN] O servidor não foi editado. Usar `import iald_task_verification as checks`. Nenhum exemplo abaixo substitui a autorização atual. Preservar sessão, consentimento, autorizações de tarefa e de mídia, tratamento de erros, cache privado e limites das respostas.

**Vista autenticada de arquivo**, em `api_task_artifact_view`, linha de referência 6612. Reaproveitar o mesmo `ArtifactStore` depois das guardas e antes de `jsonify(data)`.

```python
store = task_artifacts.ArtifactStore(SERVE_DIR)
data = artifact_view.describe(store, user, artifact_id)
receipt = checks.verify_artifact(store, user, artifact_id)
if receipt is not None:
    data["verification"] = receipt
```

A vista relê o UUID pelo mesmo proprietário e não renova o ticket. O recibo dessa vista não conhece o pedido inicial. Preservar a prévia isolada existente, sem introduzir HTML ativo. Não anexar recibos às rotas de token, download ou acesso externo.

**Exportação autenticada**, em `_gerar_exportacao`, após `EXPORTACOES.guardar` ter sucesso. Preparar o dicionário atual da resposta em `payload` e acrescentar o resultado somente quando disponível.

```python
receipt = checks.verify_export(usuario, formato, arquivo)
if receipt is not None:
    payload["verification"] = receipt
return jsonify(payload)
```

Conferir somente os bytes produzidos pelo servidor. A exportação de conversa é separada de `create_artifact`. O leitor PDF herdado admite um subconjunto estrito. Uma exportação Chrome com recursos fora dele pode gerar `NOT_VERIFIED`. Conservar o resultado da verificação do selo e os limites do download.

**Pesquisa**, nas duas saídas atuais que passam por `_science_tool`, junto das linhas 6974 e 7399. Usar um auxiliar após a execução autorizada. Não chamar a ferramenta uma segunda vez. Na primeira saída, envolver o retorno de `_science_tool` no ramo de ciência. Na segunda, envolver o retorno de `original_executor` em `task_executor`. Conservar o ramo das ferramentas de tarefa.

```python
def record_source(scope, user, name, args, returned):
    receipt = checks.observe_research(scope, user, name, args, returned)
    if receipt and receipt.get("reason") in ("research_journal_limit", "research_journal_unavailable"):
        # Surface a fixed local warning without recording the URL, query or text.
        app.logger.warning("tools: %s", receipt["reason"])
    return returned
```

Passar o retorno direto do servidor. Não aceitar textos de modelo ou corpo do cliente no lugar do retorno. `observe_research` não busca nada na web. Trabalha com o envelope externo atual e com o snapshot fixado na própria tarefa. A pesquisa fica no campo local `research_receipts`, limitado a 128 recibos por tarefa. Retornos sem escopo, de outros recursos ou fora do piloto não alteram o resultado. Falha ao persistir ou limite atingido devolve recusa ao integrador. Não reenviar a consulta.

Se a resposta final tiver URLs de citações extraídas pelo servidor, usar `checks.match_citations(task_scope, user, urls)` antes da liberação. A lista deve conter de 1 a 100 URLs. `unmatched_indices` começa em zero. A correspondência é literal com a URL final do trecho recebido na mesma tarefa. Uma URL de busca, um redirecionamento de origem ou uma URL diferente não recebem crédito automático. A função não verifica se o texto sustenta a afirmação.

## Como ler o resultado na interface

| Evidência | O que mostrar | Alcance |
|---|---|---|
| `STRUCTURE_CHECKED` | Estrutura conferida | Bytes, tipo, SHA-256 e verificações descritas em `checks`. `compared_to_tool_input` identifica o confronto com argumentos da ferramenta. Não avalia a intenção humana. |
| TXT, Markdown, JSON, PDF, PNG | Caracteres, linhas, parse ou páginas conforme o tipo | Sem renderização, leitura semântica, teste de abertura no aparelho ou conferência do conteúdo das páginas PDF. DOCX não faz parte do fluxo público examinado. |
| XLSX e CSV | Abas, células, linhas, colunas ou fórmulas | XLSX compara os dados com a especificação, valida a gramática permitida, referências e ciclos por aba. Limite de 200 mil dependências expandidas por aba. Sem recálculo ou validação dos valores exibidos. CSV confere estrutura e serialização protegida. |
| PPTX e HTML | Quantidade de slides ou títulos da página | PPTX compara títulos e tópicos quando gerado pela ferramenta. HTML passa pela política estática e pela leitura de texto fora do cabeçalho. Sem navegador, publicação, teste de links ou inspeção visual. |
| Python e `DRAFT_ONLY` | Sintaxe lida ou rascunho recebido | AST com orçamento de tamanho, tokens e operadores. Sem executar código, importar módulos do artefato, testar ou atestar o comportamento. Markdown delegado continua rascunho. |
| `EXECUTION_EVIDENCE_CHECKED` | Evidência de execução recebida | Relê o `execution.json` durável, entradas e saídas. Exige estado completo, pinos de código e JSON, comando e retorno vinculados, saída identificável e código de saída zero. Evidência truncada, mascarada, sem saída ou arquivos normalizados com hash divergente ficam sem verificação. Sem garantir execução literal ou acerto numérico. |
| `DISCOVERY_ONLY` | Referências localizadas | Busca sem crédito de leitura. |
| `WEB_EXCERPT_OBSERVED` e `PINNED_EXCERPT_CHECKED` | Trecho recebido ou trecho conferido no pacote | A web atesta somente o trecho do envelope recebido. A consulta local compara texto, paginação e origem com o snapshot. O hash do trecho não é o hash de uma página inteira. |
| `NOT_VERIFIED` ou `UNMATCHED_CITATIONS` | Conferência pendente, com motivo ou referências sem leitura | Conservar a entrega e a evidência negativa. Falta de evidência não implica erro material. Ausência de campo não indica sucesso. |

Preferir um detalhe recolhível com data, tipo, tamanho, hash e limites. Exibir separadamente geração e conferência. Usar o endereço autenticado do app já existente. Nunca mostrar o ticket no recibo. Para nova inspeção, usar a vista autenticada. Não disparar geração, pesquisa ou sandbox pelo indicador.

## Evidências reproduzíveis

[REAL] `tests/RESULT_20261214_190705_776388.json` registrou 36 testes com sucesso, sem omissões. Python 3.14.3, openpyxl 3.1.5, python-pptx 1.0.2, pypdf 6.14.2. Usados `TaskSession`, o armazenamento, a ponte e o adaptador de sandbox locais. Contas, gate, registro de atividade, snapshot científico, busca externa, reserva, SDK e retorno remoto são sintéticos. O interpretador lê a dependência local python-pptx da pasta de dependências do aplicativo, sem iniciar o aplicativo. Nenhum provedor foi chamado.

A rodada inicial `tests/RESULT_20261214_190431_604502.json` parou em `SandboxAccount.before` porque o simulador omitia `cota_global_usd`. A correção foi no simulador. O ensaio posterior passou a exigir o estado esperado de cada controle e uma chamada ao cliente fictício. O primeiro recibo, o intermediário e o último foram preservados. Não somar as contagens das rodadas.

```powershell
Set-Location -LiteralPath 'C:\IALD\Central de Patentes\work\iald_seis_etapas_20261214\tools\tests'
& C:\Python314\python.exe -B -P -X utf8 .\test_tools.py
```

[OPEN] O gate real, as conexões acima, a UI, a execução remota, a distribuição e a revisão independente ficam com o integrador. Esta entrega é uma candidata de staging. Não há atualização de produção ou conclusão automática da missão.

## Pinos medidos

| Papel | Arquivo ou objeto | SHA-256 |
|---|---|---|
| origem e cópia | `iald_task_artifacts.py` | `11f32391ae201df1a903747b3e648b875cdf2ba8f248eec044a9cdc2203acc63` |
| origem e cópia | `iald_task_session.py` | `9f28db57476d471cd2c480159f8fe2452a5c8161554193dcdff6fcf2c264e9bf` |
| origem e cópia | `iald_task_sandbox.py` | `e78960dbf02409cce94219cbfb65a6b947de957e8e306d8d49dd787a10cbde19` |
| origem e cópia | `iald_task_bridge.py` | `0d0bd115c70f34ce6c53cf0698ee6fec13de0dcaf5c60bf9624fe6b624b9ef59` |
| referência | `iald_web_server.py` | `143fd858e6113536a16e1523147a1e82e28f78b03e5b2474a93e22067b33c9a9` |
| referência | `iald_task_policy.py` | `298a3dcad150cb8d5e21d53f1e90b76346622b7591df11e2f02740f87f1984f1` |
| referência | `iald_science_snapshot.py` | `f4b8f7f313177ba6fa1f20c706b0d060ce593be2688283cdc83636a83b355bee` |
| referência | `CADERNO.md` | `790f644d7b53b0f35c028812672e4ddd1634212e96199d02d6813415cb807b61` |
| referência | `CLAIM_tools.json` | `716fb0135a3674e94447c8314583a8db7f3b6b292441c9b2046a62078c5fca8a` |
| referência | `SESSION_REFERENCE.json` | `d08f039ccf7cda4211e9aa3a04728fe294cca2a077d5779867dd49bb06032b75` |
| consulta | `iald_artifact_view.py` | `02bf8978af01713dfb347c5207188f695e6a307f61ae903d9196fff498966ddc` |
| staging | `iald_task_checks.py` | `0428423b63547460823835b557551762e4d0f8bd5080a04c08f1d0fdf2275b31` |
| staging | `iald_task_session.py` | `558d27ebebf95b4d7a1865ba598cedb95e2dbc9ceae843a25141408b7719d8cd` |
| staging | `iald_task_verification.py` | `71eb5a37982eec29ff1fa817ae2222d11768251c7b7f1ef2a1a47a2e6081cb91` |
| evidência | `BASELINE.json` | `9f28b32bab1b6c1d4aa2a2171ce275b1d7aca74b9da32a79c19ee583024ed0e5` |
| evidência | `tests/test_tools.py` | `20c2b1a30d8f11e4d42b1c328ad0ecb105ce65fad10f34e6dbfa87541aaae665` |
| evidência | `tests/RESULT_20261214_190431_604502.json` | `b0434dbdaa6380a6af48263987fc1a8cb744a5d6b933319866c649ff21ef9c8d` |
| evidência | `tests/RESULT_20261214_190521_815651.json` | `ade68729901d7a9b82f33426bc01d8a21eec07b48d0be989a6330864056db86d` |
| evidência | `tests/RESULT_20261214_190705_776388.json` | `69261789cbbd2ff7f20bd43f2197d8ec5c8abc7540edc6f0008837ff5c8423ca` |
| ACOM | `projeção da missão` | `fc51685c041800bb324b2980f107a04efed5ff4ae964a2714da2528ced8eeae0` |
