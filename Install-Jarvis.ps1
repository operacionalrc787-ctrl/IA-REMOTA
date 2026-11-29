$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$Version = '2.9.0'
$DownloadUrl = "https://github.com/isair/jarvis/releases/download/v$Version/Jarvis-Windows-x64.zip"
$ExpectedSha256 = '25890487aef5436dba81a6ef5a40cf94f0bd36a0dffe7d7d197b5fe562091e9d'
$DownloadRoot = Join-Path $ProjectRoot 'work\jarvis-download'
$InstallRoot = Join-Path $ProjectRoot "tools\jarvis\$Version"
$Archive = Join-Path $DownloadRoot 'Jarvis-Windows-x64.zip'
$McpRoot = Join-Path $ProjectRoot 'tools\jarvis-mcp'
$McpVenv = Join-Path $McpRoot '.venv'
$McpPython = Join-Path $McpVenv 'Scripts\python.exe'
$ConfigDir = Join-Path $ProjectRoot 'tools\jarvis\config'
$ConfigFile = Join-Path $ConfigDir 'config.json'
$DataDir = Join-Path $ProjectRoot 'data\jarvis'
$Uv = Join-Path $env:USERPROFILE '.local\bin\uv.exe'

New-Item -ItemType Directory -Force -Path $DownloadRoot,$InstallRoot,$McpRoot,$ConfigDir,$DataDir,(Join-Path $ProjectRoot 'work\uv-cache') | Out-Null
$env:UV_CACHE_DIR = Join-Path $ProjectRoot 'work\uv-cache'

if (-not (Get-ChildItem -Path $InstallRoot -Filter 'Jarvis.exe' -File -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1)) {
    if (-not (Test-Path $Archive)) {
        Write-Host "Baixando Jarvis v$Version do release oficial do GitHub..."
        Invoke-WebRequest -Uri $DownloadUrl -OutFile $Archive -TimeoutSec 300
    }
    $ActualSha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $Archive).Hash.ToLowerInvariant()
    if ($ActualSha256 -ne $ExpectedSha256) {
        throw "SHA-256 inesperado para o arquivo do Jarvis. Esperado $ExpectedSha256; recebido $ActualSha256. O ZIP foi mantido em $Archive para inspeção."
    }
    Write-Host "Hash SHA-256 validado: $ActualSha256"
    Expand-Archive -LiteralPath $Archive -DestinationPath $InstallRoot -Force
    if (-not (Get-ChildItem -Path $InstallRoot -Filter 'Jarvis.exe' -File -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1)) {
        throw "Jarvis.exe não foi encontrado após extrair o release em $InstallRoot."
    }
}

if (-not (Test-Path $Uv)) { $UvCommand = Get-Command uv.exe -ErrorAction SilentlyContinue; if ($UvCommand) { $Uv = $UvCommand.Source } }
if (-not (Test-Path $Uv)) { throw 'uv.exe não encontrado. Instale uv pelo instalador oficial e execute novamente.' }

if (-not (Test-Path $McpPython)) {
    & $Uv venv --python 3.12 $McpVenv
    if ($LASTEXITCODE -ne 0) { throw 'Falha ao preparar o ambiente isolado do MCP.' }
}
& $Uv pip install --python $McpPython -r (Join-Path $ProjectRoot 'requirements-jarvis-mcp.txt')
if ($LASTEXITCODE -ne 0) { throw 'Falha ao instalar o SDK MCP oficial no ambiente isolado.' }

if (-not (Test-Path $ConfigFile)) {
    $McpScript = Join-Path $ProjectRoot 'jarvis_project_mcp.py'
    $Config = [ordered]@{
        db_path = (Join-Path $DataDir 'jarvis.db')
        llm_provider = 'ollama'
        llm_base_url = ''
        llm_api_key = ''
        llm_chat_model = 'gemma4:e4b'
        ollama_base_url = 'http://127.0.0.1:11434'
        ollama_chat_model = 'gemma4:e4b'
        ollama_embed_model = 'nomic-embed-text'
        embedding_provider = 'ollama'
        embedding_base_url = 'http://127.0.0.1:11434'
        embedding_api_key = ''
        embedding_model = 'nomic-embed-text'
        llm_thinking_enabled = $false
        fast_model = 'qwen3.5:0.8b'
        tool_selection_strategy = 'llm'
        tool_search_max_calls = 3
        planner_enabled = $false
        planner_timeout_sec = 3.0
        agentic_max_turns = 8
        llm_chat_timeout_sec = 180.0
        llm_tools_timeout_sec = 300.0
        low_power_mode = $false
        whisper_model = 'medium'
        whisper_backend = 'faster-whisper'
        whisper_device = 'auto'
        whisper_compute_type = 'int8'
        wake_word = 'jarvis'
        dictation_enabled = $true
        dictation_hotkey = 'ctrl+cmd'
        dictation_custom_dictionary = @('javis -> Jarvis','jarviz -> Jarvis','ollama -> Ollama','open web ui -> Open WebUI','mcp -> MCP')
        tts_enabled = $true
        tts_engine = 'piper'
        tts_rate = 185
        tts_piper_model_path = (Join-Path $ProjectRoot 'tools\jarvis\models\piper\pt_BR-faber-medium.onnx')
        tts_piper_speaker = 0
        tts_piper_length_scale = 0.85
        web_search_enabled = $true
        wikipedia_fallback_enabled = $true
        brave_search_api_key = ''
        location_enabled = $false
        location_auto_detect = $false
        location_cgnat_resolve_public_ip = $false
        background_tasks_enabled = $true
        document_search_enabled = $false
        document_search_paths = @()
        mcps = @{
            agenda_ia_project = @{
                command = $McpPython
                args = @($McpScript)
                idle_timeout_sec = 300
                timeout_sec = 60
            }
        }
    }
    $Json = $Config | ConvertTo-Json -Depth 8
    [System.IO.File]::WriteAllText($ConfigFile,$Json,(New-Object System.Text.UTF8Encoding($false)))
}

$VoiceInstaller = Join-Path $ProjectRoot 'Install-Jarvis-Voice.ps1'
if (Test-Path -LiteralPath $VoiceInstaller) { & $VoiceInstaller }

$JarvisExe = Get-ChildItem -Path $InstallRoot -Filter 'Jarvis.exe' -File -Recurse | Select-Object -First 1
$Signature = Get-AuthenticodeSignature -LiteralPath $JarvisExe.FullName
Write-Host "Jarvis instalado em: $($JarvisExe.FullName)" -ForegroundColor Green
Write-Host "Assinatura Authenticode do executável: $($Signature.Status)"
Write-Host "Configuração: $ConfigFile"
Write-Host "MCP local: $McpPython -> $ProjectRoot\jarvis_project_mcp.py"
Write-Host "Para iniciar, execute: .\Start-Jarvis.ps1"
