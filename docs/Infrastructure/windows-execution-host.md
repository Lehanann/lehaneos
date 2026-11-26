# Installation d'un hôte d'exécution Windows pour LehanEOS

## Objectif

Ce document décrit la préparation d'un serveur Windows pouvant être utilisé comme cible d'exécution par LehanEOS.

Une cible d'exécution LehanEOS permet :

- l'exécution de scripts PowerShell à distance ;
- l'automatisation d'opérations système ;
- l'administration Active Directory ;
- la gestion de partages collaboratifs ;
- l'automatisation future via Ansible.

Exemples :

```text
DC01
VM-RSAT
VM-SCRIPTS
FS01
GLPI01
```

---

# Architecture cible

```text
LehanEOS (Ubuntu)
        │
        │ SSH + Clé publique
        ▼
Execution Host Windows
        │
        ├── PowerShell 7
        ├── OpenSSH Server
        └── Scripts exécutés à distance
```

---

# Prérequis

- Windows Server 2022
- Serveur membre du domaine
- Connectivité réseau avec le serveur LehanEOS
- Compte de service Active Directory dédié

Exemple :

```text
LEHANEOS\svc-lehaneos-ps
```

---

# 1. Création du compte de service

Créer un compte AD dédié.

Exemple :

```text
LEHANEOS\svc-lehaneos-ps
```

Recommandations :

- mot de passe complexe ;
- compte dédié à LehanEOS ;
- pas d'appartenance aux groupes Administrateurs ;
- déléguer uniquement les permissions nécessaires.

---

# 2. Première connexion interactive

⚠️ Étape obligatoire.

Avant toute utilisation SSH, ouvrir une session Windows avec le compte :

```text
LEHANEOS\svc-lehaneos-ps
```

Cette première connexion permet :

- la création du profil utilisateur ;
- la création correcte du répertoire :

```text
C:\Users\svc-lehaneos-ps
```

Sans cette étape, OpenSSH peut rencontrer des problèmes avec :

```text
%USERPROFILE%\.ssh
```

## Retour d'expérience

Lors des tests LehanEOS, l'authentification par clé SSH a échoué tant que le compte de service n'avait jamais ouvert de session Windows.

La recréation du profil puis une première connexion interactive ont résolu le problème.

---

# 3. Installation de PowerShell 7

Vérifier si PowerShell 7 est installé :

```powershell
pwsh.exe -v
```

Validation :

```powershell
pwsh.exe -NoLogo -NoProfile
```

Recommandation :

Les scripts LehanEOS devront être exécutés avec :

```powershell
pwsh.exe -NoLogo -NoProfile
```

afin d'éviter tout effet de bord lié aux profils utilisateurs.

---

# 4. Installation d'OpenSSH Server

Vérifier la présence du package :

```powershell
Get-WindowsCapability -Online |
Where-Object Name -like 'OpenSSH.Server*'
```

Installation :

```powershell
Add-WindowsCapability `
    -online `
    -Name OpenSSH.Server~~~~0.0.1.0
```

---

# 5. Activation du service SSH

Démarrer le service :

```powershell
Start-Service sshd
```

Activer le démarrage automatique :
```powershell
Set-Service `
    -Name sshd `
    -StartupType Automatic
```

Validation :

```powershell
Get-Service sshd
```

Résultat attendu :

```text
Status : Running
```

---

# 6. Vérification du pare-feu

Contrôler les règles SSH :

```powershell
Get-NetFirewallRule -DisplayName "*SSH*"
```

---

# 7. Vérification de la configuration OpenSSH

Contrôler :

```powershell
Get-Content C:\ProgramData\ssh\sshd_config |
Select-String AuthorizedKeysFile
```

Résultat attendu :

```text
AuthorizedKeysFile .ssh/authorized_keys
AuthorizedKeysFile __PROGRAMDATA__/ssh/administrators_authorized_keys
```

Le compte de service ne doit pas être membre des Administrateurs locaux.

---

# 8. Génération de la clé SSH côté LehanEOS

Depuis Ubuntu :

```bash
ssh-keygen -t ed25519 -C ~/.ssh/lehaneos_ad
```

Résultat :

```text
~/.ssh/lehaneos_ad
~/.ssh/lehaneos_ad.pub
```

---

# 9. Déploiement de la clé publique

## Copie depuis Ubuntu

```bash
scp ~/.ssh/lehaneos_ad.pub svc-lehaneos-ps@vm-rsat:~
```

---

## Création du répertoire SSH

Depuis la session du compte de service :

```powershell
New-Item `
    -ItemType Directory `
    -Force `
    "$HOME\.ssh"
```

---

## Création du fichier authorized_keys

```powershell
Get-Content "$HOME\lehaneos_ad.pub" |
Set-Content "$HOME\.ssh\authorized_keys"
```

Vérification :

```powershell 
Get-Content "$HOME\.ssh\authorized_keys"
```

Exemple :

```text
ssh-ed25519 AAAACNzaC1lZDI1NTE5AAAA...
```

---

# 10. Redémarrage du service SSH

```powershell
Restart-Service sshd
```

---

# 11. Validation de l'authentification SSH
Depuis Ubuntu :

```bash
ssh -i ~/.ssh/lehaneos_ad \
    svc-lehaneos-ps@vm-rsat
```

Résultat attendu :

```text
Microsoft Windows [version ...]
```
sans demande de mot de passe.

---

# 12.Validation PowerShell

Test PowerShell :

```bash
ssh -i ~/.ssh/lehaneos_ad \
    svc-lehaneos-ps@vm-rsat \
    "pwsh.exe -NoLogo -NoProfile -Command Get-Date"
```

Validation de la version :

```bash
ssh -i ~/.ssh/lehaneos_ad \
    svc-lehaneos-ps@vm-rsat \
"pwsh.exe -NoLogo -NoProfile -Command '$PSVersionTable.PSVersion'"
```

---

# Dépannage

## Vérifier l'utilisateur

```powershell
whoami
```

Résultat attendu :

```text
lehaneos\svc-lehaneos_ps
```

---

## Vérifier le profil
```powershell
echo $HOME
```

Résultat attendu :
```text
C:\Users\svc-lehaneos-ps
```

---

## Vérifier authorized_keys

```powershell
Get-Content "$HOME\.ssh\authorized_keys"
```

---

## Vérifier les groupe

```powershell
whoami /groups
```

Le compte ne doit pas appartenir aux groupes Administrateurs

---

## Vérifier les journaux OpenSSH

```powershell
Get-WinEvent `
    -LogName "OpenSSH/Operational" `
    -MaxEvents 5
```

---

# Synchronisation horaire Active Directory

Le contrôleur de domaine principal (PDC Emulator) doit être synchronisé avec une source NTP externe.

Sur DC01 :

```powershell
w32tm /config `
  /manualpeerlist:"0.fr.pool.ntp.org 1.fr.pool.ntp.org time.cloudflare.com" `
  /syncfromflags:manual `
  /reliable:yes `
  /update

Restart-Service w32time

w32tm /resync /force
```

Validation :

```powershell
w32tm /query /status
```

La source ne doit plus être :

```text
Free-running System Clock
```

---

# Contrat minimal d'un Execution Host LehanEOS

Un serveur est considéré comme compatible LehanEOS lorsqu'il dispose :

- d'un compte de service dédié ;
- d'un profil utilisateur initialisé ;
- de PowerShell 7 ;
- d'OpenSSH Server ;
- d'une clé publique LehanEOS ;
- d'une synchronisation horaire correcte ;
- d'une connectivité SSH fonctionnelle.