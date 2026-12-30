"""The gpustack-operator dependency pin must track ``__operator_version__``.

The pin in ``Chart.yaml`` is the only thing that selects an l2m-manage version: the
l2m-manage chart keeps its ``version`` and ``appVersion`` equal and defaults its
image tag to ``v<appVersion>``, so nothing else in this chart names an l2m-manage
image. CI patches the pin from ``__operator_version__`` at release time, which
means a stale pin only shows up in a locally installed chart — exactly the case
that pairs an old l2m-manage with fresh templates. Asserting it here fails the
drift at review time instead.
"""

import importlib
import pathlib
import re

import pytest
import yaml

from l2m_manage import __operator_version__

CHART_YAML = (
    pathlib.Path(__file__).resolve().parents[2]
    / "charts"
    / "l2m-manage-chart"
    / "Chart.yaml"
)
DEPENDENCY_NAME = "gpustack-operator"


@pytest.fixture(scope="module")
def l2m_manage_dependency() -> dict:
    chart = yaml.safe_load(CHART_YAML.read_text())
    for dependency in chart.get("dependencies") or []:
        if dependency.get("name") == DEPENDENCY_NAME:
            return dependency
    pytest.fail(f"{DEPENDENCY_NAME} dependency missing from {CHART_YAML}")


def test_pinned_version_matches_l2m_manage_version(l2m_manage_dependency):
    # A Helm dependency version is SemVer, so the `v` prefix carried by
    # __operator_version__ is stripped rather than compared.
    assert l2m_manage_dependency["version"] == __operator_version__.lstrip("v"), (
        "Chart.yaml pins gpustack-operator "
        f"{l2m_manage_dependency['version']} but l2m_manage.__operator_version__ is "
        f"{__operator_version__}. Update the dependency version in "
        "charts/l2m-manage-chart/Chart.yaml (without the 'v' prefix)."
    )


def test_l2m_manage_is_gated_on_worker_enabled(l2m_manage_dependency):
    # The l2m-manage only exists to run worker workloads, so a server-only install
    # must not deploy it. Losing this condition would silently add an l2m-manage,
    # Kueue, NFD and the CSI drivers to every server-only release.
    assert l2m_manage_dependency.get("condition") == "worker.enabled"


def test_docker_build_default_matches_l2m_manage_version():
    dockerfile = CHART_YAML.parents[2] / "pack" / "Dockerfile"
    match = re.search(
        r"^ARG L2M_MANAGE_OPERATOR_VERSION=(\S+)$",
        dockerfile.read_text(),
        re.MULTILINE,
    )
    assert match is not None, "Dockerfile must pin the l2m-manage build stage"
    assert match.group(1) == __operator_version__


def test_exported_images_include_l2m_manage_model_delivery_dependencies():
    from gpustack_runtime.cmds import list_images

    importlib.import_module("l2m_manage.cmd.images")
    exported = {image.name for image in list_images()}

    assert {
        f"gpustack/gpustack-operator:{__operator_version__}",
        "gpustack/model-transfer:v0.1.2-cuda12.9",
        "gpustack/model-transfer:v0.1.2-rocm7.2",
        "gpustack/model-transfer:v0.1.2-cann9.3-a5",
        "gpustack/mirrored-modelexpress-server:v0.9.0",
    } <= exported

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
