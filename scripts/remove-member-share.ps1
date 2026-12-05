<#
.SYNOPSIS
Remove a user from a security group associated with a shared folder

.DESCRIPTION
Receives a JSON payload from stdin,
Remove a user from a security group associated with a shared folder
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
    Remove-ADGroupMember `
        -Identity $request.group_name `
        -Members $request.username `
        -Confirm:$false

    $Message = "The user has been successfully removed from the group"

    New-LehanEOSResponse `
        -status "success" `
        -code "SHARE_MEMBER_REMOVED" `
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
        -code "SHARE_MEMBER_REMOVED_ERROR" `
        -message $_.Exception.Message`
        -data @{
            share_name = $request.share_name
            username = $request.username
            group_name = $request.group_name
        }
}

