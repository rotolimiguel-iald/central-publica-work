# Piloto IALD • empacotamento 5.0

**[REAL] Staging da unidade F9.APP_SEIS_ETAPAS_20261214, tarefa deploy.** A projeção da referência autorizada retornou revisão 8 na consulta inicial. O integrador mantém o lease, o preflight, a revisão independente e as transições. A rota informada é app.release.v417. Esta entrega não altera servidor, quadro, memória, Git de origem ou distribuição.

**[REAL]** A cópia byte a byte e os SHA-256 estão em [BASE.json](BASE.json). A entrega anterior fica em app_pensar_fixo_20261127/ios49_20261128, sob a mesma pasta work. O HEAD local confere com release5/COMMIT.json e os blobs do escopo permitido. A última base observada é iOS 5.0 (50) e Android 5.0 (45). O estágio já contém os dois arquivos nativos de 51 e 46. Versões 5.0.0 dos manifestos npm preservadas.

| Medida local | Resultado |
|---|---|
| Base imutável em baseline/iald-app | 314 arquivos, dos quais 175 são entradas da compilação isolada |
| Clientes por origem | 43 arquivos em www, 45 em iOS, 45 em Android antes do piloto |
| APK e AAB 45 | 48 recursos por arquivo, incluindo a ponte gerada e excluindo os perfis dexopt |
| Cache completo reutilizável | 3283 transformações, 11075 arquivos e 590300605 bytes |
| Espaço livre em C no registro | 1217956036608 bytes. A compilação mede de novo e reserva o tamanho do cache mais 4 GiB |
| Ensaios | [19 testes sintéticos](tests/RESULTADO.json) e [Git local descartável](tests/GIT_LOCAL.json) |

**[OPEN]** Sem leitura antecipada de release. Falta o integrador finalizar os três arquivos, revisar a autorização no servidor e conferir a disponibilidade externa das numerações. O código 46 estava livre no histórico local consultado. O preparo, a compilação e a aplicação recusam colisão local. Não há reserva de número na Apple, no Google Play ou em outra fila. Se houver conflito, pare e revise a base. Não renumere artefatos prontos.

## Contrato de integração

1. O integrador fornece os três arquivos finais em G/release/stage/app. O JavaScript precisa carregar o módulo relativo iald_pilot_wire.mjs. A checagem local mede a referência textual e a sintaxe dos dois módulos. O uso no navegador e no WebView exige ensaio funcional separado. Servir o módulo como JavaScript na mesma política dos demais módulos do app. Conferir também as rotas autenticadas e a política de cache.
2. O integrador protege no servidor cada ação e negociação com iald_pilot.allowed(user, feature). Identidade, geração e flags são decididas no servidor. O cliente é compartilhado e não deve conter contas, chaves ou privilégios. Em ausência de autorização preservar o fluxo anterior. Revisar o novo .mjs separadamente, pois scripts/validate-release.mjs da origem varre conteúdo de js, html, css e json.
3. O piloto precisa de testes do titular e de controle em conta sintética distinta, com flags desativadas, sessão expirada, geração trocada e recusa da negociação. Registrar fluxo anterior, carregamento do módulo, cancelamento, offline, retomada, anexos, fórmulas, indicador β e teclado. O [caderno](../../iald_v417_20261214/EXPERIENCIA/CADERNO.md) orienta a matriz. Esses ensaios e a aprovação por terceiro ficam pendentes.
4. Sincronizar só o delta do plano em iald-app/www, iald-app/ios/App/App/public e iald-app/android/app/src/main/assets/public, além de ios/App/App.xcodeproj/project.pbxproj e android/app/build.gradle. Somente aplicar faz essa troca. Não sobrepor a árvore inteira, não rodar cap sync na origem e não incluir stage/tools na instalação. A web em A/app fica sob o plano separado do integrador.
5. A base assinada já contém dois backups públicos antigos dentro de public, listados em BASE.json no campo legacy_backups. A cópia preserva os bytes históricos. Nenhum backup novo entra nos recursos ou no Git. O Xcode Cloud roda npm run sync:ios a partir de www do Git. Arquivos locais não rastreados não são incluídos por essa via. Conferir o conteúdo do pacote iOS pela CI.

