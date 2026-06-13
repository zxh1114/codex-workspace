# GalaxyLite-Monitor.ps1

$ProcessNames = @("GalaxyLite", "GalaxyLiteCore", "GalaxyLiteHelperService")
$ExePath = "D:\软件\GalaxyLite\GalaxyLite.exe"
$TestUrl = "https://www.gstatic.com/generate_204"
$LogPath = "$env:USERPROFILE\Desktop\GalaxyLite-Monitor.log"
$FailCheckIntervalSeconds = 5
$RestartWaitSeconds = 20

function Write-Log {
    param([string]$Message)
    $time = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Add-Content -Path $LogPath -Value "[$time] $Message" -Encoding UTF8
}

function Test-Network {
    try {
        $response = Invoke-WebRequest -Uri $TestUrl -UseBasicParsing -TimeoutSec 10
        if ($response.StatusCode -ge 200 -and $response.StatusCode -lt 400) {
            return $true
        }
        return $false
    }
    catch {
        return $false
    }
}

Write-Log "Start network check. TestUrl=$TestUrl"

$ok1 = Test-Network
Start-Sleep -Seconds $FailCheckIntervalSeconds
$ok2 = Test-Network

if ($ok1 -or $ok2) {
    Write-Log "Network is healthy."
    exit 0
}

Write-Log "Network failed twice. Restarting Galaxy Lite."

foreach ($name in $ProcessNames) {
    try {
        $targets = Get-Process -Name $name -ErrorAction SilentlyContinue
        if ($targets) {
            $targets | Stop-Process -Force
            Write-Log "Stopped process: $name"
        }
        else {
            Write-Log "Process not running: $name"
        }
    }
    catch {
        Write-Log "Failed to stop process $name. Error=$($_.Exception.Message)"
    }
}

Start-Sleep -Seconds 5

try {
    if (-not (Test-Path -LiteralPath $ExePath)) {
        Write-Log "ExePath not found: $ExePath"
        exit 1
    }

    Start-Process -FilePath $ExePath
    Write-Log "Started Galaxy Lite: $ExePath"
}
catch {
    Write-Log "Failed to start Galaxy Lite. Error=$($_.Exception.Message)"
    exit 1
}

Start-Sleep -Seconds $RestartWaitSeconds

if (Test-Network) {
    Write-Log "Network recovered after restart."
    exit 0
}

Write-Log "Network still failed after restart. Manual action may be required."
exit 2
