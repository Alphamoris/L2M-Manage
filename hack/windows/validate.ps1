$ErrorActionPreference = "Stop"

# Get the root directory and third_party directory
$ROOT_DIR = Split-Path -Path $MyInvocation.MyCommand.Definition -Parent | Split-Path -Parent | Split-Path -Parent -Resolve

# Include the common functions
. "$ROOT_DIR/hack/lib/windows/init.ps1"

function Validate {
    param (
        [string]$file
    )

    # Generate the current checksum
    $currentChecksum = Get-FileHash -Path $file -Algorithm SHA256
    $generatedChecksumFile = "${file}.generated.sha256sum"
    $currentChecksum.Hash | Out-File -FilePath $generatedChecksumFile

    # Compare with the expected checksum
    $expectedChecksumFile = "${file}.sha256sum"
    $expectedChecksum = Get-Content -Path $expectedChecksumFile

    if ($currentChecksum.Hash -eq $expectedChecksum.Trim()) {
        L2M Manage.Log.Info "Checksums match."
        Remove-Item -Path $generatedChecksumFile
    }
    else {
        L2M Manage.Log.Fatal "Checksums do not match!`nPlease run 'Get-FileHash -Path install.ps1 -Algorithm SHA256 | Select -ExpandProperty Hash > install.ps1.sha256sum' to update the checksum."
    }
}

#
# main
#

L2M Manage.Log.Info "+++ VALIDATE +++"
try {
    Validate -file "install.ps1"
}
catch {
    L2M Manage.Log.Fatal "failed to test: $($_.Exception.Message)"
}
L2M Manage.Log.Info "--- VALIDATE ---"

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