## Sequência do integrador

Use PowerShell na mesma sessão. Confira os pinos ao final deste documento antes de executar. Só prossiga após cada sucesso. A preparação escreve apenas em mobile. Os outros blocos têm efeitos separados.

~~~powershell
$ErrorActionPreference = 'Stop'
$G = 'C:\IALD\Central de Patentes\work\iald_seis_etapas_20261214'
$M = Join-Path $G 'mobile'
$B = 'C:\IALD\projetos_pyhton\IALD\iald-app'
$Py = 'C:\Python314\python.exe'
$Script = Join-Path $M 'stage\tools\empacotar.py'
$GitLocal = Join-Path $M 'stage\tools\git_restrito.py'
$Base = '560a1e0e689a460327584d00f2cbba5c6dde7f74e7d4e5781ae1a466fb38d338'
function Invoke-PilotoPython {
    & $Py -I -B -X utf8 @args
    if ($LASTEXITCODE -ne 0) { throw 'Etapa recusada' }
}
function Invoke-PilotoGit {
    & git -C $B @args
    if ($LASTEXITCODE -ne 0) { throw 'Git recusou a operação' }
}
if ((Get-FileHash -LiteralPath "$M\BASE.json").Hash -ne $Base) { throw 'Base divergente' }
$BaseInfo = Get-Content -LiteralPath "$M\BASE.json" -Raw -Encoding utf8 | ConvertFrom-Json
foreach ($item in $BaseInfo.tools.PSObject.Properties) {
    if ((Get-FileHash -LiteralPath (Join-Path "$M\stage\tools" $item.Name)).Hash -ne $item.Value) { throw 'Ferramenta divergente' }
}
if ((Get-FileHash -LiteralPath $GitLocal).Hash -ne 'dcc620de54ccfb67ec5963a4842377c7cb698f195d4de4b959413652666236dc') { throw 'Git local divergente' }
Invoke-PilotoPython $Script preparar --base $Base
$Plano = (Get-FileHash -LiteralPath "$M\PLANO.json").Hash.ToLowerInvariant()
Get-Content -LiteralPath "$M\PLANO.json" -Raw -Encoding utf8
$Plano
~~~

**[OPEN] Revisão distinta.** Conferir o SHA impresso, os três hashes web, o controle de titular e o delta de até 11 arquivos. Congelar esse valor de $Plano para todas as próximas etapas. A base já foi criada por inventario. Não recriá-la. Uma mudança posterior exige novo staging revisado.

### Compilar e auditar em cópia

Só o integrador autorizado executa o bloco abaixo. O Gradle anterior resolve a assinatura local por meio do script isolado da versão 45, conferido por SHA e alterado apenas no versionCode. Os scripts Python não abrem nem copiam chaves ou arquivo de assinatura. O Gradle usa a configuração de assinatura preexistente na hora da compilação. O projeto descartável fica em b/c/android. Uma tentativa por diretório, um worker, modo offline, cache de dependências somente leitura, transformações copiadas e diretórios temporários próprios. A sessão que preparou esta entrega não executou Gradle.

~~~powershell
Invoke-PilotoPython $Script compilar --plano $Plano --assinar
Invoke-PilotoPython $Script auditar --plano $Plano
Get-Content -LiteralPath "$M\AUDIT.json" -Raw -Encoding utf8
~~~

Verificar b/INTENT.json, b/SOURCES.json, b/CACHE.json, b/BUILD.json e AUDIT.json. Se a tentativa existir sem conclusão, reconciliar no mesmo diretório. Não repetir a assinatura automaticamente. A auditoria pode ser executada separadamente para os mesmos bytes. Ela exige pacote br.ia.IALD, versão 5.0, código 46, integridade ZIP, manifestos, APK verificado por apksigner, AAB por jarsigner e keytool e mesmo certificado do APK 45. Espera 49 recursos, incluindo os três do piloto. A tabela de recursos, res e lib são comparados à base, o conjunto de DEX é fixado e diferenças de conteúdo DEX aparecem em dex_changed. Investigar diferenças antes de aplicar. O controle de recursos exclui os perfis dexopt. O hash dos artefatos inclui todos os bytes.

