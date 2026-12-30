# Set error handling
$ErrorActionPreference = "Stop"

# Get the root directory and third_party directory
$ROOT_DIR = Split-Path -Path $MyInvocation.MyCommand.Definition -Parent | Split-Path -Parent | Split-Path -Parent -Resolve

# Include the common functions
. "$ROOT_DIR/hack/lib/windows/init.ps1"

function Publish-Pypi {
    uv run twine check dist/*.whl
    uv run twine upload dist/*.whl
    if ($LASTEXITCODE -ne 0) {
        L2M Manage.Log.Fatal "twine upload failed."
    }
}

#
# main
#

L2M Manage.Log.Info "+++ Publish Pypi +++"
try {
    Publish-Pypi
}
catch {
    L2M Manage.Log.Fatal "failed to publish Pypi: $($_.Exception.Message)"
}
L2M Manage.Log.Info "--- Publish Pypi ---"

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
