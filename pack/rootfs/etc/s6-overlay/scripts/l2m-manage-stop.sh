#!/command/with-contenv /bin/bash
# shellcheck shell=bash
# shellcheck disable=SC1091,SC1090

SCRIPT_ROOT=/etc/s6-overlay/scripts
source "$SCRIPT_ROOT/base.sh"

stopL2MManageServer "${L2M_MANAGE_RUN_DIR}/server.pid" "${L2M_MANAGE_STOP_WAIT_SECONDS:-5}"

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
