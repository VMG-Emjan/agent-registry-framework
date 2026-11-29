[CmdletBinding()]
param(
    [string]$PackageRoot = (Split-Path -Parent $PSScriptRoot)
)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true

$resolvedRoot = (Resolve-Path -LiteralPath $PackageRoot).Path
$results = @()
foreach ($tool in @('node', 'npm', 'python', 'ffmpeg', 'ffprobe', 'claude')) {
    $command = Get-Command $tool -ErrorAction SilentlyContinue
    $results += [pscustomobject]@{
        tool = $tool
        found = ($null -ne $command)
        path = if ($command) { $command.Source } else { $null }
    }
}

python (Join-Path $resolvedRoot 'scripts\validate_package.py') `
    --root $resolvedRoot `
    --report (Join-Path $resolvedRoot 'validation\package-validation.json')
if ($LASTEXITCODE -ne 0) { throw 'Paket doğrulaması başarısız.' }

$reportPath = Join-Path $resolvedRoot 'validation\toolchain-preflight.json'
$reportJson = ($results | ConvertTo-Json -Depth 4) + [Environment]::NewLine
[System.IO.File]::WriteAllText(
    $reportPath,
    $reportJson,
    [System.Text.UTF8Encoding]::new($false)
)
$results | Format-Table -AutoSize
Write-Output $reportPath
