#Requires -RunAsAdministrator
param(
    [string]$TaskName = "IraniPass API",
    [string]$ServiceUserName = "IraniPassSvc",
    [string]$DatabaseName = "IraniPassDB"
)

$ErrorActionPreference = "Stop"

$projectDirectory = Split-Path -Parent $MyInvocation.MyCommand.Path
$runner = Join-Path $projectDirectory "run_server.ps1"
$powerShell = "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe"
$computerName = $env:COMPUTERNAME
$serviceIdentity = "$computerName\$ServiceUserName"

if (-not (Test-Path -LiteralPath $runner -PathType Leaf)) {
    throw "Server runner was not found at: $runner"
}

# A fresh high-entropy password is stored by Task Scheduler and is never
# written to the project or printed to the terminal.
$passwordBytes = New-Object byte[] 36
[System.Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($passwordBytes)
$servicePassword = [Convert]::ToBase64String($passwordBytes) + "!aA1"
$securePassword = ConvertTo-SecureString $servicePassword -AsPlainText -Force

$existingUser = Get-LocalUser -Name $ServiceUserName -ErrorAction SilentlyContinue
if ($existingUser) {
    Set-LocalUser -Name $ServiceUserName -Password $securePassword `
        -PasswordNeverExpires $true -UserMayChangePassword $false
} else {
    New-LocalUser -Name $ServiceUserName -Password $securePassword `
        -PasswordNeverExpires -UserMayNotChangePassword `
        -AccountNeverExpires `
        -Description "Service account for IraniPass API" | Out-Null
}

# Scheduled tasks using password logon require SeBatchLogonRight. Some server
# security policies do not grant it automatically when a task is registered.
$serviceSid = (Get-LocalUser -Name $ServiceUserName).Sid.Value
$policyDirectory = Join-Path ([IO.Path]::GetTempPath()) ("iranipass-policy-" + [Guid]::NewGuid())
New-Item -ItemType Directory -Path $policyDirectory | Out-Null
try {
    $policyFile = Join-Path $policyDirectory "user-rights.inf"
    $policyDatabase = Join-Path $policyDirectory "user-rights.sdb"
    & secedit.exe /export /cfg $policyFile /areas USER_RIGHTS /quiet | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "Could not export local user-rights policy." }

    $policyText = Get-Content -LiteralPath $policyFile -Raw -Encoding Unicode
    $sidEntry = "*$serviceSid"
    $escapedSidEntry = [regex]::Escape($sidEntry)
    if ($policyText -notmatch "(?m)^SeBatchLogonRight\s*=.*$escapedSidEntry") {
        if ($policyText -match "(?m)^SeBatchLogonRight\s*=.*$") {
            $policyText = [regex]::Replace(
                $policyText,
                "(?m)^(SeBatchLogonRight\s*=.*)$",
                "`$1,$sidEntry"
            )
        } else {
            $policyText += "`r`nSeBatchLogonRight = $sidEntry`r`n"
        }
        Set-Content -LiteralPath $policyFile -Value $policyText -Encoding Unicode
        & secedit.exe /configure /db $policyDatabase /cfg $policyFile /areas USER_RIGHTS /quiet | Out-Null
        if ($LASTEXITCODE -ne 0) { throw "Could not grant Log on as a batch job." }
    }
} finally {
    Remove-Item -LiteralPath $policyDirectory -Recurse -Force -ErrorAction SilentlyContinue
}

# Read/execute access to application code; write access only where runtime data
# and logs are expected.
& icacls.exe $projectDirectory /grant:r "${serviceIdentity}:(OI)(CI)RX" /Q | Out-Null
foreach ($writableName in @("logs", "uploads")) {
    $writablePath = Join-Path $projectDirectory $writableName
    New-Item -ItemType Directory -Path $writablePath -Force | Out-Null
    & icacls.exe $writablePath /grant:r "${serviceIdentity}:(OI)(CI)M" /Q | Out-Null
}

# Grant only application-level read/write rights in this database. The service
# account is not a SQL sysadmin and gets no permissions in other databases.
$escapedIdentity = $serviceIdentity.Replace("]", "]]" )
$escapedDatabase = $DatabaseName.Replace("]", "]]" )
$connectionString = "Server=localhost;Database=master;Integrated Security=True;TrustServerCertificate=True"
$sql = @"
IF NOT EXISTS (SELECT 1 FROM sys.server_principals WHERE name = N'$serviceIdentity')
    CREATE LOGIN [$escapedIdentity] FROM WINDOWS;
USE [$escapedDatabase];
IF NOT EXISTS (SELECT 1 FROM sys.database_principals WHERE name = N'$serviceIdentity')
    CREATE USER [$escapedIdentity] FOR LOGIN [$escapedIdentity];
IF IS_ROLEMEMBER(N'db_datareader', N'$serviceIdentity') <> 1
    ALTER ROLE [db_datareader] ADD MEMBER [$escapedIdentity];
IF IS_ROLEMEMBER(N'db_datawriter', N'$serviceIdentity') <> 1
    ALTER ROLE [db_datawriter] ADD MEMBER [$escapedIdentity];
"@
$connection = New-Object System.Data.SqlClient.SqlConnection $connectionString
try {
    $connection.Open()
    $command = $connection.CreateCommand()
    $command.CommandText = $sql
    $command.ExecuteNonQuery() | Out-Null
} finally {
    $connection.Dispose()
}

$action = New-ScheduledTaskAction `
    -Execute $powerShell `
    -Argument ('-NoLogo -NoProfile -NonInteractive -ExecutionPolicy Bypass -File "{0}"' -f $runner) `
    -WorkingDirectory $projectDirectory
$trigger = New-ScheduledTaskTrigger -AtStartup
$principal = New-ScheduledTaskPrincipal `
    -UserId $serviceIdentity `
    -LogonType Password `
    -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RestartCount 999 `
    -RestartInterval (New-TimeSpan -Minutes 1) `
    -ExecutionTimeLimit ([TimeSpan]::Zero) `
    -MultipleInstances IgnoreNew

$task = New-ScheduledTask `
    -Action $action -Trigger $trigger -Principal $principal -Settings $settings `
    -Description "Runs IraniPass under a least-privilege local service account."

Stop-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
Register-ScheduledTask -TaskName $TaskName -InputObject $task `
    -User $serviceIdentity -Password $servicePassword -Force | Out-Null
Start-ScheduledTask -TaskName $TaskName
Start-Sleep -Seconds 5

$registeredTask = Get-ScheduledTask -TaskName $TaskName
$info = $registeredTask | Get-ScheduledTaskInfo
Write-Host "Installed and started scheduled task: $TaskName"
Write-Host "Service identity: $serviceIdentity"
Write-Host "Run level: Limited"
Write-Host "State: $($registeredTask.State)"
Write-Host "Last result: $($info.LastTaskResult)"
