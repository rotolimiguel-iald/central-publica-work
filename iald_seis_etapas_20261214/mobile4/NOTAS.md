# Piloto IALD 5.0 • tentativa mobile4

[REAL] 314 arquivos idênticos à base de mobile. ORIGEM.json liga a tentativa anterior à nova base. A única mudança funcional na compilação é usar caminhos absolutos canônicos em vez de aliases 8.3 para o cache do projeto, o projeto, a pasta do Gradle, os temporários e o diretório do usuário. O cache original de execução não foi copiado. Os controles de origem, versões, composição, assinatura e auditoria continuam ativos.

[REAL] tests/RESULTADO.json contém os 19 testes sintéticos. tests/CAMINHOS.json registra o ensaio do comando interceptado antes de iniciar processo, o ciclo de um arquivo de lock sintético e as recusas por diretório ausente ou reutilizado. [OPEN] O Windows e o Gradle ainda precisam ser verificados juntos pelo integrador. Sem leitura dos arquivos de release4, acesso a chaves ou compilação nesta etapa.

## Comandos do integrador em PowerShell

Após finalizar os arquivos de release4/stage/app, conferir o plano gerado e seu SHA antes de assinar. Não executar inventario nem reaproveitar o plano ou a pasta b da tentativa anterior.

~~~powershell
$M = 'C:\IALD\Central de Patentes\work\iald_seis_etapas_20261214\mobile4'
$S = Join-Path $M 'stage\tools\empacotar.py'
$Py = 'C:\Python314\python.exe'
& $Py -I -B -X utf8 $S preparar --base 0226d8dd23ee0baeeb6b04079124a64cb35481ad9d2014e9a29c3f23e26d05d7
if ($LASTEXITCODE -ne 0) { throw 'Preparo recusado' }
$Plano = (Get-FileHash -LiteralPath "$M\PLANO.json").Hash.ToLowerInvariant()
Get-Content -LiteralPath "$M\PLANO.json" -Encoding utf8 -Raw
$Plano
~~~

Após revisão do integrador, na mesma sessão, a assinatura ocorre somente em cópia.

~~~powershell
& $Py -I -B -X utf8 $S compilar --plano $Plano --assinar
if ($LASTEXITCODE -ne 0) { throw 'Reconciliar mobile4\b antes de prosseguir' }
& $Py -I -B -X utf8 $S auditar --plano $Plano
if ($LASTEXITCODE -ne 0) { throw 'Auditoria recusada' }
~~~

[REAL] R4.1 corrige o segundo vínculo da validação de caminho para mobile4. Base original e script anterior em CORRECAO.json.
