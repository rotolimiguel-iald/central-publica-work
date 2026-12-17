# β Órbita dourada • IALD 5.0 • m6

[REAL] A referência compartilhada retornou a revisão 29 em modo project. A tarefa deploy estava em andamento. O integrador controla a revisão distinta, o preflight e as transições. A origem é m5, iOS 51 e Android 46, commit f5bc97eb35edcd9d130b9208ddd5f4cc61b18005. As ligações entre plano, compilação, auditoria, commit, push e publicação anterior foram verificadas pelos recibos. Não houve acesso à pasta de downloads nem a lojas para esta entrega.

| Evidência | SHA-256 |
|---|---|
| G/beta/iald.css | d2a3181415fc952406f8ed8f97ff93cd3d7fb39d7f2740791289e8b34d1067fd |
| [BASE.json](BASE.json) | 0eb920367628892d8ac40788d093f0fb7b396d5425350b98f8d3d41a8a363bb1 |
| [PLANO.json](PLANO.json) | 0113aed2b1c716ffaee37f20aab8b55bc416f17b5f8762614d3b62c03b00c76e |
| [Verificação do delta](DELTA.json) | 7ac8e272033fd3ba8e4fb8c51f788fbcf5dde64e8bef7ccae31f978800a4c0e7 |
| [Build](b/BUILD.json) | 2d45d60ba6bdf71d95569fe433793307708c76aa963209cd12e0ba0f37613eab |
| [Auditoria](AUDIT.json) | cf8dfe5d9475ee4296163fd5c9ddc24ec9b0171aabc6ee9ff25d0e5d684a3699 |
| [APK 5.0 (47)](b/c/android/app/build/outputs/apk/release/app-release.apk) | d7ded73feb2cbd413afdec42943d83ec2910f6e421749436117fd38a9479f19a |
| [AAB 5.0 (47)](b/c/android/app/build/outputs/bundle/release/app-release.aab) | 6216eb03bd129a9a93517071a73a50bb88633c83c6f5c345403bac0425e19405 |

[REAL] Os 317 arquivos da base incluem 175 entradas nativas. Dos 142 arquivos do estágio de cliente, somente cinco mudaram. Os três CSS têm os mesmos 98138 bytes da fonte. Os demais arquivos mudados são project.pbxproj (51 → 52 nas duas configurações) e build.gradle (46 → 47). O plano não instala a web. O CSS web é responsabilidade separada do integrador. Não incluir stage/tools, baseline, b ou registros no cliente ou no Git.

O script cliente reaproveita os caminhos absolutos da m5, os 11.075 arquivos de cache verificados da execução anterior e o Gradle isolado da 46 com o único incremento de código. Os dois pacotes foram comparados aos da m5. A autoridade da assinatura continua com o mecanismo local. A auditoria mede a identidade de pacote, versão, certificado, os 49 recursos esperados e as entradas nativas. Os perfis dexopt têm tratamento separado. Os seis controles negativos estão em DELTA.json. Eles cobrem entrada vazia, JS adicional, CSS sem mudança, caminho Git extra e tentativas de incrementar as versões já preparadas.

## Integração depois da revisão independente

Não repetir a compilação. Guardar o arquivo G/beta/iald.css e as entradas da m5 inalterados até terminar. Os comandos a seguir são do integrador e não foram executados nesta entrega. Executá-los no mesmo PowerShell, após conferir se a numeração continua disponível. A aplicação depende de destinos ainda na base 51/46 com índice vazio e HEAD conferido.

