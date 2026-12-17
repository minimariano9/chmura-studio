# Local check loop (light only): build or render single half-res frames for "shot:frame" pairs, 3 Blender processes at a time.
#   .\blender\prev.ps1 -Film pijanstwo -Pairs 1:40,2:90          (preview stills -> blender/<film>/renders/preview)
#   .\blender\prev.ps1 -Film pijanstwo -Pairs 1:1,2:1 -Probe      (build only, report errors)
param([string]$Film = "pijanstwo", [string[]]$Pairs, [int]$Jobs = 3, [switch]$Probe, [string]$Blender = "E:\blender.exe")
$dir = Join-Path $PSScriptRoot $Film
$script = Join-Path $dir "pij_shots.py"
$logs = Join-Path $dir "renders\logs"; New-Item -ItemType Directory -Force $logs | Out-Null
$running = @()
foreach ($p in $Pairs) {
    $s, $f = $p.Split(":")
    while (($running | Where-Object { -not $_.HasExited }).Count -ge $Jobs) { Start-Sleep -Milliseconds 400 }
    $log = Join-Path $logs "prev_$($s)_$($f).txt"
    $a = @("--background", "--python", "`"$script`"", "--", "--shot", $s, "--frame", $f)
    if ($Probe) { $a += "--probe" }
    $running += Start-Process -FilePath $Blender -ArgumentList $a -RedirectStandardOutput $log -RedirectStandardError "$log.err" -NoNewWindow -PassThru
}
$running | ForEach-Object { $_.WaitForExit() }
foreach ($p in $Pairs) {
    $s, $f = $p.Split(":")
    $log = Join-Path $logs "prev_$($s)_$($f).txt"
    $e = Select-String -Path $log, "$log.err" -Pattern 'Traceback|Error:' -Context 0, 8
    if ($e) { "---- $p"; $e | Select-Object -First 2 | ForEach-Object { $_.Line; $_.Context.PostContext } }
    else { (Select-String -Path $log -Pattern 'PROBE|SHOT_DONE' | Select-Object -First 1).Line }
}
