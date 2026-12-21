# Démarrer le projet en un clic (Windows)

Ce dossier n'est pas déployé sur le site : il sert seulement sur votre PC.

## Installation (une seule fois)

Double-cliquez sur `Installer-raccourci.bat`. Une icône **Projet MAC** apparaît sur le bureau.

## Utilisation

Double-cliquez sur **Projet MAC**. Le script :
1. ouvre **Claude**, en haut à gauche de l'écran ;
2. ouvre **FileZilla**, en haut à droite ;
3. ouvre **Windows PowerShell** dans le dossier du projet (`PS D:\Projets IT\landing_mac>`), en bas à gauche ;
4. ouvre l'**Explorateur de fichiers** sur `newsite\dist` (le dossier à envoyer par FTP), en bas à droite.

Une application déjà ouverte n'est pas relancée : elle est seulement replacée. Un nouveau clic remet donc tout en ordre.

## Réglages

- La rangée du haut occupe 62 % de la hauteur de l'écran. Pour changer, modifiez `$PartHaut` en haut de
  `Demarrer-projet.ps1` (par exemple `0.5` pour moitié-moitié).
- Le dossier du projet est celui qui contient `poste-windows`. Si vous déplacez le projet, relancez
  `Installer-raccourci.bat`.
- Les fenêtres se rangent sur l'écran principal.

## Si une application ne s'ouvre pas

Le script cherche Claude et FileZilla dans leurs dossiers d'installation habituels, puis dans le menu Démarrer.
Si l'une des deux reste introuvable, ouvrez-la à la main dans les 40 secondes : elle sera rangée quand même.
