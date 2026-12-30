#!/usr/bin/env bash

set -o errexit
set -o nounset
set -o pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
source "${ROOT_DIR}/hack/lib/init.sh"

PACKAGE_NAMESPACE=${PACKAGE_NAMESPACE:-l2m-manage}
PACKAGE_REPOSITORY=${PACKAGE_REPOSITORY:-l2m-manage}
PACKAGE_ARCH=${PACKAGE_ARCH:-$(uname -m | sed 's/aarch64/arm64/' | sed 's/x86_64/amd64/')}
PACKAGE_TAG=${PACKAGE_TAG:-dev}
PACKAGE_WITH_CACHE=${PACKAGE_WITH_CACHE:-true}
PACKAGE_PUSH=${PACKAGE_PUSH:-false}

function pack() {
    if ! command -v docker &>/dev/null; then
        l2m_manage::log::fatal "Docker is not installed. Please install Docker to use this target."
        exit 1
    fi

    if ! docker buildx version &>/dev/null; then
        l2m_manage::log::fatal "Docker Buildx plugin is not available." \
            "Install it with the package manager, e.g. 'apt-get install docker-buildx-plugin' or 'yum install docker-buildx-plugin'," \
            "or drop the release binary into '/usr/local/lib/docker/cli-plugins/docker-buildx' and make it executable." \
            "See https://docs.docker.com/build/install-buildx/ for details."
    fi

    if ! docker buildx inspect --builder "l2m-manage" &>/dev/null; then
        l2m_manage::log::info "Creating new buildx builder 'l2m-manage'"
        docker run --rm --privileged tonistiigi/binfmt:qemu-v9.2.2-52 --uninstall qemu-*
        docker run --rm --privileged tonistiigi/binfmt:qemu-v9.2.2-52 --install all
        docker buildx create \
            --name "l2m-manage" \
            --driver "docker-container" \
            --driver-opt "network=host,default-load=true,env.BUILDKIT_STEP_LOG_MAX_SIZE=-1,env.BUILDKIT_STEP_LOG_MAX_SPEED=-1" \
            --buildkitd-flags "--allow-insecure-entitlement=security.insecure --allow-insecure-entitlement=network.host --oci-worker-net=host --oci-worker-gc-keepstorage=204800" \
            --bootstrap
    fi

    LABELS=("org.opencontainers.image.source=/help/contributing/" "org.opencontainers.image.version=main" "org.opencontainers.image.revision=$(git rev-parse HEAD 2>/dev/null || echo "unknown")" "org.opencontainers.image.created=$(date +"%Y-%m-%dT%H:%M:%S.%s")");
    TAG="${PACKAGE_NAMESPACE}/${PACKAGE_REPOSITORY}:${PACKAGE_TAG}"
    EXTRA_ARGS=()
	if [[ "${PACKAGE_WITH_CACHE}" == "true" ]]; then
		EXTRA_ARGS+=("--cache-from=type=registry,ref=l2m-manage/build-cache:l2m-manage-main")
	fi
	if [[ "${PACKAGE_PUSH}" == "true" ]]; then
		EXTRA_ARGS+=("--push")
	fi
	for label in "${LABELS[@]}"; do
		EXTRA_ARGS+=("--label" "${label}")
	done
    l2m_manage::log::info "Building '${TAG}' platform 'linux/${PACKAGE_ARCH}'"
    set -x
    docker buildx build \
        --pull \
        --allow network.host \
        --allow security.insecure \
        --builder "l2m-manage" \
        --platform "linux/${PACKAGE_ARCH}" \
        --tag "${TAG}" \
        --file "${ROOT_DIR}/pack/Dockerfile" \
        --ulimit nofile=65536:65536 \
        --shm-size 16G \
        --progress plain \
        --build-arg "GPUSTACK_RUNTIME_DOCKER_MIRRORED_NAME_FILTER_LABELS=$(printf "%s;" "${LABELS[@]}")" \
        --build-arg "GIT_COMMIT=${GIT_COMMIT}" \
        "${EXTRA_ARGS[@]}" \
        "${ROOT_DIR}"
    set +x
}

l2m_manage::log::info "+++ PACKAGE +++"
pack
l2m_manage::log::info "--- PACKAGE ---"

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
