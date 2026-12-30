$ErrorActionPreference = "Stop"

# Get the root directory and third_party directory
$ROOT_DIR = Split-Path -Path $MyInvocation.MyCommand.Definition -Parent | Split-Path -Parent | Split-Path -Parent -Resolve

# Include the common functions
. "$ROOT_DIR/hack/lib/windows/init.ps1"

function Generate {
    uv run gen
    if ($LASTEXITCODE -ne 0) {
        L2M Manage.Log.Fatal "failed to run uv run gen."
    }
}

#
# main
#

L2M Manage.Log.Info "+++ GENERATE +++"
try {
    Generate
} catch {
    L2M Manage.Log.Fatal "failed to generate: $($_.Exception.Message)"
}
L2M Manage.Log.Info "--- GENERATE ---"

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
