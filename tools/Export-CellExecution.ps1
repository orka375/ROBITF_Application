[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
if ([Threading.Thread]::CurrentThread.GetApartmentState() -ne 'STA') { throw 'Use Windows PowerShell -STA.' }
$root = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$libraryRoot = [IO.Path]::GetFullPath((Join-Path $root '..\ROBITF_Library'))
$export = Join-Path $root ('.cell-migration\EXECUTION-0.1.0.11-' + [DateTime]::UtcNow.ToString('yyyyMMdd-HHmmss-fff') + '.library')
$interop = Get-ChildItem "$env:windir/Microsoft.NET/assembly/GAC_MSIL/TCatSysManagerLib/*/TCatSysManagerLib.dll" | Select-Object -First 1
Add-Type -ReferencedAssemblies $interop.FullName -TypeDefinition @'
namespace CellLibraryBuild {
    public static class Iec {
        public static void Save(object node, string path) {
            ((TCatSysManagerLib.ITcPlcIECProject)node).SaveAsLibrary(path, true);
        }
    }
}
'@
function Invoke-Xae([scriptblock]$Action) {
    $deadline = [DateTime]::UtcNow.AddSeconds(60)
    while ($true) {
        try { return (& $Action) } catch {
            $exception = $_.Exception
            while ($null -ne $exception.InnerException) { $exception = $exception.InnerException }
            if ($exception.HResult -notin @(-2147418111, -2147417846) -or [DateTime]::UtcNow -ge $deadline) { throw }
            Start-Sleep -Milliseconds 250
        }
    }
}
$dte = $null
try {
    $dte = New-Object -ComObject 'TcXaeShell.DTE.17.0'
    Invoke-Xae { $dte.SuppressUI = $true }
    Invoke-Xae { $dte.Solution.Open((Join-Path $libraryRoot 'TwinCAT Project1.sln')) }
    $deadline = [DateTime]::UtcNow.AddMinutes(3)
    while ($true) {
        try {
            Invoke-Xae { $script:manager = $dte.Solution.Projects.Item(1).Object }
            Invoke-Xae { $script:iec = $manager.LookupTreeItem('TIPC^EXECUTION^EXECUTION Project') }
            if ($null -ne $iec) { break }
        } catch { if ([DateTime]::UtcNow -ge $deadline) { throw } }
        if ([DateTime]::UtcNow -ge $deadline) { throw 'Timed out loading EXECUTION' }
        Start-Sleep -Milliseconds 500
    }
    Invoke-Xae { [CellLibraryBuild.Iec]::Save($iec, $export) }
    if (-not (Test-Path -LiteralPath $export)) { throw 'Library export missing' }
    Write-Output "Exported and installed EXECUTION 0.1.0.11: $export"
} finally {
    if ($null -ne $dte) {
        try { Invoke-Xae { $dte.Solution.Close($false) }; Invoke-Xae { $dte.Quit() } } catch { Write-Warning $_ }
    }
}
