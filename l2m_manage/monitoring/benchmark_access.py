"""Authorization shared by live Benchmark monitoring and archive replay."""

from l2m_manage.api.exceptions import ForbiddenException
from l2m_manage.api.tenant import assert_resource_visible
from l2m_manage.schemas.principals import OrgRole, PrincipalType


def require_benchmark_monitoring_user(ctx):
    if ctx is None or getattr(ctx.user, 'kind', None) == PrincipalType.SYSTEM:
        raise ForbiddenException(
            message='Benchmark monitoring requires a user principal'
        )
    ctx.assert_org_role(OrgRole.OWNER)


def assert_benchmark_monitoring_visible(ctx, benchmark):
    assert_resource_visible(ctx, benchmark, not_found_message='Benchmark not found')

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
