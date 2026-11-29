param(
    [switch]$SkipPreview
)

$ErrorActionPreference = 'Stop'
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$LogRoot = Join-Path $ProjectRoot 'work'
$ApiUrl = 'http://127.0.0.1:8765/health'
$PreviewUrl = 'http://127.0.0.1:8766/health'

New-Item -ItemType Directory -Force -Path $LogRoot | Out-Null

function Test-HttpEndpoint([string]$Url) {
    try {
        Invoke-WebRequest -UseBasicParsing -TimeoutSec 2 -Uri $Url | Out-Null
        return $true
    } catch { return $false }
}

if (-not (Test-HttpEndpoint $ApiUrl)) {
    $PythonCandidates = @(
        (Join-Path $env:USERPROFILE 'AppData\Local\uv\cache\archive-v0\*\Scripts\python.exe'),
        (Join-Path $env:USERPROFILE 'AppData\Local\Programs\Python\Python*\python.exe')
    )
    $Python = $null
    foreach ($Pattern in $PythonCandidates) {
        $Candidate = Get-ChildItem -Path $Pattern -File -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($Candidate) {
            try {
                & $Candidate.FullName -c 'import fastapi, uvicorn, pydantic' 2>$null
                if ($LASTEXITCODE -eq 0) { $Python = $Candidate.FullName; break }
            } catch { }
        }
    }
    if (-not $Python) {
        throw 'Python com FastAPI/Uvicorn não encontrado. Instale-os em ambiente local ou execute: uv run --with fastapi --with uvicorn --with pydantic python -m uvicorn local_agent_api:app --host 127.0.0.1 --port 8765'
    }
    Start-Process -FilePath $Python -ArgumentList @('-m','uvicorn','local_agent_api:app','--host','127.0.0.1','--port','8765') -WorkingDirectory $ProjectRoot -WindowStyle Hidden -RedirectStandardOutput (Join-Path $LogRoot 'local-agent-api.stdout.log') -RedirectStandardError (Join-Path $LogRoot 'local-agent-api.stderr.log')
    # The API warms the small Ollama router model on startup so Open WebUI's
    # native Decisions call can finish within its five-second request window.
    $Deadline = (Get-Date).AddSeconds(45)
    while ((Get-Date) -lt $Deadline -and -not (Test-HttpEndpoint $ApiUrl)) { Start-Sleep -Milliseconds 400 }
    if (-not (Test-HttpEndpoint $ApiUrl)) { throw "A API local não iniciou; consulte $LogRoot\local-agent-api.stderr.log" }
}

if (-not $SkipPreview -and -not (Test-HttpEndpoint $PreviewUrl)) {
    $Python = Get-ChildItem -Path (Join-Path $env:USERPROFILE 'AppData\Local\uv\cache\archive-v0\*\Scripts\python.exe') -File -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $Python) { $Python = Get-Command python.exe -ErrorAction SilentlyContinue }
    if (-not $Python) { throw 'Python não encontrado para iniciar o preview local.' }
    $PythonPath = if ($Python.Source) { $Python.Source } else { $Python.FullName }
    Start-Process -FilePath $PythonPath -ArgumentList @('preview_sites.py','--host','127.0.0.1','--port','8766') -WorkingDirectory $ProjectRoot -WindowStyle Hidden -RedirectStandardOutput (Join-Path $LogRoot 'site-preview.stdout.log') -RedirectStandardError (Join-Path $LogRoot 'site-preview.stderr.log')
    $Deadline = (Get-Date).AddSeconds(15)
    while ((Get-Date) -lt $Deadline -and -not (Test-HttpEndpoint $PreviewUrl)) { Start-Sleep -Milliseconds 300 }
    if (-not (Test-HttpEndpoint $PreviewUrl)) { throw "O preview local não iniciou; consulte $LogRoot\site-preview.stderr.log" }
}

Write-Host 'Ferramentas locais da Open WebUI:' -ForegroundColor Green
Write-Host '  API OpenAPI: http://127.0.0.1:8765'
Write-Host '  Documentação: http://127.0.0.1:8765/docs'
$SkillCount = (Get-ChildItem -Path (Join-Path $ProjectRoot 'github-skills') -Directory | Where-Object { Test-Path (Join-Path $_.FullName 'SKILL.md') }).Count
Write-Host "  Catálogo: $SkillCount skills locais + REPOS-GITHUB-GRATUITOS.md"
Write-Host '  Busca GitHub pública: POST /github/repositories/search'
Write-Host '  Preview de sites: http://127.0.0.1:8766/<slug>/'
Write-Host '  Teste do roteador Jarvis: http://127.0.0.1:8766/roteador-ia/'
