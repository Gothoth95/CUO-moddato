@echo off
cd /d "%~dp0ClassicUO"
if not exist "settings.json" (
    if exist "settings.example.json" (
        copy /Y "settings.example.json" "settings.json" >nul
        echo Creato settings.json da esempio. Modifica ultimaonlinedirectory e server prima di giocare.
        pause
    )
)
start "" "ClassicUO.exe"
