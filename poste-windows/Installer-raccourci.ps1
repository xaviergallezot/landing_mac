# Crée l'icône « Projet MAC » sur le bureau. À lancer une seule fois (via Installer-raccourci.bat).
$script  = Join-Path $PSScriptRoot "Demarrer-projet.ps1"
$bureau  = [Environment]::GetFolderPath("Desktop")
$lnk     = Join-Path $bureau "Projet MAC.lnk"
$shell   = New-Object -ComObject WScript.Shell
$s = $shell.CreateShortcut($lnk)
$s.TargetPath       = "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe"
$s.Arguments        = "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$script`""
$s.WorkingDirectory = Split-Path -Parent $PSScriptRoot
$s.IconLocation     = "$env:SystemRoot\System32\imageres.dll,109"
$s.Description      = "Ouvre Claude, FileZilla et le terminal du projet, rangés sur l'écran"
$s.Save()
Write-Host "Icône créée : $lnk"