### Aplicar os três clientes e conferir

O próximo bloco altera os três destinos reais e os dois arquivos de versão. Executar somente após revisar o plano e a auditoria, com a origem estável e sem sincronizadores concorrentes. O instalador web não deve tocar nesses mesmos caminhos. A aplicação verifica branch, HEAD, blobs, índice vazio, hashes anteriores, recursos intactos e hashes finais. Cada troca é atômica por arquivo. A transação completa usa cópia prévia em mobile/transactions e reversão em caso de erro capturado. Se o processo parar abruptamente, comparar o INTENT aos destinos antes de retomar.

~~~powershell
Invoke-PilotoPython $Script aplicar --plano $Plano --confirmar APLICAR
Invoke-PilotoPython $Script conferir --plano $Plano
& node "$B\scripts\validate-release.mjs"
if ($LASTEXITCODE -ne 0) { throw 'Validação do cliente recusada' }
~~~

Para desfazer **antes de indexar**, com os mesmos arquivos, HEAD, índice vazio e plano válido, executar somente se necessário o comando abaixo. O módulo novo é movido para o registro local da transação. Após commit ou publicação, usar nova reversão revisada e preservar o histórico.

~~~powershell
Invoke-PilotoPython $Script reverter --plano $Plano --confirmar REVERTER
~~~

### Git privado do integrador

O roteiro a seguir é separado da aplicação e depende da autorização para publicação. O teste local usou apenas um repositório de exemplo sem remoto. A lista permitida contém os três nomes web sob www e ios/App/App/public, mais os dois arquivos nativos. Arquivos sem delta são omitidos. Os assets Android gerados ficam fora do Git. O script grava os blobs sem filtros para preservar CRLF, confere o índice completo e depois o commit. Não use git add geral. Os dois comandos com remote_tip e o push exigem rede e ficam exclusivamente para o integrador.

~~~powershell
$Anterior = 'C:\IALD\Central de Patentes\work\app_pensar_fixo_20261127\mobile'
$CheckRemote = 'import sys; sys.path.insert(0,sys.argv[1]); import private_git; print(private_git.remote_tip())'
$Origem = Invoke-PilotoPython -c $CheckRemote $Anterior
if ($Origem -cne $BaseInfo.commit) { throw 'Remoto mudou ou não é o privado esperado' }
Invoke-PilotoPython $GitLocal indexar --plano $Plano
Invoke-PilotoPython $GitLocal indice --plano $Plano
Invoke-PilotoGit diff --cached --no-ext-diff --no-textconv --name-only
Invoke-PilotoGit commit -m 'IALD 5.0 | piloto do titular | iOS 51 e Android 46'
Invoke-PilotoPython $GitLocal commit --plano $Plano
$Novo = Invoke-PilotoGit rev-parse HEAD
if ((Invoke-PilotoPython -c $CheckRemote $Anterior) -cne $Origem) { throw 'Remoto mudou antes do push' }
Invoke-PilotoGit push origin "$($Novo):refs/heads/codex/mobile-release"
if ((Invoke-PilotoPython -c $CheckRemote $Anterior) -cne $Novo) { throw 'Push sem recibo confirmado. Reconciliar sem repetir' }
~~~

O helper anterior consulta a privacidade de rotolimiguel-iald/iald-app, a URL configurada e a ponta da branch. Em dúvida sobre o resultado de um envio, consultar a ponta e a CI antes de uma nova ação. Não forçar push. Os recibos locais INDICE.json e COMMIT_LOCAL.json não provam envio.

### Disponibilidade a registrar pelo integrador

