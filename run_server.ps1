$ErrorActionPreference = "Stop"

$projectDirectory = Split-Path -Parent $MyInvocation.MyCommand.Path
$pythonExecutable = Join-Path $projectDirectory ".venv\Scripts\python.exe"
$logDirectory = Join-Path $projectDirectory "logs"
$stdoutLog = Join-Path $logDirectory "server.stdout.log"
$stderrLog = Join-Path $logDirectory "server.stderr.log"

New-Item -ItemType Directory -Path $logDirectory -Force | Out-Null
Set-Location -LiteralPath $projectDirectory

if (-not (Test-Path -LiteralPath $pythonExecutable -PathType Leaf)) {
    throw "Virtual-environment Python was not found at: $pythonExecutable"
}

while ($true) {
    $startedAt = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Add-Content -LiteralPath $stdoutLog -Value "[$startedAt] Starting IraniPass API"

    try {
        # Windows PowerShell 5 can promote a native process' stderr (Uvicorn's
        # normal startup log) to an ErrorRecord when Stop is active.
        $ErrorActionPreference = "Continue"
        & $pythonExecutable -m uvicorn main:app --host 127.0.0.1 --port 3031 `
            1>> $stdoutLog 2>> $stderrLog
        $exitCode = $LASTEXITCODE
    } catch {
        $exitCode = 1
        Add-Content -LiteralPath $stderrLog -Value (
            "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] PowerShell launch error: $($_.Exception.Message)"
        )
    } finally {
        $ErrorActionPreference = "Stop"
    }
    $stoppedAt = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Add-Content -LiteralPath $stderrLog -Value (
        "[$stoppedAt] Uvicorn stopped with exit code $exitCode; restarting in 5 seconds."
    )
    Start-Sleep -Seconds 5
}
