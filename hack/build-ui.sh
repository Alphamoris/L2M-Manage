#!/usr/bin/env bash
set -o errexit
set -o nounset
set -o pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
source "${ROOT_DIR}/hack/lib/init.sh"

# Dependencies must already be prepared in ui/; this target never installs them.
command -v pnpm >/dev/null 2>&1 || l2m_manage::log::fatal "pnpm is required to build the console"
cd "${ROOT_DIR}"
pnpm --dir ui build
test -f ui/dist/index.html
mkdir -p l2m_manage/ui
# Replace only generated output, after a successful build.
find l2m_manage/ui -mindepth 1 -maxdepth 1 -exec rm -rf {} +
cp -a ui/dist/. l2m_manage/ui/
mkdir -p l2m_manage/ui/css l2m_manage/ui/js l2m_manage/ui/static
cp -a static/. l2m_manage/ui/static/
