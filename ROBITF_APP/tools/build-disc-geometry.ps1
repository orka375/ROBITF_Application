# Compile in an isolated engineering instance. No activation, login or download.
$ErrorActionPreference = 'Stop'
$discRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$discLog = Join-Path $discRoot 'build-validation/disc-geometry-build.json'
New-Item -ItemType Directory -Path (Split-Path $discLog) -Force | Out-Null
function Invoke-DiscCom([scriptblock]$Action) {
    for ($attempt = 0; $attempt -lt 80; $attempt++) {
        try { return & $Action } catch {
            if ($attempt -eq 79) { throw }
            Start-Sleep -Milliseconds 250
        }
    }
}
$discDte = $null
try {
    $discDte = New-Object -ComObject TcXaeShell.DTE.17.0
    Invoke-DiscCom { $discDte.SuppressUI = $true }
    Invoke-DiscCom { $discDte.MainWindow.Visible = $false }
    Invoke-DiscCom { $discDte.Solution.Open((Join-Path $discRoot 'ROBITF_APP.sln')) }
    Invoke-DiscCom {
        $discDte.Solution.SolutionBuild.BuildProject('Release|TwinCAT OS (x64)', 'ROBITF_APP\ROBITF_APP.tsproj', $true)
    }
    $errors = @()
    Invoke-DiscCom {
        $items = $discDte.ToolWindows.ErrorList.ErrorItems
        for ($i = 1; $i -le $items.Count; $i++) {
            $item = $items.Item($i)
            $script:errors += [ordered]@{severity=[int]$item.ErrorLevel;description=$item.Description;file=$item.FileName;line=$item.Line}
        }
    }
    $result = [ordered]@{failedProjects=$discDte.Solution.SolutionBuild.LastBuildInfo;diagnostics=$errors}
    $result | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $discLog -Encoding utf8
    $result | ConvertTo-Json -Depth 6
    if ($result.failedProjects -ne 0) { exit 1 }
} finally {
    if ($discDte) { Invoke-DiscCom { $discDte.Quit() } }
}