~~~powershell
$ErrorActionPreference = 'Stop'
$G = 'C:\IALD\Central de Patentes\work\iald_seis_etapas_20261214'
$M = Join-Path $G 'm6'
$B = 'C:\IALD\projetos_pyhton\IALD\iald-app'
$Py = 'C:\Python314\python.exe'
$Cli = Join-Path $M 'stage\tools\empacotar.py'
$GitCli = Join-Path $M 'stage\tools\git_restrito.py'
$Plano = '0113aed2b1c716ffaee37f20aab8b55bc416f17b5f8762614d3b62c03b00c76e'
function Invoke-OrbitaPython {
    & $Py -I -B -X utf8 @args
    if ($LASTEXITCODE -ne 0) { throw 'Etapa recusada' }
}
function Invoke-OrbitaGit {
    & git -C $B @args
    if ($LASTEXITCODE -ne 0) { throw 'Git recusou a operação' }
}
if ((Get-FileHash -LiteralPath "$M\PLANO.json").Hash -ne $Plano) {throw 'Plano mudou'}
if ((Get-FileHash -LiteralPath "$M\BASE.json").Hash -ne '0eb920367628892d8ac40788d093f0fb7b396d5425350b98f8d3d41a8a363bb1') {throw 'Base mudou'}
if ((Get-FileHash -LiteralPath "$M\AUDIT.json").Hash -ne 'cf8dfe5d9475ee4296163fd5c9ddc24ec9b0171aabc6ee9ff25d0e5d684a3699') {throw 'Auditoria alterada'}
if ((Get-FileHash -LiteralPath "$G\beta\iald.css").Hash -ne 'd2a3181415fc952406f8ed8f97ff93cd3d7fb39d7f2740791289e8b34d1067fd') {throw 'CSS alterado'}
$Inventory = Get-Content -LiteralPath "$M\BASE.json" -Encoding utf8 -Raw | ConvertFrom-Json
foreach ($pin in $Inventory.tools.PSObject.Properties) {
    if ((Get-FileHash -LiteralPath (Join-Path "$M\stage\tools" $pin.Name)).Hash -ne $pin.Value) { throw 'Ferramenta divergente' }
}
Invoke-OrbitaPython $Cli aplicar --plano $Plano --confirmar APLICAR
Invoke-OrbitaPython $Cli conferir --plano $Plano
& node "$B\scripts\validate-release.mjs"
if ($LASTEXITCODE -ne 0) { throw 'Validação do cliente recusada' }
~~~

Cada gravação usa a cópia anterior e verifica o estado antes e depois. Se necessário antes de indexar, reverter com o comando abaixo. Se o processo for interrompido, conferir transactions antes de nova ação.

~~~powershell
Invoke-OrbitaPython $Cli reverter --plano $Plano --confirmar REVERTER
~~~

## Git privado restrito

Só prosseguir com autorização para rede e publicação. A lista é fixa em android/app/build.gradle, ios/App/App.xcodeproj/project.pbxproj, ios/App/App/public/iald.css e www/iald.css. O CSS Android gerado é aplicado localmente e permanece fora do Git. O helper usa blobs sem filtros para preservar os bytes e confere o índice inteiro. O auxiliar de conferência remota da linhagem m5 valida privacidade, repositório e branch. Em qualquer incerteza de push, reconciliar antes de repetir.

~~~powershell
$Helper = 'C:\IALD\Central de Patentes\work\app_pensar_fixo_20261127\mobile'
$Remote = 'import sys; sys.path.insert(0,sys.argv[1]); import private_git; print(private_git.remote_tip())'
$Anterior = Invoke-OrbitaPython -c $Remote $Helper
if ($Anterior -cne 'f5bc97eb35edcd9d130b9208ddd5f4cc61b18005') { throw 'Ponta privada divergente' }
Invoke-OrbitaPython $GitCli indexar --plano $Plano
Invoke-OrbitaPython $GitCli indice --plano $Plano
Invoke-OrbitaGit diff --cached --no-ext-diff --no-textconv --name-only
Invoke-OrbitaGit commit -m 'IALD 5.0 | β Órbita dourada | iOS 52 e Android 47'
Invoke-OrbitaPython $GitCli commit --plano $Plano
$Novo = Invoke-OrbitaGit rev-parse HEAD
if ((Invoke-OrbitaPython -c $Remote $Helper) -cne $Anterior) { throw 'Ponta alterada antes do push' }
Invoke-OrbitaGit push origin "$($Novo):refs/heads/codex/mobile-release"
if ((Invoke-OrbitaPython -c $Remote $Helper) -cne $Novo) { throw 'Reconciliar o push' }
~~~

[OPEN] Validação visual, instalação, publicação do APK, distribuição nas lojas e conferência dos grupos de teste dependem do integrador. Este registro não atesta instalação ou disponibilidade em aparelhos.