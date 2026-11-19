param([string]$JobFile, [switch]$TraceInputs)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$synthType = [Windows.Media.SpeechSynthesis.SpeechSynthesizer,Windows.Media.SpeechSynthesis,ContentType=WindowsRuntime]
$streamType = [Windows.Media.SpeechSynthesis.SpeechSynthesisStream,Windows.Media.SpeechSynthesis,ContentType=WindowsRuntime]
$asTask = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.IsGenericMethod -and $_.GetGenericArguments().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation' + [char]96 + '1'
} | Select-Object -First 1
$voices = $synthType::AllVoices
if (-not $JobFile) {
    foreach ($v in $voices) { Write-Output ("{0} | {1}" -f $v.Language,$v.DisplayName) }
    Write-Output ("AllVoices count: " + $voices.Count)
    return
}
$jobs = Get-Content -Encoding UTF8 -Raw -LiteralPath $JobFile | ConvertFrom-Json
$synth = New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer
foreach ($entry in $jobs) {
    $voice = @(foreach ($v in $voices) { if ($v.DisplayName -eq $entry.voice) { $v } })
    if ($voice.Count -ne 1) { throw "Missing local voice: $($entry.voice)" }
    $synth.Voice = $voice[0]
    $synth.Options.SpeakingRate = $entry.rate
    [string]$spokenText = $entry.text
    $task = $asTask.MakeGenericMethod($streamType).Invoke($null,@($synth.SynthesizeTextToStreamAsync($spokenText)))
    $speech = $task.GetAwaiter().GetResult()
    $stream = [System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($speech)
    $file = [IO.File]::Create($entry.file)
    try { $stream.CopyTo($file) } finally { $file.Dispose(); $stream.Dispose() }
    if ($TraceInputs) {
        $encodedText = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($spokenText))
        $digest = (Get-FileHash -Algorithm SHA256 -LiteralPath $entry.file).Hash.ToLowerInvariant()
        Write-Output ([string]::Join('|', @('WINRT', [IO.Path]::GetFileName($entry.file), $synth.Voice.DisplayName, $encodedText, $digest)))
    }
}
$synth.Dispose()
