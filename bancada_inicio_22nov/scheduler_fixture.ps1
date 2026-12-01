param([ValidateSet('create','run','observe','cleanup')]$Mode='observe')
$ErrorActionPreference='Stop'
$w='C:\IALD\Central de Patentes\work\bancada_inicio_22nov'
$name='IALD Bancada Fixture 22nov 40496718'
$service=New-Object -ComObject 'Schedule.Service';$service.Connect();$folder=$service.GetFolder('\')
$real=$folder.GetTask('IALD Bancada Um')
$expected='-I -B -X utf8 "'+$w+'\fixture_launcher.py"'
if ($Mode -eq 'create') {
    $found=$null
    try {$found=$folder.GetTask($name)} catch {if ($_.Exception.HResult -ne -2147024894) {throw}}
    if ($found) {throw 'Fixture task already exists'}
    [xml]$xml=$real.Xml
    if ($real.Definition.Principal.RunLevel -ne 0) {throw 'Wrong RunLevel'}
    $xml.Task.Triggers.RemoveAll();$xml.Task.RegistrationInfo.URI='\'+$name
    $xml.Task.Actions.Exec.Arguments=$expected
    $xml.Task.Actions.Exec.WorkingDirectory=$w
    $null=$folder.RegisterTask($name,$xml.OuterXml,2,$null,$null,3,$null)
    $task=$folder.GetTask($name)
    [IO.File]::WriteAllText((Join-Path $w 'TASK_FIXTURE.xml'),$task.Xml,[Text.Encoding]::UTF8)
    @{task=$name;runlevel=$task.Definition.Principal.RunLevel;principal=$task.Definition.Principal.UserId;settings_preserved=($task.Definition.Settings.XmlText -eq $real.Definition.Settings.XmlText)} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $w 'FIXTURE_REGISTERED.json') -Encoding utf8
    Get-Content -LiteralPath (Join-Path $w 'FIXTURE_REGISTERED.json')
} else {
    $task=$folder.GetTask($name)
    if ($task.Definition.Actions.Item(1).Arguments -ne $expected -or $task.Definition.Principal.RunLevel -ne 0) {throw 'Fixture identity changed'}
    if ($Mode -eq 'run') {
        if ($task.State -eq 4) {throw 'Already running'}
        $run=$task.Run($null);@{task=$name;instance=$run.InstanceGuid} | ConvertTo-Json
    } elseif ($Mode -eq 'observe') {
        @{task=$name;state=$task.State;lastResult=$task.LastTaskResult;lastRun=$task.LastRunTime.ToString('o');observed=(Get-Date).ToString('o')} | ConvertTo-Json
    } else {
        if ($task.State -eq 4) {throw 'Task still running'}
        [IO.File]::WriteAllText((Join-Path $w 'fixture\estado\STOP_40496718'),'stop')
        $folder.DeleteTask($name,0)
        $gone=$false
        try {$null=$folder.GetTask($name)} catch {if ($_.Exception.HResult -eq -2147024894) {$gone=$true} else {throw}}
        if (!$gone) {throw 'Fixture task still registered'}
        @{task=$name;removed=$gone;real_task_xml_unchanged=($real.Xml -eq [IO.File]::ReadAllText((Join-Path $w 'TASK_ORIGINAL.xml')));time=(Get-Date).ToString('o')} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $w 'FIXTURE_CLEANUP.json') -Encoding utf8
        Get-Content -LiteralPath (Join-Path $w 'FIXTURE_CLEANUP.json')
    }
}
