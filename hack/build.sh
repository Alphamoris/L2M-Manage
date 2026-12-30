#!/usr/bin/env bash

set -o errexit
set -o nounset
set -o pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
source "${ROOT_DIR}/hack/lib/init.sh"

function build() {
  uv build
}

function prepare_dependencies() {
  if [[ "${SKIP_PREPARE_DEPENDENCIES:-false}" == "true" ]]; then
    l2m_manage::log::info "skipping dependency preparation"
    return
  fi
  DEPS_ONLY=true bash "${ROOT_DIR}/hack/install.sh"
}

function set_version() {
  local version_file="${ROOT_DIR}/l2m_manage/__init__.py"
  local pyproject_file="${ROOT_DIR}/pyproject.toml"
  local git_commit="${GIT_COMMIT:-HEAD}"
  local git_commit_short="${git_commit:0:7}"

  l2m_manage::log::info "setting version to $GIT_VERSION"
  l2m_manage::log::info "setting git commit to $git_commit_short"

  # Replace the __version__ variable in the __init__.py file
  l2m_manage::util::sed "s/__version__ = .*/__version__ = '${GIT_VERSION}'/" "${version_file}"
  l2m_manage::util::sed "s/__git_commit__ = .*/__git_commit__ = '${git_commit_short}'/" "${version_file}"

  # Update the version in pyproject.toml
  l2m_manage::util::sed "s/^version = .*/version = \"${GIT_VERSION}\"/" "${pyproject_file}"
}

function restore_version_file() {
  cp "${VERSION_BACKUP_DIR}/__init__.py" "${ROOT_DIR}/l2m_manage/__init__.py"
  cp "${VERSION_BACKUP_DIR}/pyproject.toml" "${ROOT_DIR}/pyproject.toml"
  rm -rf "${VERSION_BACKUP_DIR}"
}

#
# main
#

l2m_manage::log::info "+++ BUILD +++"
prepare_dependencies
VERSION_BACKUP_DIR=$(mktemp -d)
cp "${ROOT_DIR}/l2m_manage/__init__.py" "${VERSION_BACKUP_DIR}/__init__.py"
cp "${ROOT_DIR}/pyproject.toml" "${VERSION_BACKUP_DIR}/pyproject.toml"
trap restore_version_file EXIT
set_version
build
l2m_manage::log::info "--- BUILD ---"

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
