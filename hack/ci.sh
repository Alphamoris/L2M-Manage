#!/usr/bin/env bash

set -o errexit
set -o nounset
set -o pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
source "${ROOT_DIR}/hack/lib/init.sh"

function ci() {
  make install "$@"
  make deps "$@"
  make lint "$@"
  make test "$@"
  SKIP_PREPARE_DEPENDENCIES=true make build "$@"
}

#
# main
#

l2m_manage::log::info "+++ CI +++"
ci "$@"
l2m_manage::log::info "--- CI ---"

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