| Superfície | Evidência ainda necessária |
|---|---|
| Web | Servidor com autorização por recurso, trio final por hash e matriz titular/controle |
| iOS 5.0 (51) | Uma execução Cloud para o commit, processamento e disponibilidade nos grupos aplicáveis Equipe e Piloto, participação do titular e teste do módulo em aparelho |
| Android 5.0 (46) | AUDIT.json, publicação aditiva autorizada do APK, recusa anônima, download autenticado com mesmo hash, instalação testada em separado |
| Google Play | AAB é artefato de distribuição. Sem envio ou alegação de publicação |

A distribuição do cliente não concede a função. O gate do servidor fica restrito ao titular. O piloto não autoriza alterar contas, credenciais ou grupos. O roteiro não instala servidor, reinicia serviços, distribui APK, cria build Cloud ou acessa lojas automaticamente.

## Rastreabilidade

| Arquivo | SHA-256 |
|---|---|
| SESSION_REFERENCE.json | d08f039ccf7cda4211e9aa3a04728fe294cca2a077d5779867dd49bb06032b75 |
| CLAIM_deploy.json | 6391125d880618bfd06c342670120049e21b333f07b35f06d6a3d96301eb58c7 |
| CADERNO.md | 790f644d7b53b0f35c028812672e4ddd1634212e96199d02d6813415cb807b61 |
| BASE.json | 560a1e0e689a460327584d00f2cbba5c6dde7f74e7d4e5781ae1a466fb38d338 |
| stage/tools/git_restrito.py | dcc620de54ccfb67ec5963a4842377c7cb698f195d4de4b959413652666236dc |
| tests/RESULTADO.json | 8eec8df42947f23b538d256cca2ddc35cbb01cb2b2b02a790734cf55462be0bf |
| tests/GIT_LOCAL.json | d8ed21726e76388cf876f3696b77ec08a3aa5cd80962dca6744e6aa8c3c96200 |
| validate-release.mjs | ae9c7a9d756a75834eb92fc679f2d3f9a3a9b028769cb93564299ff3f89bee99 |
| ci_post_clone.sh | d3ebb3bd80a4c3f2666eb5ca6f73f0dd2d1b0c7293142cbb7cf693fc46690340 |
| stage/tools/empacotar.py | 78ea655f364b37b842fd72ef1ef89264721135eaf5e253e5b829f2e0f5681c40 |
| stage/tools/android_pilot.py | 2b68f3d057fccaed2e06838004ac6d9153814690440c4f4231010eeb767ecb70 |
| stage/tools/BundleIdentity.java | 6aecc303326d08717aa4b8c20acb9963d486f841ed3d39fda97f189bb1bc4f82 |
| stage/iald-app/ios/App/App.xcodeproj/project.pbxproj | a961db46d089301bc13387c278e143dc19a53f3a713133f13d5c3aa43a6075df |
| stage/iald-app/android/app/build.gradle | dd18c12d316087f9cc3918695e9650bf2a78aeda637547fdaba1fd4a9df775f8 |

HEAD local da branch refs/heads/codex/mobile-release no inventário inicial — afdee001fadfc30a7e4f5f734431a410f3e99798.

[REAL] BASE.json traz os pinos completos dos arquivos de origem, recursos dos clientes, ferramentas e 18 referências históricas. BundleIdentity.java foi copiado byte a byte de android5. O trabalho reutiliza o contrato de prepare_mobile.py, shadow_project.py, build_android.py, build5.py, build_short.py e audit5.py. O novo instalador evita depender de arquivos da produção já atualizados antes de compilar.

[REAL] Ocorrências na preparação. A primeira leitura tratou como duplicados nomes nativos do ZIP que diferem em caixa. A regra final é exata dentro do ZIP e também rejeita colisão por caixa no disco. A leitura inicial do cache encontrou o limite de caminhos Windows. A versão final usa caminhos estendidos na origem. A primeira recusa de um caminho Git estranho ocorreu por exceção de chave. A validação final verifica a lista antes de consultar o índice. Cópias de desenvolvimento em tests/revisions não são executáveis da entrega.

[OPEN] Os testes usam documentos, arquivos ZIP, mensagens de ferramentas de assinatura e repositório sintéticos. Não demonstram assinatura real, funcionamento no aparelho, autorização do titular nem aprovação independente da implantação.

