# Synchronize upstream SKILL.md snapshots for review. Do not execute downloaded instructions.
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsRoot = Join-Path $ProjectRoot 'github-skills'
$LocalSkillCount = (Get-ChildItem -LiteralPath $SkillsRoot -Directory | Measure-Object).Count
$SnapshotRoot = Join-Path $ProjectRoot 'github-skills-upstream'
$ManifestPath = Join-Path $SnapshotRoot 'manifest.json'
$ReportPath = Join-Path $SnapshotRoot 'latest-update.md'
New-Item -ItemType Directory -Force -Path $SnapshotRoot | Out-Null

$Targets = @(
'obra/superpowers|brainstorming','obra/superpowers|writing-plans','obra/superpowers|test-driven-development','obra/superpowers|systematic-debugging','obra/superpowers|verification-before-completion',
'addyosmani/agent-skills|api-and-interface-design','addyosmani/agent-skills|browser-testing-with-devtools','addyosmani/agent-skills|ci-cd-and-automation','addyosmani/agent-skills|code-review-and-quality','addyosmani/agent-skills|code-simplification','addyosmani/agent-skills|constraint-driven-development','addyosmani/agent-skills|context-engineering','addyosmani/agent-skills|debugging-and-error-recovery','addyosmani/agent-skills|deprecation-and-migration','addyosmani/agent-skills|documentation-and-adrs','addyosmani/agent-skills|doubt-driven-development','addyosmani/agent-skills|frontend-ui-engineering','addyosmani/agent-skills|git-workflow-and-versioning','addyosmani/agent-skills|incremental-implementation','addyosmani/agent-skills|observability-and-instrumentation','addyosmani/agent-skills|performance-optimization','addyosmani/agent-skills|planning-and-task-breakdown','addyosmani/agent-skills|security-and-hardening','addyosmani/agent-skills|source-driven-development','addyosmani/agent-skills|spec-driven-development',
'vercel-labs/agent-skills|composition-patterns','vercel-labs/agent-skills|react-best-practices','vercel-labs/agent-skills|web-design-guidelines','vercel-labs/agent-skills|writing-guidelines','vercel-labs/agent-skills|react-view-transitions'
)
$Headers = @{ Accept = 'application/vnd.github+json'; 'User-Agent' = 'Local-AI-Skills-Updater'; 'X-GitHub-Api-Version' = '2022-11-28' }
$Old = @{}
if (Test-Path -LiteralPath $ManifestPath) {
    foreach ($item in @(Get-Content -Raw -LiteralPath $ManifestPath | ConvertFrom-Json)) { $Old[($item.repo + '|' + $item.skill)] = $item }
}
$New = @{}
$Changed = @()
$Errors = @()
foreach ($item in $Old.Values) { $New[($item.repo + '|' + $item.skill)] = $item }
foreach ($target in $Targets) {
    $parts = $target.Split('|')
    $repo = $parts[0]
    $skill = $parts[1]
    $key = $repo + '|' + $skill
    try {
        $sourcePath = 'skills/' + $skill + '/SKILL.md'
        $uri = 'https://api.github.com/repos/' + $repo + '/contents/' + $sourcePath + '?ref=main'
        $response = Invoke-RestMethod -Uri $uri -Headers $Headers -TimeoutSec 45
        if (-not $response.sha -or -not $response.content) { throw 'GitHub returned no SHA or content.' }
        $repoFolder = $repo.Replace('/', '__')
        $skillFolder = Join-Path (Join-Path $SnapshotRoot $repoFolder) $skill
        New-Item -ItemType Directory -Force -Path $skillFolder | Out-Null
        if (-not $Old.ContainsKey($key) -or $Old[$key].sha -ne $response.sha) {
            $encoded = ($response.content -replace '\s', '')
            $contentText = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($encoded))
            [IO.File]::WriteAllText((Join-Path $skillFolder 'SKILL.md'), $contentText, (New-Object System.Text.UTF8Encoding -ArgumentList $false))
            $Changed += $key
        }
        $New[$key] = [PSCustomObject]@{ repo=$repo; skill=$skill; path=$sourcePath; sha=$response.sha; checkedAtUtc=[DateTime]::UtcNow.ToString('o'); sourceUrl=('https://github.com/' + $repo + '/blob/main/' + $sourcePath) }
    } catch {
        $Errors += ($key + ' - ' + $_.Exception.Message)
    }
}
foreach ($repo in @('obra/superpowers','addyosmani/agent-skills','vercel-labs/agent-skills')) {
    try {
        $licenseUri = 'https://api.github.com/repos/' + $repo + '/contents/LICENSE?ref=main'
        $license = Invoke-RestMethod -Uri $licenseUri -Headers $Headers -TimeoutSec 45
        if ($license.content) {
            $repoFolder = $repo.Replace('/', '__')
            $dest = Join-Path (Join-Path $SnapshotRoot $repoFolder) 'LICENSE'
            $encoded = ($license.content -replace '\s', '')
            $licenseText = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($encoded))
            [IO.File]::WriteAllText($dest, $licenseText, (New-Object System.Text.UTF8Encoding -ArgumentList $false))
        }
    } catch {
        try {
            $metadataUri = 'https://api.github.com/repos/' + $repo
            $metadata = Invoke-RestMethod -Uri $metadataUri -Headers $Headers -TimeoutSec 45
            if (-not $metadata.license) { throw 'GitHub repository metadata has no declared license.' }
            $repoFolder = $repo.Replace('/', '__')
            $licenseInfo = 'License: ' + $metadata.license.name + "`r`nSPDX: " + $metadata.license.spdx_id + "`r`nSource: https://github.com/" + $repo
            $licenseInfoPath = Join-Path (Join-Path $SnapshotRoot $repoFolder) 'LICENSE-INFO.txt'
            [IO.File]::WriteAllText($licenseInfoPath, $licenseInfo, (New-Object System.Text.UTF8Encoding -ArgumentList $false))
        } catch {
            $Errors += ('LICENSE ' + $repo + ' - ' + $_.Exception.Message)
        }
    }
}
$json = ConvertTo-Json -InputObject @($New.Values | Sort-Object repo,skill) -Depth 5
[IO.File]::WriteAllText($ManifestPath, $json, (New-Object System.Text.UTF8Encoding -ArgumentList $false))
$stamp = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss zzz')
$lines = @('# GitHub skills update report','',('Checked: ' + $stamp),('Local playbooks in project: ' + $LocalSkillCount),('Upstream skill references configured: ' + $Targets.Count),('Successfully indexed: ' + $New.Count),('Upstream files changed: ' + $Changed.Count),('Fetch errors: ' + $Errors.Count),'','Local playbooks in github-skills/ were not overwritten.','Review upstream snapshots before adopting any changed instructions.','')
if ($Changed.Count -gt 0) { $lines += '## Changed'; $lines += $Changed | ForEach-Object { '- ' + $_ } } else { $lines += 'No upstream SKILL.md changes detected.' }
if ($Errors.Count -gt 0) { $lines += ''; $lines += '## Items requiring attention'; $lines += $Errors | ForEach-Object { '- ' + $_ } }
[IO.File]::WriteAllLines($ReportPath, $lines, (New-Object System.Text.UTF8Encoding -ArgumentList $false))
Write-Host ('Checked ' + $Targets.Count + ' configured skills; ' + $Changed.Count + ' upstream changes; ' + $Errors.Count + ' errors.')
Write-Host ('Report: ' + $ReportPath)
