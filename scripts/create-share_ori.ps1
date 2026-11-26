<#
.SYNOPSIS
    Create a shared folder
.DESCRIPTION
    Create a shared folder, create in Active directory securities groups associated RO and RW, apply rights on shared folder.
.NOTES
    Author: Yohan Grondin
    version: 1.0
.EXAMPLE
    create-share projet
#>
param (
    [string]$Sharename
)

Import-Module ActiveDirectory

$FOLDERNAME = $Sharename.ToUpper()
$BASE_PATH = "\\DC01.lehaneos.lan\PARTAGES\$FOLDERNAME"
$DOMAIN = "lehaneos"

<#
.SYNOPSIS
    Disable inherit rights on folder.
.DESCRIPTION
    A longer description of the function, its purpose, common use cases, etc.
.NOTES

#>
function Disable-Inherit {
    param([string]$FolderPath)

    $acl = Get-Acl $FolderPath
    $acl.SetAccessRuleProtection($true, $false)
    # true  = désactive héritage
    # false = supprime les droits hérités

    Set-Acl -Path $FolderPath -AclObject $acl
}

<#
.SYNOPSIS
    A short one-line action-based description, e.g. 'Tests if a function is valid'
.DESCRIPTION
    A longer description of the function, its purpose, common use cases, etc.
.PARAMETER

.NOTES
    Information or caveats about the function e.g. 'This function is not supported in Linux'
.EXAMPLE
#>
function New-SharedFolder {
    param ([string]$FolderPath)

    if (Test-Path $FolderPath) {
        throw "The directory already exists: $FolderPath"
    }

    New-Item -Path $FolderPath -ItemType Directory -ErrorAction Stop | Out-Null
}

<#
.SYNOPSYS
    Create news Groups to shared folder.
.DESCRIPTION
    Creating news groups to shared folder with readonly and read/write security group into Active directory.
.PARAMETER


.EXAMPLE


.NOTES
    Auteur: Yohan Grondin
    Date: 2026-06-29
#>
function New-SharedFolderGroup {
    param(
        [string]$FolderName,
        [string]$FolderPath,
        [string]$Domain
    )

    $OUPath = "OU=PARTAGES,OU=LehanEOS_France,DC=lehaneos,DC=lan"
    # Sécurité : vérifier que le dossier existe
    if (-not (Test-Path $FolderPath -PathType Container)) {
        throw "Le dossier n'existe pas : $FolderPath"
    }

    $GroupRW = "GG_${FolderName}_RW"
    $GroupRO = "GG_${FolderName}_RO"

    if (Get-ADGroup -Filter "Name -eq '$GroupRW'") {
        throw "The group $GroupRW already exists"
    }

    if (Get-ADGroup -Filter "Name -eq '$GroupRO'") {
        throw "The group $GroupRO already exists"
    }

    New-ADGroup -Name $GroupRW -SamAccountName $GroupRW -GroupCategory Security -GroupScope Global -Path $OUPath -ErrorAction Stop
    New-ADGroup -Name $GroupRO -SamAccountName $GroupRO -GroupCategory Security -GroupScope Global -Path $OUPath -ErrorAction Stop

    # Nettoyer héritage AVANT de poser des ACL
    icacls $FolderPath /inheritance:r | Out-Null

    # Supprimer Domain Users si présent
    icacls $FolderPath /remove "$Domain\Domain Users" | Out-Null

    # Ajouter sécurité classique
    icacls $FolderPath /grant "SYSTEM:(OI)(CI)F" | Out-Null
    icacls $FolderPath /grant "Administrators:(OI)(CI)F" | Out-Null

    # Ajouter groupes
    icacls $FolderPath /grant "$Domain\${GroupRW}:(OI)(CI)M" | Out-Null
    icacls $FolderPath /grant "$Domain\${GroupRO}:(OI)(CI)R" | Out-Null
}

try {
    New-SharedFolder -FolderPath $BASE_PATH
    Disable-Inherit -FolderPath $BASE_PATH
    New-SharedFolderGroup -FolderName $FOLDERNAME -FolderPath $BASE_PATH -Domain $DOMAIN

    @{
        status = "success"
        message = "Folder and groups created successfully"
        path = $BASE_PATH
    } | ConvertTo-Json -Compress
}
catch {
    @{
        status = "error"
        message = $_.Exception.Message
    } | ConvertTo-Json -Compress
}
