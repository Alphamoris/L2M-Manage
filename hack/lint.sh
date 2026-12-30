#!/usr/bin/env bash

set -o errexit
set -o nounset
set -o pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
source "${ROOT_DIR}/hack/lib/init.sh"

function lint() {
  local path="$1"

  l2m_manage::log::info "linting ${path}"
  uv run pre-commit run --all-files --show-diff-on-failure
}

#
# main
#

l2m_manage::log::info "+++ LINT +++"
lint "l2m-manage"
l2m_manage::log::info "--- LINT ---"

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
