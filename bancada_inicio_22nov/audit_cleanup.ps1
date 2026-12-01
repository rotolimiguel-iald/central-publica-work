$ErrorActionPreference='Stop'
$w='C:\IALD\Central de Patentes\work\bancada_inicio_22nov'
$service=New-Object -ComObject 'Schedule.Service';$service.Connect();$folder=$service.GetFolder('\')
$removed=@()
foreach ($name in @('IALD Bancada Sonda 22nov 40496718','IALD Bancada Fixture 22nov 40496718')) {
    $absent=$false
    try {$null=$folder.GetTask($name)} catch {if ($_.Exception.HResult -eq -2147024894) {$absent=$true} else {throw}}
    if (!$absent) {throw 'Temporary task remains'}
    $removed+=$name
}
$fixture=@(Get-CimInstance Win32_Process -Filter "Name='pythonw.exe'" | Where-Object { $_.CommandLine -like ('*'+$w+'\probe.py*') -or $_.CommandLine -like ('*'+$w+'\fixture_server_40496718.py*') -or $_.CommandLine -like ('*'+$w+'\fixture_launcher.py*') })
if ($fixture.Count) {throw 'Fixture child remains'}
$real=$folder.GetTask('IALD Bancada Um')
$unchanged=$real.Xml -eq [IO.File]::ReadAllText((Join-Path $w 'TASK_ORIGINAL.xml'))
if (!$unchanged) {throw 'Original task changed'}
$result=@{status='PASS';removed_exact_tasks=$removed;fixture_processes_remaining=$fixture.Count;original_task_unchanged=$unchanged;real_runlevel=$real.Definition.Principal.RunLevel;real_last_result=$real.LastTaskResult;physical_logon_tested=$false;time=(Get-Date).ToString('o')}
$result | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $w 'CLEANUP_VERIFIED.json') -Encoding utf8
$result | ConvertTo-Json -Depth 4
