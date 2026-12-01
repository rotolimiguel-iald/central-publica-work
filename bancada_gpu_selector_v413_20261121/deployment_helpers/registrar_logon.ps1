# Register only after the reviewed launcher is installed in the Bancada production directory.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidatePattern('^[0-9a-fA-F]{64}$')][string]$LauncherSha256,
    [ValidatePattern('^[0-9a-f]{32}$')][string]$ResumeAttempt
)
$ErrorActionPreference = 'Stop'
$root = 'C:\IALD\Bancada_Um'
$launcher = Join-Path $root 'ferramentas\iniciar_persistente.py'
$pythonw = 'C:\Python314\pythonw.exe'
$name = 'IALD Bancada Um'
$account = [Security.Principal.WindowsIdentity]::GetCurrent()
$expectedSid = ([Security.Principal.NTAccount]::new($env:COMPUTERNAME,'rotol')).Translate([Security.Principal.SecurityIdentifier]).Value
if ($account.User.Value -ne $expectedSid) { throw 'Run as local rotol' }
if (!(Test-Path -LiteralPath $pythonw -PathType Leaf) -or
    (Get-FileHash -LiteralPath $launcher -Algorithm SHA256).Hash -ine $LauncherSha256) {
    throw 'Interpreter missing or installed launcher differs from reviewed bytes'
}
$service = New-Object -ComObject 'Schedule.Service'
$service.Connect()
$folder = $service.GetFolder('\')
$definition = $service.NewTask(0)
$definition.RegistrationInfo.Description = 'Inicia a Bancada Um no logon de rotol com verificação de instância.'
$definition.Principal.UserId = $expectedSid
$definition.Principal.Id = 'Author'
$definition.Principal.LogonType = 3  # TASK_LOGON_INTERACTIVE_TOKEN
$definition.Principal.RunLevel = 0   # TASK_RUNLEVEL_LUA
$definition.Settings.MultipleInstances = 2  # TASK_INSTANCES_IGNORE_NEW
$definition.Settings.StartWhenAvailable = $true
$definition.Settings.DisallowStartIfOnBatteries = $false
$definition.Settings.StopIfGoingOnBatteries = $false
$definition.Settings.ExecutionTimeLimit = 'PT10M'
$trigger = $definition.Triggers.Create(9)  # TASK_TRIGGER_LOGON
$trigger.UserId = $expectedSid
$definition.Actions.Context = 'Author'
$action = $definition.Actions.Create(0)    # TASK_ACTION_EXEC
$action.Path = $pythonw
$action.WorkingDirectory = $root
$action.Arguments = '-I -B -X utf8 "' + $launcher + '"'

function Save-ExistingDefinition([string]$Xml) {
    $evidenceDir = Join-Path $PSScriptRoot 'scheduler_receipts'
    [IO.Directory]::CreateDirectory($evidenceDir) | Out-Null
    $bytes = [Text.Encoding]::Unicode.GetPreamble() + [Text.Encoding]::Unicode.GetBytes($Xml)
    $hasher = [Security.Cryptography.SHA256]::Create()
    try { $hash = [BitConverter]::ToString($hasher.ComputeHash([byte[]]$bytes)).Replace('-','') }
    finally { $hasher.Dispose() }
    $dest = Join-Path $evidenceDir ("existing_$hash.xml")
    if (Test-Path -LiteralPath $dest) {
        if ((Get-FileHash -LiteralPath $dest).Hash -ne $hash) { throw 'Previous XML receipt differs' }
        return
    }
    $tmp = Join-Path $evidenceDir ([guid]::NewGuid().ToString() + '.tmp')
    try {
        [IO.File]::WriteAllBytes($tmp, [byte[]]$bytes)
        if ((Get-FileHash -LiteralPath $tmp).Hash -ne $hash) { throw 'Failed XML receipt' }
        [IO.File]::Move($tmp,$dest)
    } finally { if (Test-Path -LiteralPath $tmp) { Remove-Item -LiteralPath $tmp } }
}

function CanonicalDefinition([string]$Xml) {
    $normalized = $service.NewTask(0)
    $normalized.XmlText = $Xml
    $doc = [xml]$normalized.XmlText
    # Registration time and the URI assigned by the root folder are bookkeeping.
    foreach ($node in @($doc.SelectNodes("/*[local-name()='Task']/*[local-name()='RegistrationInfo']/*[local-name()='Date' or local-name()='URI']"))) {
        $null = $node.ParentNode.RemoveChild($node)
    }
    # Task Scheduler can materialize the same account as a SID or as MACHINE\user.
    foreach ($node in @($doc.SelectNodes("//*[local-name()='UserId']"))) {
        if ($node.InnerText -notmatch '^S-\d+-') {
            $node.InnerText = ([Security.Principal.NTAccount]::new($node.InnerText)).Translate([Security.Principal.SecurityIdentifier]).Value
        }
    }
    return $doc.DocumentElement.OuterXml
}

function Save-RegistrationStep([string]$Attempt, [string]$Step) {
    $dir = Join-Path $PSScriptRoot 'scheduler_receipts'
    [IO.Directory]::CreateDirectory($dir) | Out-Null
    $dest = Join-Path $dir ("{0}_{1}.json" -f $Attempt,$Step)
    $data = [ordered]@{attempt=$Attempt; state=$Step; task=$name; sid=$expectedSid;
        launcher_sha256=$LauncherSha256; utc=[datetime]::UtcNow.ToString('o')}
    $bytes = [Text.Encoding]::UTF8.GetBytes(($data | ConvertTo-Json -Compress))
    $tmp = Join-Path $dir ([guid]::NewGuid().ToString() + '.tmp')
    try {
        $stream = [IO.File]::Open($tmp,'CreateNew','Write','None')
        try { $stream.Write($bytes,0,$bytes.Length); $stream.Flush($true) } finally { $stream.Dispose() }
        [IO.File]::Move($tmp,$dest)
    } finally { if (Test-Path -LiteralPath $tmp) { Remove-Item -LiteralPath $tmp } }
}

function Assert-EffectiveTask($Task, $Definition, [bool]$Enabled) {
    if ($null -eq $Task -or $Task.Path -ine ('\' + $name) -or
        $Task.Enabled -ne $Enabled -or
        (CanonicalDefinition $Task.Xml) -cne (CanonicalDefinition $Definition.XmlText)) {
        if ($null -ne $Task) { Save-ExistingDefinition $Task.Xml }
        throw 'Effective task identity, enabled state or definition differs'
    }
}

function Assert-RegistrationStep([string]$Attempt, [string]$Step) {
    $file = Join-Path $PSScriptRoot ("scheduler_receipts\{0}_{1}.json" -f $Attempt,$Step)
    $row = Get-Content -Raw -Encoding UTF8 -LiteralPath $file | ConvertFrom-Json
    if ($row.attempt -cne $Attempt -or $row.state -cne $Step -or
        $row.task -cne $name -or $row.sid -cne $expectedSid -or
        $row.launcher_sha256 -ine $LauncherSha256) { throw 'Registration receipt differs' }
}

function Enable-VerifiedTask([string]$Attempt) {
    $definition.Settings.Enabled = $false
    Assert-EffectiveTask ($folder.GetTask($name)) $definition $false
    # Exclusive publication also prevents two resumers from claiming the same enable.
    Save-RegistrationStep $Attempt 'ENABLE_INTENT'
    try {
        $own = $folder.GetTask($name)
        Assert-EffectiveTask $own $definition $false
        if ((Get-FileHash -LiteralPath $launcher -Algorithm SHA256).Hash -ine $LauncherSha256) {
            throw 'Installed launcher changed before enable'
        }
        $own.Enabled = $true
        $definition.Settings.Enabled = $true
        Assert-EffectiveTask ($folder.GetTask($name)) $definition $true
        Save-RegistrationStep $Attempt 'ENABLED_VERIFIED'
    } catch {
        Save-RegistrationStep $Attempt 'ENABLE_REQUIRES_RECONCILIATION'
        throw
    }
}

function Register-VerifiedTask {
    $attempt = [guid]::NewGuid().ToString('N')
    $definition.RegistrationInfo.Source = 'IALD.BancadaUm/' + $attempt
    $definition.Settings.Enabled = $false
    Save-RegistrationStep $attempt 'CREATE_DISABLED_INTENT'
    try {
        # TASK_CREATE | TASK_DISABLE. Creation never replaces a competing registration.
        $created = $folder.RegisterTaskDefinition($name,$definition,10,$expectedSid,$null,3,$null)
        Assert-EffectiveTask $created $definition $false
    } catch {
        # An unreadable or replaced task is left for reconciliation by its
        # recorded registration attempt. No blind disable, delete, or retry.
        Save-RegistrationStep $attempt 'CREATE_REQUIRES_RECONCILIATION'
        throw
    }
    Enable-VerifiedTask $attempt
}

# The root enumeration includes hidden tasks. A collision with another launcher
# in a different folder is refused; a registration never replaces an existing task.
$existing = @($folder.GetTasks(1) | Where-Object Name -eq $name)
if ($existing.Count) { Save-ExistingDefinition $existing[0].Xml }
$otherLaunchers = @(Get-ScheduledTask -ErrorAction Stop | Where-Object {
    if ($_.TaskPath -eq '\' -and $_.TaskName -eq $name) { return $false }
    foreach ($entry in $_.Actions) {
        if (($entry.Execute + ' ' + $entry.Arguments) -match '(?i)um_bancada\.py|abrir_bancada\.pyw|iniciar_persistente\.py|religar_pos_reinicio_v413\.py') { return $true }
    }
    return $false
})
if ($otherLaunchers.Count) { throw 'Another Bancada launch task exists; reconcile before registration' }

if ($ResumeAttempt -and !$existing.Count) { throw 'Task to resume is absent' }
if ($existing.Count) {
    $source = $existing[0].Definition.RegistrationInfo.Source
    if ($ResumeAttempt -and $source -cne ('IALD.BancadaUm/' + $ResumeAttempt)) { throw 'Attempt identity differs' }
    if ($source -cmatch '^IALD\.BancadaUm/([0-9a-f]{32})$') {
        Assert-RegistrationStep $Matches[1] 'CREATE_DISABLED_INTENT'
        $definition.RegistrationInfo.Source = $source
    }
    if ($ResumeAttempt) {
        $prefix = Join-Path $PSScriptRoot ("scheduler_receipts\" + $ResumeAttempt + '_')
        if (Test-Path -LiteralPath ($prefix + 'CREATE_REQUIRES_RECONCILIATION.json')) {
            Assert-RegistrationStep $ResumeAttempt 'CREATE_REQUIRES_RECONCILIATION'
        }
        if (!$existing[0].Enabled) {
            foreach ($step in @('ENABLE_INTENT','ENABLE_REQUIRES_RECONCILIATION','ENABLED_VERIFIED')) {
                if (Test-Path -LiteralPath ($prefix + $step + '.json')) { throw 'Prior enable needs reconciliation' }
            }
            Enable-VerifiedTask $ResumeAttempt
            Write-Output 'RESUMED_AT_LOGON'
            return
        }
        Assert-RegistrationStep $ResumeAttempt 'ENABLE_INTENT'
        Assert-EffectiveTask ($folder.GetTask($name)) $definition $true
        if (Test-Path -LiteralPath ($prefix + 'ENABLED_VERIFIED.json')) {
            Assert-RegistrationStep $ResumeAttempt 'ENABLED_VERIFIED'
        } else { Save-RegistrationStep $ResumeAttempt 'ENABLED_VERIFIED' }
    }
    Assert-EffectiveTask $existing[0] $definition $true
    Write-Output 'EXISTING_EQUIVALENT'
    return
}
Register-VerifiedTask
Write-Output 'REGISTERED_AT_LOGON'
