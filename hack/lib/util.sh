#!/usr/bin/env bash


function l2m_manage::util::sed() {
  if ! sed -i "$@" >/dev/null 2>&1; then
    # back off none GNU sed
    sed -i "" "$@"
  fi
}

function l2m_manage::util::get_os_name() {
  # Support overriding by BUILD_OS for cross-building
  local os_name="${BUILD_OS:-}"
  if [[ -n "$os_name" ]]; then
    echo "$os_name" | tr '[:upper:]' '[:lower:]'
  else
    uname -s | tr '[:upper:]' '[:lower:]'
  fi
}

function l2m_manage::util::is_darwin() {
  [[ "$(l2m_manage::util::get_os_name)" == "darwin" ]]
}

function l2m_manage::util::is_linux() {
  [[ "$(l2m_manage::util::get_os_name)" == "linux" ]]
}

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
