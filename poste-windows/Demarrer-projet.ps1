<#
  Démarrer le projet Method Acting Center : ouvre et range trois fenêtres.
    - en haut à gauche  : Claude
    - en haut à droite  : FileZilla
    - en bas à gauche   : PowerShell, placé dans le dossier du projet
    - en bas à droite   : l'Explorateur de fichiers, ouvert sur newsite\dist (le dossier à envoyer par FTP)
  Si une application est déjà ouverte, elle n'est pas relancée : elle est seulement replacée.
  Lancement : double-clic sur l'icône « Projet MAC » du bureau (créée par Installer-raccourci.bat).
#>
param(
  [string]$Projet = "",          # dossier du projet ; par défaut, le dossier parent de ce script
  [double]$PartHaut = 0.62       # part de la hauteur de l'écran pour la rangée du haut (Claude + FileZilla)
)

$ErrorActionPreference = "Stop"
if (-not $Projet) { $Projet = Split-Path -Parent $PSScriptRoot }
if (-not (Test-Path $Projet)) { $Projet = "D:\Projets IT\landing_mac" }

Add-Type -AssemblyName System.Windows.Forms
Add-Type @"
using System;
using System.Text;
using System.Runtime.InteropServices;
public static class Fenetres {
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int cmd);
  [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr h, int x, int y, int w, int hgt, bool repaint);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int attr, out RECT r, int size);
  // Marges invisibles (bordures de redimensionnement de Windows 10/11) : écart entre le rectangle
  // de la fenêtre et son cadre réellement visible. Renvoie gauche, haut, droite, bas.
  public static int[] Marges(IntPtr h) {
    RECT w, f;
    if (!GetWindowRect(h, out w)) return new int[] {0, 0, 0, 0};
    if (DwmGetWindowAttribute(h, 9, out f, Marshal.SizeOf(typeof(RECT))) != 0) return new int[] {0, 0, 0, 0};
    return new int[] { f.Left - w.Left, f.Top - w.Top, w.Right - f.Right, w.Bottom - f.Bottom };
  }
  public delegate bool EnumProc(IntPtr h, IntPtr p);
  [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc cb, IntPtr p);
  public static IntPtr ParTitre(string titre) {
    IntPtr trouve = IntPtr.Zero;
    EnumWindows(delegate (IntPtr h, IntPtr p) {
      if (!IsWindowVisible(h)) return true;
      var sb = new StringBuilder(512); GetWindowText(h, sb, 512);
      if (sb.ToString().Contains(titre)) { trouve = h; return false; }
      return true;
    }, IntPtr.Zero);
    return trouve;
  }
}
"@
[void][Fenetres]::SetProcessDPIAware()   # coordonnées en vrais pixels, même avec un zoom d'affichage Windows

