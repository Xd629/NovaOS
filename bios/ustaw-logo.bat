@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "VBM=%ProgramFiles%\Oracle\VirtualBox\VBoxManage.exe"
if not exist "%VBM%" (echo Nie znaleziono VirtualBoxa. & pause & exit /b)
echo Twoje maszyny:
"%VBM%" list vms
echo.
set /p VM=Wpisz nazwe maszyny (np. NovaOS3): 
"%VBM%" modifyvm "%VM%" --bios-logo-image-path "%~dp0novaos-bios.bmp" --bios-logo-fade-in on --bios-logo-fade-out on --bios-logo-display-time 2500
if errorlevel 1 (
  "%VBM%" modifyvm "%VM%" --bioslogoimagepath "%~dp0novaos-bios.bmp" --bioslogofadein on --bioslogofadeout on --bioslogodisplaytime 2500
)
echo.
echo Gotowe! Logo NovaOS pokaze sie przy starcie maszyny "%VM%".
echo (maszyna musi byc wylaczona, a pliku novaos-bios.bmp nie przenos)
pause
