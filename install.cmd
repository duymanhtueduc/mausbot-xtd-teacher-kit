@echo off
chcp 65001 >nul
echo ========================================================
echo   KICH HOAT CAI DAT MAUSBOT TEACHER KIT
echo ========================================================
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1"
if %errorlevel% neq 0 (
    echo.
    echo [LOI] Co van de xay ra trong qua trinh cai dat. Vui long kiem tra file log tai %%LOCALAPPDATA%%\MausBotTeacherKit\install.log
    pause
    exit /b %errorlevel%
)
echo.
echo [THANH CONG] Cai dat hoan tat!
pause
