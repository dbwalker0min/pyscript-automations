$ErrorActionPreference = 'Stop'

$sourceDir = '\\homeassistant\config\pyscript\modules\stubs\'
$projectRoot = Resolve-Path (Join-Path $PSScriptRoot '..')
$destinationDir = Join-Path $projectRoot 'modules\stubs'

if (-not (Test-Path -Path $sourceDir -PathType Container)) {
    throw "Source directory not found: $sourceDir"
}

if (-not (Test-Path -Path $destinationDir -PathType Container)) {
    New-Item -Path $destinationDir -ItemType Directory -Force | Out-Null
}

Copy-Item -Path (Join-Path $sourceDir '*') -Destination $destinationDir -Recurse -Force

Write-Host "Copied stubs from '$sourceDir' to '$destinationDir'."
