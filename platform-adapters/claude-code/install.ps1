<#
.SYNOPSIS
Safely check parity or install the canonical universal skill for Claude Code.
Defaults to dry-run check mode, requires an explicit -Destination, and never silently overwrites.
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$Destination,
    [switch]$Apply,
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$RepoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..")
$VenvPython = Join-Path $RepoRoot ".venv\Scripts\python.exe"
$PythonExe = if (Test-Path $VenvPython) { $VenvPython } else { "python" }

$CliArgs = @("-m", "agents.orchestrator", "adapter-sync", "--target", "claude-skill", "--dest", $Destination)
if ($Apply) { $CliArgs += "--apply" }
if ($Force) { $CliArgs += "--force" }

$PrevPythonPath = $env:PYTHONPATH
try {
    $env:PYTHONPATH = if ($PrevPythonPath) { "$RepoRoot;$PrevPythonPath" } else { "$RepoRoot" }
    & $PythonExe @CliArgs
    exit $LASTEXITCODE
}
finally {
    $env:PYTHONPATH = $PrevPythonPath
}
