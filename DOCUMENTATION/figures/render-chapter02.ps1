param([int[]]$Numbers = (3..23))
$ErrorActionPreference = 'Stop'
$edgePath = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
foreach ($figureNumber in $Numbers) {
    $figurePrefix = 'chapter02-{0:D2}-' -f $figureNumber
    $figureFile = Get-ChildItem -LiteralPath $PSScriptRoot -Filter "$figurePrefix*.svg" | Select-Object -First 1
    if (-not $figureFile) { throw "Missing figure $figureNumber" }
    [xml]$figureXml = Get-Content -LiteralPath $figureFile.FullName -Raw
    $figureWidth = $figureXml.svg.width
    $figureHeight = $figureXml.svg.height
    $previewPath = [System.IO.Path]::ChangeExtension($figureFile.FullName, '.png')
    $figureUri = ([System.Uri]::new($figureFile.FullName)).AbsoluteUri
    $renderArgs = @('--headless','--disable-gpu','--no-first-run','--hide-scrollbars',
        "--user-data-dir=$env:TEMP/robitf-chapter02-$figureNumber",
        '--force-device-scale-factor=2',"--screenshot=$previewPath",
        "--window-size=$figureWidth,$figureHeight",$figureUri)
    Start-Process -FilePath $edgePath -ArgumentList $renderArgs -WindowStyle Hidden -Wait
    if (-not (Test-Path -LiteralPath $previewPath)) { throw "Preview missing: $previewPath" }
    Write-Output $figureFile.BaseName
}
