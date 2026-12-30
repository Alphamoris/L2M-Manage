#!/usr/bin/env bash

set -o errexit
set -o nounset
set -o pipefail

unset CDPATH

# Set no_proxy for localhost if behind a proxy, otherwise,
# the connections to localhost in scripts will time out.
export no_proxy=127.0.0.1,localhost

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd -P)"

for file in "${ROOT_DIR}/hack/lib/"*; do
  if [[ -f "${file}" ]] && [[ "${file}" != *"init.sh" ]]; then
    # shellcheck disable=SC1090
    source "${file}"
  fi
done

l2m_manage::log::install_errexit
l2m_manage::version::get_version_vars

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
