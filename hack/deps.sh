#!/usr/bin/env bash

set -o errexit
set -o nounset
set -o pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
source "${ROOT_DIR}/hack/lib/init.sh"

function deps() {
  uv sync --all-packages
  uv lock
  uv tree
}

#
# main
#

l2m_manage::log::info "+++ DEPS +++"
deps
l2m_manage::log::info "--- DEPS ---"

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
