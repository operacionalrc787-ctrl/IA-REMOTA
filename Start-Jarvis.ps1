$ErrorActionPreference = 'Stop'
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$UserJarvisRoot = Join-Path $env:LOCALAPPDATA 'Programs\Jarvis-Holographic'
$ProjectJarvisRoot = Join-Path $ProjectRoot 'tools\jarvis\2.9.0-cyan-hud'
$VersionRoot = Join-Path $ProjectRoot 'tools\jarvis\2.9.0'
$ProjectConfigFile = Join-Path $ProjectRoot 'tools\jarvis\config\config.json'
$UserConfigFile = Join-Path $env:USERPROFILE '.config\jarvis\config.json'
$ConfigFile = $ProjectConfigFile
if (Test-Path -LiteralPath $UserConfigFile) {
    try {
        $UserConfig = Get-Content -LiteralPath $UserConfigFile -Raw | ConvertFrom-Json
        if ($UserConfig.mcps.agenda_ia_project) { $ConfigFile = $UserConfigFile }
    } catch { throw "O perfil pessoal do Jarvis não é JSON válido: $UserConfigFile. Corrija-o ou restaure o backup antes de iniciar." }
}
$UserJarvisExe = Join-Path $UserJarvisRoot 'Jarvis.exe'
$ProjectJarvisExe = Join-Path $ProjectJarvisRoot 'Jarvis.exe'
if (Test-Path -LiteralPath $UserJarvisExe -PathType Leaf) {
    $JarvisExe = Get-Item -LiteralPath $UserJarvisExe
} elseif (Test-Path -LiteralPath $ProjectJarvisExe -PathType Leaf) {
    $JarvisExe = Get-Item -LiteralPath $ProjectJarvisExe
} else {
    $JarvisExe = Get-ChildItem -Path $VersionRoot -Filter 'Jarvis.exe' -File -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
}
if (-not $JarvisExe) {
    $ProgramFilesJarvis = Join-Path $env:ProgramFiles 'Jarvis'
    $JarvisExe = Get-ChildItem -Path $ProgramFilesJarvis -Filter 'Jarvis.exe' -File -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
}
if (-not $JarvisExe) { throw "Jarvis não encontrado em AppData\Local\Programs\Jarvis-Holographic, tools\jarvis\2.9.0-cyan-hud, tools\jarvis\2.9.0 nem em $env:ProgramFiles\Jarvis. Execute .\Install-Jarvis.ps1 ou instale pelo fornecedor oficial." }
if (-not (Test-Path $ConfigFile)) { throw "Configuração não encontrada. Execute .\Install-Jarvis.ps1 primeiro." }
$Config = Get-Content -LiteralPath $ConfigFile -Raw | ConvertFrom-Json
$Mcp = $Config.mcps.agenda_ia_project
if (-not $Mcp) { throw "O servidor MCP agenda_ia_project não está definido em $ConfigFile." }
if (-not (Test-Path -LiteralPath $Mcp.command)) { throw "Python do MCP não encontrado: $($Mcp.command). Execute .\Install-Jarvis.ps1 para preparar o ambiente." }
if (-not (Test-Path -LiteralPath $Mcp.args[0])) { throw "Servidor MCP do projeto não encontrado: $($Mcp.args[0])." }
if (Get-Process -Name Jarvis -ErrorAction SilentlyContinue) {
    throw 'Jarvis já está aberto com outro perfil. Feche a instância atual e execute novamente este script para carregar a configuração do projeto (Qwen 4B + MCP).'
}
$env:JARVIS_CONFIG_PATH = $ConfigFile
Start-Process -FilePath $JarvisExe.FullName -WorkingDirectory $JarvisExe.DirectoryName
Write-Host "Jarvis iniciado: $($JarvisExe.FullName)" -ForegroundColor Green
Write-Host "Perfil carregado: $ConfigFile" -ForegroundColor Green
Write-Host "Modelo de conversa: $($Config.ollama_chat_model); MCP: agenda_ia_project" -ForegroundColor Green
