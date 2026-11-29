[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$ProjectRoot,
    [Parameter(Mandatory = $true)][string]$Composition,
    [Parameter(Mandatory = $true)][string]$Props,
    [Parameter(Mandatory = $true)][int[]]$Frames,
    [Parameter(Mandatory = $true)][string]$OutputDirectory
)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true

$project = (Resolve-Path -LiteralPath $ProjectRoot).Path
$propsFile = (Resolve-Path -LiteralPath $Props).Path
$actualDir = [System.IO.Path]::GetFullPath($OutputDirectory)
$secondDir = Join-Path $actualDir '_determinism_second_pass'
New-Item -ItemType Directory -Path $actualDir -Force | Out-Null
New-Item -ItemType Directory -Path $secondDir -Force | Out-Null

$records = @()
Push-Location -LiteralPath $project
try {
    foreach ($frame in $Frames) {
        $filename = 'frame_{0:D4}.png' -f $frame
        $first = Join-Path $actualDir $filename
        $second = Join-Path $secondDir $filename

        foreach ($target in @($first, $second)) {
            $arguments = @(
                'remotion', 'still', 'src/index.ts', $Composition, $target,
                "--frame=$frame", "--props=$propsFile", '--image-format=png',
                '--overwrite=true'
            )
            npx @arguments
            if ($LASTEXITCODE -ne 0) { throw "Still render başarısız: frame $frame" }
        }

        $firstHash = (Get-FileHash -LiteralPath $first -Algorithm SHA256).Hash
        $secondHash = (Get-FileHash -LiteralPath $second -Algorithm SHA256).Hash
        $records += [pscustomobject]@{
            frame = $frame
            firstSha256 = $firstHash
            secondSha256 = $secondHash
            deterministic = ($firstHash -eq $secondHash)
        }
    }
}
finally {
    Pop-Location
}

$failed = @($records | Where-Object { -not $_.deterministic })
$report = [ordered]@{
    status = if ($failed.Count -eq 0) { 'PASS' } else { 'FAIL' }
    composition = $Composition
    props = $propsFile
    frames = $records
}
$reportPath = Join-Path $actualDir 'determinism-report.json'
$reportJson = $report | ConvertTo-Json -Depth 8
[System.IO.File]::WriteAllText($reportPath, $reportJson + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))
Write-Output $reportPath
if ($failed.Count -gt 0) { exit 1 }
