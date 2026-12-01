param([ValidateSet('start','observe','cleanup')]$Mode='start')
$ErrorActionPreference='Stop'
$w='C:\IALD\Central de Patentes\work\bancada_inicio_22nov'
$name='IALD Bancada Sonda 22nov 40496718'
$service=New-Object -ComObject 'Schedule.Service'
$service.Connect()
$folder=$service.GetFolder('\')
$real=$folder.GetTask('IALD Bancada Um')
$raw=$real.Xml
if ($Mode -eq 'start') {
    $found=$null
    try {$found=$folder.GetTask($name)} catch {if ($_.Exception.HResult -ne -2147024894) {throw}}
    if ($found) {throw 'Probe task already exists; do not replace'}
    [IO.File]::WriteAllText((Join-Path $w 'TASK_ORIGINAL.xml'),$raw,[Text.Encoding]::UTF8)
    [xml]$xml=$raw
    if ($real.Definition.Principal.RunLevel -ne 0) {throw 'Unexpected real RunLevel'}
    $xml.Task.Triggers.RemoveAll()
    $xml.Task.RegistrationInfo.URI='\'+$name
    $xml.Task.Actions.Exec.Command='C:\Python314\pythonw.exe'
    $xml.Task.Actions.Exec.Arguments='-I -B -X utf8 "'+$w+'\probe.py"'
    $xml.Task.Actions.Exec.WorkingDirectory=$w
    [IO.File]::WriteAllText((Join-Path $w 'TASK_PROBE.xml'),$xml.OuterXml,[Text.Encoding]::UTF8)
    $null=$folder.RegisterTask($name,$xml.OuterXml,2,$null,$null,3,$null)
    $task=$folder.GetTask($name)
    $run=$task.Run($null)
    @{task=$name;instance=$run.InstanceGuid;principal=$xml.Task.Principals.Principal.UserId;runlevel=$task.Definition.Principal.RunLevel;created=(Get-Date).ToString('o')} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $w 'PROBE_REGISTERED.json') -Encoding utf8
    @{task=$name;state=$task.State;instance=$run.InstanceGuid} | ConvertTo-Json
} elseif ($Mode -eq 'observe') {
    $task=$folder.GetTask($name)
    @{task=$name;state=$task.State;lastResult=$task.LastTaskResult;lastRun=$task.LastRunTime.ToString('o');observed=(Get-Date).ToString('o')} | ConvertTo-Json
    if (Test-Path -LiteralPath (Join-Path $w 'PROBE_PARENT.json')) {Get-Content -LiteralPath (Join-Path $w 'PROBE_PARENT.json')}
    if (Test-Path -LiteralPath (Join-Path $w 'PROBE_CHILD_inherit.json')) {Get-Content -LiteralPath (Join-Path $w 'PROBE_CHILD_inherit.json')}
} else {
    $task=$folder.GetTask($name)
    [xml]$xml=$task.Xml
    if ($xml.Task.Actions.Exec.Arguments -ne ('-I -B -X utf8 "'+$w+'\probe.py"')) {throw 'Probe identity changed'}
    [IO.File]::WriteAllText((Join-Path $w 'PROBE_STOP'),'stop')
    $folder.DeleteTask($name,0)
    $gone=$false
    try {$null=$folder.GetTask($name)} catch {if ($_.Exception.HResult -eq -2147024894) {$gone=$true} else {throw}}
    if (!$gone) {throw 'Probe still registered'}
    @{task=$name;removed=$gone;original_xml_unchanged=($real.Xml -eq [IO.File]::ReadAllText((Join-Path $w 'TASK_ORIGINAL.xml')));time=(Get-Date).ToString('o')} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $w 'PROBE_CLEANUP.json') -Encoding utf8
    Get-Content -LiteralPath (Join-Path $w 'PROBE_CLEANUP.json')
}
