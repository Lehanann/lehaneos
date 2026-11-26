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

param()
# ===================================================================
# Imports
# ===================================================================
Import-Module ActiveDirectory -ErrorAction Stop
. "C:\lehaneos\modules\Response.ps1"

# ===================================================================
# Input
# ===================================================================
$json = [Console]::In.ReadToEnd()
$request = $json | ConvertFrom-Json

# ===================================================================
# Variables
# ===================================================================
$DomainName = (Get-ADDomain).NetBIOSName

# ===================================================================
# Functions
# ===================================================================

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

    New-Item `
        -Path $FolderPath `
        -ItemType Directory `
        -ErrorAction Stop `
        | Out-Null
}

# -------------------------------------------------------------------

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

    Set-Acl `
        -Path $FolderPath `
        -AclObject $acl `
        -ErrorAction Stop
}

# -------------------------------------------------------------------

<#
.SYNOPSIS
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
        [string]$GroupRW,
        [string]$GroupRO,
        [string]$ShareOU,
        [string]$OwnerUsername,
        [string]$OwnerDisplayName,
        [string]$OwnerJob
    )

    New-ADGroup `
        -Name $GroupRW `
        -SamAccountName $GroupRW `
        -GroupCategory Security `
        -GroupScope Global `
        -Path $ShareOU `
        -Description "DisplayName: $OwnerDisplayName, Owner: $OwnerUsername, Job: $OwnerJob" `
        -ErrorAction Stop

    New-ADGroup `
        -Name $GroupRO `
        -SamAccountName $GroupRO `
        -GroupCategory Security `
        -GroupScope Global `
        -Path $ShareOU `
        -Description "DisplayName: $OwnerDisplayName, Owner: $OwnerUsername, Job: $OwnerJob" `
        -ErrorAction Stop


}

function Set-SharedFolderPermissions{
    param(
        [string]$FolderPath,
        [string]$GroupRW,
        [string]$GroupRO
    )

    # Nettoyer héritage AVANT de poser des ACL
    icacls $FolderPath /inheritance:r | Out-Null

    # Supprimer Domain Users si présent
    icacls $FolderPath /remove "$DomainName\Domain Users" | Out-Null

    # Ajouter sécurité classique
    icacls $FolderPath /grant "SYSTEM:(OI)(CI)F" | Out-Null
    icacls $FolderPath /grant "BUILTIN\Administrators:(OI)(CI)F" | Out-Null

    # Ajouter groupes
    icacls $FolderPath /grant "$DomainName\${GroupRW}:(OI)(CI)M" | Out-Null
    icacls $FolderPath /grant "$DomainName\${GroupRO}:(OI)(CI)R" | Out-Null
}

function Add-MembersSharedGroup{
    param(
        [string[]]$Members,
        [string]$Group
    )

    foreach ($member in $members){
        Add-ADGroupMember `
            -Identity $Group `
            -Members $member `
            -ErrorAction Stop
    }

}


# ===================================================================
# Main
# ===================================================================
try {
    New-SharedFolder `
        -FolderPath $request.directory_path

    Disable-Inherit `
        -FolderPath $request.directory_path

    New-SharedFolderGroup `
        -GroupRW $request.group_rw `
        -GroupRO $request.group_ro `
        -OwnerUsername $request.owner_username `
        -OwnerDisplayName $request.owner_display_name `
        -OwnerJob $request.owner_job `
        -ShareOU $request.groups_ou_dn

    Set-SharedFolderPermissions `
        -FolderPath $request.directory_path `
        -GroupRW $request.group_rw `
        -GroupRO $request.group_ro

    Add-MembersSharedGroup `
        -Members $request.members_rw `
        -Group $request.group_rw

    Add-MembersSharedGroup `
        -Members $request.members_ro `
        -Group $request.group_ro

    $Message = "Share successfully created"
# ===================================================================
# Response
# ===================================================================
    New-LehanEOSResponse `
        -status "success" `
        -Code "SHARE_CREATED" `
        -message $Message `
        -data @{
            share = $request.name
            group_rw = $request.group_rw
            group_ro = $request.group_ro
            directory = $request.directory_path
        }
}
catch{

    New-LehanEOSResponse `
        -status "error" `
        -Code "SHARED_CREATION_ERROR" `
        -message $_.Exception.Message `
        -data @{
            share = $request.name
            group_rw = $request.group_rw
            group_ro = $request.group_ro
            directory = $request.directory_path
        }
}