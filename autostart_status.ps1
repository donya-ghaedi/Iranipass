$taskName = "IraniPass API"
$task = Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue

if (-not $task) {
    Write-Host "Scheduled task is not installed."
    exit 1
}

$info = $task | Get-ScheduledTaskInfo
$health = try {
    (Invoke-RestMethod -Uri "http://127.0.0.1:3031/" -TimeoutSec 5).message
} catch {
    "UNHEALTHY: $($_.Exception.Message)"
}

[PSCustomObject]@{
    TaskName       = $taskName
    State          = $task.State
    LastRunTime    = $info.LastRunTime
    LastTaskResult = $info.LastTaskResult
    Health         = $health
}
