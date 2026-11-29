#requires -Version 5.1
$ErrorActionPreference = 'Stop'

# Valida o sistema alvo antes de qualquer instalação.
$os = Get-CimInstance Win32_OperatingSystem -ErrorAction Stop
$caption = [string]$os.Caption
$build = [int]$os.BuildNumber
if ($caption -notmatch 'Windows 11') {
    throw "Este instalador foi preparado para Windows 11; sistema detectado: $caption (build $build). Nenhuma instalação foi iniciada."
}

$cpu = (Get-CimInstance Win32_Processor | Select-Object -First 1 -ExpandProperty Name)
$ramGB = [math]::Round($os.TotalVisibleMemorySize / 1MB, 1)
$gpus = (Get-CimInstance Win32_VideoController | ForEach-Object { $_.Name }) -join ', '
Write-Host "Windows: $caption (build $build)"
Write-Host "CPU: $cpu"
Write-Host "RAM utilizável: $ramGB GB"
Write-Host "GPU(s): $gpus"
Write-Host ''

if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    throw 'winget não foi encontrado. Atualize/instale o App Installer da Microsoft e execute novamente.'
}

$existing = Get-Command ollama -ErrorAction SilentlyContinue
if ($existing) {
    Write-Host "Ollama já está instalado em $($existing.Source)."
} else {
    Write-Host 'O próximo passo instalará Ollama pelo catálogo do winget.'
    winget install --id Ollama.Ollama --exact --accept-source-agreements --accept-package-agreements
    if ($LASTEXITCODE -ne 0) { throw "Instalação do Ollama falhou (código $LASTEXITCODE)." }
}

Write-Host ''
Write-Host 'Ollama está pronto. Não baixei um modelo automaticamente: tamanho, velocidade e licença variam.'
Write-Host 'Consulte https://ollama.com/library e escolha um modelo compatível com RAM/GPU e seu uso.'
Write-Host 'Depois, no PowerShell, rode: ollama run NOME_DO_MODELO'
Write-Host 'Para usar fora deste PC, configure autenticação e firewall; não exponha a API à internet.'
