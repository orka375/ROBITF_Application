[CmdletBinding()]
param([switch]$DeploySimulation)
$ErrorActionPreference = 'Stop'
if ([Threading.Thread]::CurrentThread.GetApartmentState() -ne 'STA') {
    throw 'Use Windows PowerShell -STA.'
}
$root = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$sourceSolution = Join-Path $root 'Application Project1.sln'
$validationRelative = '.jog-validation\run-' + [DateTime]::UtcNow.ToString('yyyyMMdd-HHmmss-fff')
$validation = Join-Path $root $validationRelative
$sourceProject = Join-Path $root 'Application Project1'
$validationProject = Join-Path $validation 'Application Project1'
# Build a PLC-only copy so another open editor/HMI designer cannot block this
# automation session. No cached PLC binaries or project-local libraries are copied.
foreach ($file in (Get-ChildItem -LiteralPath $sourceProject -File -Recurse)) {
    $relative = $file.FullName.Substring($sourceProject.Length + 1)
    if ($relative -match '^(_Boot|RUNTIME\\_Libraries)\\') { continue }
    if ($file.Extension -notmatch '^\.(TcPOU|TcDUT|TcGVL|TcTTO|plcproj|tsproj|tmc)$') { continue }
    $destination = Join-Path $validationProject $relative
    $null = New-Item -ItemType Directory -Path ([IO.Path]::GetDirectoryName($destination)) -Force
    Copy-Item -LiteralPath $file.FullName -Destination $destination -Force
}
$tsproj = Join-Path $validationProject 'Application Project1.tsproj'
$xml = [IO.File]::ReadAllText($tsproj)
$events = [IO.Path]::GetFullPath((Join-Path $root '..\ROBITF_Library\Events.tmc'))
$xml = $xml.Replace('..\..\ROBITF_Library\Events.tmc', $events)
if (-not $DeploySimulation) {
    $xml = $xml.Replace('TargetNetId="192.168.250.30.1.1"','TargetNetId="127.0.0.1.1.1"')
}
[IO.File]::WriteAllText($tsproj, $xml)
$sln = [IO.File]::ReadAllText($sourceSolution)
$sln = [regex]::Replace($sln, '(?ms)^Project\([^\r\n]+ = "ROBHMI"[^\r\n]*\r?\n.*?^EndProject\r?\n', '')
$sln = $sln.Replace('"Application Project1\Application Project1.tsproj"', '"' + $validationRelative + '\Application Project1\Application Project1.tsproj"')
$solution = Join-Path $root 'Application.JogValidation.sln'
[IO.File]::WriteAllText($solution, $sln)
$log = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\jog-build.log'))
function Invoke-Xae([scriptblock]$Action) {
    $deadline = [DateTime]::UtcNow.AddSeconds(60)
    while ($true) {
        try { return & $Action } catch {
            if ($_.Exception.HResult -notin @(-2147418111,-2147417846) -or [DateTime]::UtcNow -ge $deadline) { throw }
            Start-Sleep -Milliseconds 250
        }
    }
}
$dte = $null
try {
    $interop = Get-ChildItem "$env:windir/Microsoft.NET/assembly/GAC_MSIL/TCatSysManagerLib/*/TCatSysManagerLib.dll" | Select-Object -First 1
    $publicAssemblies = 'C:/Program Files/Beckhoff/TcXaeShell/Common7/IDE/PublicAssemblies'
    $null = [Reflection.Assembly]::LoadFrom("$publicAssemblies/Microsoft.VisualStudio.Interop.dll")
    Add-Type -ReferencedAssemblies @($interop.FullName, "$publicAssemblies/envdte.dll", "$publicAssemblies/envdte80.dll", "$publicAssemblies/Microsoft.VisualStudio.Interop.dll") -TypeDefinition @'
namespace JogBuild {
    public static class Iec {
        public static bool Check(object node) { return ((TCatSysManagerLib.ITcPlcIECProject2)node).CheckAllObjects(); }
        public static string Diagnostics(object automation) {
            var dte = (EnvDTE80.DTE2)automation;
            var text = new System.Text.StringBuilder();
            foreach (EnvDTE.OutputWindowPane pane in dte.ToolWindows.OutputWindow.OutputWindowPanes)
                text.AppendLine(pane.TextDocument.StartPoint.CreateEditPoint().GetText(pane.TextDocument.EndPoint));
            var errors = dte.ToolWindows.ErrorList.ErrorItems;
            for (int i = 1; i <= errors.Count; i++) {
                var error = errors.Item(i);
                text.AppendLine(error.ErrorLevel + ": " + error.Description + " [" + error.FileName + ":" + error.Line + "]");
            }
            return text.ToString();
        }
    }
}
'@
    $dte = New-Object -ComObject 'TcXaeShell.DTE.17.0'
    Invoke-Xae { $dte.SuppressUI = $true }
    Write-Output 'Opening isolated PLC Application copy...'
    Invoke-Xae { $dte.Solution.Open($solution) }
    $deadline = [DateTime]::UtcNow.AddMinutes(3)
    while ($true) {
        try {
            Invoke-Xae { $script:manager = $dte.Solution.Projects.Item(1).Object }
            Invoke-Xae { $script:plc = $manager.LookupTreeItem('TIPC') }
            Invoke-Xae { $script:iec = $manager.LookupTreeItem('TIPC^RUNTIME^RUNTIME Project') }
            if ($null -ne $plc -and $null -ne $iec) { break }
        } catch { if ([DateTime]::UtcNow -ge $deadline) { throw } }
        if ([DateTime]::UtcNow -ge $deadline) { throw 'Timed out loading TwinCAT Application' }
        Start-Sleep -Milliseconds 500
    }
    # TwinCAT platform selection belongs to the system manager, not the DTE
    # SolutionConfigurations.Item index (which accepts configuration names).
    Invoke-Xae { $manager.ConfigurationManager.ActiveTargetPlatform = 'TwinCAT RT (x64)' }
    Invoke-Xae { $dte.ExecuteCommand('View.Output') }
    Invoke-Xae { $dte.ExecuteCommand('View.ErrorList') }
    $checked = Invoke-Xae { [JogBuild.Iec]::Check($iec) }
    Write-Output "IEC check: $checked"
    Invoke-Xae { [IO.File]::WriteAllText((Join-Path $root 'jog-iec.xml'), $iec.ProduceXml($false)) }
    Invoke-Xae { Write-Output $manager.GetLastErrorMessages() }
    Write-Output 'Building PLC Application...'
    Invoke-Xae { $dte.Solution.SolutionBuild.Clean($true) }
    Invoke-Xae {
        $dte.Solution.SolutionBuild.BuildProject('Debug|TwinCAT RT (x64)',
            $dte.Solution.Projects.Item(1).UniqueName, $true)
    }
    $result = Invoke-Xae { $dte.Solution.SolutionBuild.LastBuildInfo }
    $output = New-Object 'Collections.Generic.List[string]'
    $output.Add("Solution: $solution")
    $output.Add('Configuration: Debug|TwinCAT RT (x64)')
    $output.Add("LastBuildInfo: $result")
    Invoke-Xae { $output.Add([JogBuild.Iec]::Diagnostics($dte)) }
    Invoke-Xae { $output.Add($manager.GetLastErrorMessages()) }
    Invoke-Xae {
        $panes = $dte.ToolWindows.OutputWindow.OutputWindowPanes
        $output.Add("Output panes: $($panes.Count)")
        for ($index = 1; $index -le $panes.Count; $index++) {
            $pane = $panes.Item($index)
            $output.Add($pane.TextDocument.StartPoint.CreateEditPoint().GetText($pane.TextDocument.EndPoint))
        }
        $errors = $dte.ToolWindows.ErrorList.ErrorItems
        $output.Add("Error list count: $($errors.Count)")
        for ($index = 1; $index -le $errors.Count; $index++) {
            $errorItem = $errors.Item($index)
            $output.Add("Level $($errorItem.ErrorLevel): $($errorItem.Description) [$($errorItem.FileName):$($errorItem.Line)]")
        }
    }
    Get-ChildItem -LiteralPath (Join-Path $validationProject 'RUNTIME\_Libraries\Robitf') -Filter '*.library' -File -Recurse -ErrorAction SilentlyContinue | ForEach-Object {
        $output.Add("Resolved library: $($_.FullName)")
    }
    [IO.File]::WriteAllLines($log, $output)
    Write-Output "Build result: $result; log: $log"
    if ($result -ne 0) {
        Get-Content -LiteralPath $log | Select-Object -Last 55
        throw 'Application build failed'
    }
    if ($DeploySimulation) {
        # Refuse to download if the live Application is pointed at another robot
        # or has no verified stationary feedback. No private PLC state is written.
        @'
import pyads
with pyads.Connection('192.168.250.30.1.1', 851, '192.168.250.30') as plc:
    assert plc.read_by_name('GVL_SETTINGS.SET_UR_ALPHA.COMM.sRobotIP', pyads.PLCTYPE_STRING) == '192.168.250.200', 'Target is not the authorized simulator'
    assert plc.read_by_name('MAIN.UR_ALPHA.stMotionStatus.bFeedbackValid', pyads.PLCTYPE_BOOL), 'No valid feedback'
    assert plc.read_by_name('MAIN.UR_ALPHA.stMotionStatus.bMotionStopped', pyads.PLCTYPE_BOOL), 'Robot is moving'
print('Simulation download preflight passed')
'@ | python -B -
        if ($LASTEXITCODE -ne 0) { throw 'Simulation download preflight failed' }
        if ($manager.GetTargetNetId() -ne '192.168.250.30.1.1') { throw 'Unexpected PLC target' }
        Invoke-Xae { $script:iec = $manager.LookupTreeItem('TIPC^RUNTIME^RUNTIME Project') }
        try {
            Write-Output 'Downloading corrected Application to simulation PLC...'
            Invoke-Xae { $iec.ConsumeXml('<TreeItem><IECProjectDef><OnlineSettings><Commands><LoginCmd>true</LoginCmd></Commands></OnlineSettings></IECProjectDef></TreeItem>') }
            Invoke-Xae { $iec.ConsumeXml('<TreeItem><IECProjectDef><OnlineSettings><Commands><StartCmd>true</StartCmd></Commands></OnlineSettings></IECProjectDef></TreeItem>') }
            Write-Output 'Simulation PLC Application started.'
        } finally {
            try { Invoke-Xae { $iec.ConsumeXml('<TreeItem><IECProjectDef><OnlineSettings><Commands><LogoutCmd>true</LogoutCmd></Commands></OnlineSettings></IECProjectDef></TreeItem>') } } catch { Write-Warning $_ }
        }
    }
} finally {
    if ($null -ne $dte) {
        try { Invoke-Xae { $dte.Solution.Close($false) }; Invoke-Xae { $dte.Quit() } } catch { Write-Warning $_ }
    }
}

