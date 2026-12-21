@echo off
rem Cree l icone "Projet MAC" sur le bureau (a lancer une seule fois).
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Installer-raccourci.ps1"
pause
