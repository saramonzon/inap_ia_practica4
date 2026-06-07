$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot

$mappings = @(
  @{
    Source = Join-Path $root "sources\roma\site.yaml"
    Target = Join-Path $root "data\rome.yaml"
  },
  @{
    Source = Join-Path $root "sources\japon\site.yaml"
    Target = Join-Path $root "data\japan.yaml"
  }
)

foreach ($mapping in $mappings) {
  if (-not (Test-Path -LiteralPath $mapping.Source)) {
    throw "Missing source file: $($mapping.Source)"
  }

  $targetDir = Split-Path -Parent $mapping.Target
  New-Item -ItemType Directory -Force -Path $targetDir | Out-Null
  Copy-Item -LiteralPath $mapping.Source -Destination $mapping.Target -Force
  Write-Host "Synced $($mapping.Source) -> $($mapping.Target)"
}
