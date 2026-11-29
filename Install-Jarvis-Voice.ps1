$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$Revision = '7d1912925c997866f80a3948d2122926c87a6058'
$ModelDir = Join-Path $ProjectRoot 'tools\jarvis\models\piper'
$WorkDir = Join-Path $ProjectRoot 'work\jarvis-voice-download'
$Assets = @(
    @{
        Name = 'pt_BR-faber-medium.onnx'
        RelativePath = 'pt/pt_BR/faber/medium/pt_BR-faber-medium.onnx'
        Algorithm = 'SHA256'
        Expected = '75e913eb463db0b6ac7ddf68d3e4c9ac19ace36dc3b710a81039b448352b8ffc'
    },
    @{
        Name = 'pt_BR-faber-medium.onnx.json'
        RelativePath = 'pt/pt_BR/faber/medium/pt_BR-faber-medium.onnx.json'
        Algorithm = 'MD5'
        Expected = 'ab7990a354da6eca95f2f259f8f6464a'
    }
)

New-Item -ItemType Directory -Force -Path $ModelDir,$WorkDir | Out-Null
foreach ($Asset in $Assets) {
    $Target = Join-Path $ModelDir $Asset.Name
    if (Test-Path -LiteralPath $Target) {
        $ExistingHash = (Get-FileHash -Algorithm $Asset.Algorithm -LiteralPath $Target).Hash.ToLowerInvariant()
        if ($ExistingHash -ne $Asset.Expected) {
            throw "O arquivo existente $Target não bate com o hash esperado; não foi sobrescrito."
        }
        Write-Host "Já validado: $($Asset.Name)"
        continue
    }

    $Temp = Join-Path $WorkDir ($Asset.Name + '.download')
    $Url = "https://huggingface.co/rhasspy/piper-voices/resolve/$Revision/$($Asset.RelativePath)?download=true"
    Write-Host "Baixando $($Asset.Name) da revisão fixa do projeto Piper Voices..."
    Invoke-WebRequest -Uri $Url -OutFile $Temp -TimeoutSec 300 -MaximumRedirection 10
    $ActualHash = (Get-FileHash -Algorithm $Asset.Algorithm -LiteralPath $Temp).Hash.ToLowerInvariant()
    if ($ActualHash -ne $Asset.Expected) {
        throw "Hash inválido para $($Asset.Name). Esperado $($Asset.Expected); recebido $ActualHash. Arquivo temporário mantido em $Temp."
    }
    Move-Item -LiteralPath $Temp -Destination $Target
    Write-Host "Hash $($Asset.Algorithm) validado: $ActualHash"
}

Write-Host "Voz pt_BR-faber-medium pronta em: $ModelDir" -ForegroundColor Green
