@echo off
cd /d "%~dp0ClassicUO"
if not exist "ClassicUO.exe" (
    echo Manca ClassicUO.exe. Esegui scripts\package-github.ps1 dopo la build ClassicUO.
    pause
    exit /b 1
)
"ClassicUO.exe" --configura-plugin
