@echo off
REM Configura i plugin PRIMA di giocare (non dal menu Opzioni in-game).
cd /d "%~dp0"
if exist "ClassicUO.exe" (
    "ClassicUO.exe" --configura-plugin
    exit /b 0
)
if exist "bin\dist\ClassicUO.exe" (
    cd /d "%~dp0bin\dist"
    "ClassicUO.exe" --configura-plugin
    exit /b 0
)
if exist "..\bin\dist\ClassicUO.exe" (
    cd /d "%~dp0..\bin\dist"
    "ClassicUO.exe" --configura-plugin
    exit /b 0
) else (
    echo Non trovo ClassicUO.exe in questa cartella.
    echo Copia questo file nella cartella di installazione accanto a ClassicUO.exe
    pause
)
