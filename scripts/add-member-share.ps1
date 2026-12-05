<#
.SYNOPSIS
Add a new member to security group associated with a shared folder.

.DESCRIPTION
Receives a JSON payload from stdin,
grants a user RW or RO permissions for a shared folder
and returns a standardized LehanEOS response.
#>

param()
# ===================================================================
# Imports
# ===================================================================
. "C:\lehaneos\modules\Response.ps1"

# ===================================================================
# Input
# ===================================================================
$json = [Console]::In.ReadToEnd()
$request = $json | ConvertFrom-Json

# ===================================================================
# Variables
# ===================================================================


# ===================================================================
# Main
# ===================================================================

try{
    Add-ADGroupMember `
        -Identity $request.group_name `
        -Members $request.username

    $Message = "The user has been successfully added to the group"

    New-LehanEOSResponse `
        -status "success" `
        -code "SHARE_MEMBER_ADDED" `
        -message $Message`
        -data @{
            share_name = $request.share_name
            username = $request.username
            group_name = $request.group_name
        }

}
catch{
    New-LehanEOSResponse `
        -status "error" `
        -code "SHARE_MEMBER_ADDED_ERROR" `
        -message $_.Exception.Message`
        -data @{
            share_name = $request.share_name
            username = $request.username
            group_name = $request.group_name
        }
}