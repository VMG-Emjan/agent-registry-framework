[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$ProjectRoot,
    [Parameter(Mandatory = $true)][string]$Composition,
    [Parameter(Mandatory = $true)][string]$Props,
    [Parameter(Mandatory = $true)][string]$OutputBase
)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true

$project = (Resolve-Path -LiteralPath $ProjectRoot).Path
$propsFile = (Resolve-Path -LiteralPath $Props).Path
$webm = "$OutputBase.webm"
$prores = "${OutputBase}_prores4444.mov"

foreach ($target in @($webm, $prores)) {
    if (Test-Path -LiteralPath $target) {
        throw "Çıktı zaten var; üzerine yazılmadı: $target"
    }
}

Push-Location -LiteralPath $project
try {
    npm run typecheck
    if ($LASTEXITCODE -ne 0) { throw 'Typecheck başarısız.' }

    $webmArgs = @(
        'remotion', 'render', 'src/index.ts', $Composition, $webm,
        "--props=$propsFile", '--codec=vp9', '--image-format=png',
        '--pixel-format=yuva420p', '--crf=10', '--color-space=bt709',
        '--muted', '--overwrite=false'
    )
    npx @webmArgs
    if ($LASTEXITCODE -ne 0) { throw 'VP9 alfa render başarısız.' }

    $proresArgs = @(
        'remotion', 'render', 'src/index.ts', $Composition, $prores,
        "--props=$propsFile", '--codec=prores', '--prores-profile=4444',
        '--image-format=png', '--pixel-format=yuva444p10le',
        '--color-space=bt709', '--muted', '--overwrite=false'
    )
    npx @proresArgs
    if ($LASTEXITCODE -ne 0) { throw 'ProRes 4444 alfa render başarısız.' }
}
finally {
    Pop-Location
}

Write-Output "WebM: $webm"
Write-Output "ProRes: $prores"

