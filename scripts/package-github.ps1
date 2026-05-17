# Copia ClassicUO + plugin in EffyAssistant\ClassicUO per distribuzione / GitHub.
param(
    [string] $SourceDist = "C:\Users\MennE\Desktop\ClassicUO-main\bin\dist",
    [string] $DestRoot = "C:\Users\MennE\Desktop\EffyAssistant\ClassicUO"
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path $SourceDist)) {
    throw "Cartella sorgente non trovata: $SourceDist (esegui prima build-naot.ps1)"
}

if (Test-Path $DestRoot) {
    Remove-Item -LiteralPath $DestRoot -Recurse -Force
}

New-Item -ItemType Directory -Force -Path $DestRoot | Out-Null

# Binari e runtime (tutto tranne settings.json e Data)
robocopy $SourceDist $DestRoot /E /XD "Data" /XF "settings.json" /NFL /NDL /NJH /NJS /nc /ns /np | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy root failed: $LASTEXITCODE" }

# Data\Client (configurazione client)
$clientSrc = Join-Path $SourceDist "Data\Client"
$clientDst = Join-Path $DestRoot "Data\Client"
if (Test-Path $clientSrc) {
    New-Item -ItemType Directory -Force -Path (Split-Path $clientDst) | Out-Null
    robocopy $clientSrc $clientDst /E /NFL /NDL /NJH /NJS /nc /ns /np | Out-Null
}

# Plugin ClassicAssist (senza profili utente, backup, log)
$assistSrc = Join-Path $SourceDist "Data\Plugins\ClassicAssist"
$assistDst = Join-Path $DestRoot "Data\Plugins\ClassicAssist"
if (Test-Path $assistSrc) {
    robocopy $assistSrc $assistDst /E `
        /XD "Backup" "Profiles" "Logs" "Screenshots" "UserData_Backup_20260423_192936" `
        /XF "*.log" "macros.db" "Assistant.json" "Hotkeys.json" "Skills.json" "Launcher.json" `
        /NFL /NDL /NJH /NJS /nc /ns /np | Out-Null
    # Config ClassicAssist neutra per nuovi utenti
    @'
{
  "LastProfile": "default"
}
'@ | Set-Content -Path (Join-Path $assistDst "Assistant.json") -Encoding UTF8
}

# Bridge EffyAssistant (sorgente + cartella plugin)
$repoRoot = Split-Path -Parent $PSScriptRoot
$bridgeSrc = Join-Path $repoRoot "ClassicUO_Plugin"
$effyPluginDst = Join-Path $DestRoot "Data\Plugins\EffyAssistant"
New-Item -ItemType Directory -Force -Path $effyPluginDst | Out-Null
Copy-Item -Path (Join-Path $bridgeSrc "EffyAssistantBridge.cs") -Destination $effyPluginDst -Force
Copy-Item -Path (Join-Path $bridgeSrc "README.txt") -Destination $effyPluginDst -Force -ErrorAction SilentlyContinue

# settings di esempio (nessuna password)
$example = @'
{
  "username": "",
  "password": "",
  "ip": "login.example.com",
  "port": 2593,
  "ignore_relay_ip": false,
  "ultimaonlinedirectory": "C:/Path/To/Ultima Online",
  "profilespath": "",
  "clientversion": "7.0.113",
  "lang": "ENU",
  "lastservernum": 1,
  "last_server_name": "",
  "fps": 60,
  "screen_scale": 1.0,
  "saveaccount": false,
  "autologin": false,
  "reconnect": false,
  "login_music": true,
  "login_music_volume": 70,
  "fixed_time_step": true,
  "run_mouse_in_separate_thread": true,
  "encryption": 0,
  "plugins": [
    "ClassicAssist/ClassicAssist.dll"
  ]
}
'@
$utf8 = New-Object System.Text.UTF8Encoding $false
[System.IO.File]::WriteAllText((Join-Path $DestRoot "settings.example.json"), $example.Trim(), $utf8)

Write-Host "OK: $DestRoot"
Write-Host "  - ClassicUO.exe + cuo.dll + runtime"
Write-Host "  - Data/Plugins/ClassicAssist"
Write-Host "  - Data/Plugins/EffyAssistant (sorgente bridge)"
Write-Host "  - settings.example.json (copia in settings.json e modifica)"