function Trouver-Exe([string[]]$chemins) {
  foreach ($c in $chemins) { if ($c -and (Test-Path $c)) { return $c } }
  return $null
}
function Lancer([string]$nom, [string[]]$chemins, [string]$nomMenuDemarrer) {
  $exe = Trouver-Exe $chemins
  if ($exe) { Start-Process -FilePath $exe; return }
  # repli : application installée depuis le Microsoft Store ou ailleurs, retrouvée par le menu Démarrer
  $app = Get-StartApps | Where-Object { $_.Name -like $nomMenuDemarrer } | Select-Object -First 1
  if ($app) { Start-Process ("shell:AppsFolder\" + $app.AppID); return }
  Write-Warning "$nom introuvable : ouvrez-le à la main, il sera rangé s'il apparaît dans les 40 secondes."
}
function Attendre-Fenetre([string[]]$processus, [int]$secondes = 40) {
  $fin = (Get-Date).AddSeconds($secondes)
  while ((Get-Date) -lt $fin) {
    $p = Get-Process -Name $processus -ErrorAction SilentlyContinue |
         Where-Object { $_.MainWindowHandle -ne [IntPtr]::Zero } | Select-Object -First 1
    if ($p) { return $p.MainWindowHandle }
    Start-Sleep -Milliseconds 500
  }
  return [IntPtr]::Zero
}
function Attendre-Titre([string]$titre, [int]$secondes = 20) {
  $fin = (Get-Date).AddSeconds($secondes)
  while ((Get-Date) -lt $fin) {
    $h = [Fenetres]::ParTitre($titre)
    if ($h -ne [IntPtr]::Zero) { return $h }
    Start-Sleep -Milliseconds 400
  }
  return [IntPtr]::Zero
}
function Explorateur-Sur([string]$chemin) {
  # fenêtre de l'Explorateur déjà ouverte sur ce dossier ? (via Shell.Application, plus fiable que le titre)
  try {
    foreach ($w in (New-Object -ComObject Shell.Application).Windows()) {
      try { if ($w.Document.Folder.Self.Path -eq $chemin) { return [IntPtr]$w.HWND } } catch {}
    }
  } catch {}
  return [IntPtr]::Zero
}
function Attendre-Explorateur([string]$chemin, [int]$secondes = 15) {
  $fin = (Get-Date).AddSeconds($secondes)
  while ((Get-Date) -lt $fin) {
    $h = Explorateur-Sur $chemin
    if ($h -ne [IntPtr]::Zero) { return $h }
    Start-Sleep -Milliseconds 400
  }
  return [IntPtr]::Zero
}
function Placer([IntPtr]$h, [int]$x, [int]$y, [int]$l, [int]$ht) {
  if ($h -eq [IntPtr]::Zero) { return }
  [void][Fenetres]::ShowWindow($h, 9)          # 9 = restaurer (sort du plein écran / de la réduction)
  Start-Sleep -Milliseconds 150
  [void][Fenetres]::MoveWindow($h, $x, $y, $l, $ht, $true)
  Start-Sleep -Milliseconds 150
  # On agrandit la fenêtre de ses bordures invisibles pour que les cadres visibles se touchent, sans espace.
  $m = [Fenetres]::Marges($h)
  if (($m[0] + $m[1] + $m[2] + $m[3]) -gt 0) {
    [void][Fenetres]::MoveWindow($h, ($x - $m[0]), ($y - $m[1]), ($l + $m[0] + $m[2]), ($ht + $m[1] + $m[3]), $true)
  }
}

# ---- 1. Claude ----
if (-not (Get-Process -Name "claude" -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne [IntPtr]::Zero })) {
  Lancer "Claude" @("$env:LOCALAPPDATA\AnthropicClaude\claude.exe", "$env:LOCALAPPDATA\Programs\Claude\Claude.exe") "Claude*"
}
# ---- 2. FileZilla ----
if (-not (Get-Process -Name "filezilla" -ErrorAction SilentlyContinue)) {
  Lancer "FileZilla" @("$env:ProgramFiles\FileZilla FTP Client\filezilla.exe", "${env:ProgramFiles(x86)}\FileZilla FTP Client\filezilla.exe") "FileZilla*"
}
# ---- 3. Terminal PowerShell dans le dossier du projet (titre unique pour le retrouver) ----
$titre = "Projet MAC - terminal"
if ([Fenetres]::ParTitre($titre) -eq [IntPtr]::Zero) {
  $cmd = "`$Host.UI.RawUI.WindowTitle = '$titre'; Set-Location -LiteralPath '$($Projet.Replace("'", "''"))'"
  Start-Process -FilePath "powershell.exe" -ArgumentList @("-NoExit", "-NoLogo", "-Command", $cmd) -WorkingDirectory $Projet
}

# ---- 4. Explorateur de fichiers sur newsite\dist ----
$dist = Join-Path $Projet "newsite\dist"
if (-not (Test-Path $dist)) { $dist = Join-Path $Projet "newsite" }
$dist = (Resolve-Path -LiteralPath $dist).Path
if ((Explorateur-Sur $dist) -eq [IntPtr]::Zero) { Start-Process -FilePath "explorer.exe" -ArgumentList ('"' + $dist + '"') }

# ---- Rangement : en haut Claude | FileZilla, en bas terminal | Explorateur ----
$zone = [System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea
$hautH = [int]($zone.Height * $PartHaut); $demi = [int]($zone.Width / 2)

$hClaude   = Attendre-Fenetre @("claude")
$hFileZilla = Attendre-Fenetre @("filezilla")
$hTerminal  = Attendre-Titre $titre
$hExplorateur = Attendre-Explorateur $dist

Placer $hClaude    $zone.X             $zone.Y              $demi                 $hautH
Placer $hFileZilla ($zone.X + $demi)   $zone.Y              ($zone.Width - $demi) $hautH
Placer $hTerminal    $zone.X           ($zone.Y + $hautH)   $demi                 ($zone.Height - $hautH)
Placer $hExplorateur ($zone.X + $demi) ($zone.Y + $hautH)   ($zone.Width - $demi) ($zone.Height - $hautH)
if ($hTerminal -ne [IntPtr]::Zero) { [void][Fenetres]::SetForegroundWindow($hTerminal) }
