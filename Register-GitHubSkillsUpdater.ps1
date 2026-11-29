param([switch]$Remove)
$ErrorActionPreference = 'Stop'
$TaskName = 'LocalAI-GitHubSkills-WeeklyUpdate'
if ($Remove) {
    & schtasks.exe /Delete /TN $TaskName /F | Out-Host
    if ($LASTEXITCODE -ne 0) { throw "Could not remove scheduled task (schtasks exit $LASTEXITCODE)." }
    Write-Host "Removed scheduled task: $TaskName"
    exit 0
}
$Updater = Join-Path $PSScriptRoot 'Update-GitHubSkills.ps1'
if (-not (Test-Path -LiteralPath $Updater)) { throw "Missing updater: $Updater" }
$PowerShell = Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
$TaskRun = '"' + $PowerShell + '" -NoProfile -NonInteractive -ExecutionPolicy Bypass -File "' + $Updater + '"'
& schtasks.exe /Create /SC WEEKLY /D SUN /ST 03:00 /TN $TaskName /TR $TaskRun /IT /RL LIMITED /F | Out-Host
if ($LASTEXITCODE -ne 0) { throw "Could not register scheduled task (schtasks exit $LASTEXITCODE)." }
Write-Host "Registered weekly update (Sunday 03:00, current Windows user)."
Write-Host "To remove: .\Register-GitHubSkillsUpdater.ps1 -Remove"
