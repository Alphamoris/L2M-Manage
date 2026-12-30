"""Platform usage dashboard with a common, edition-independent contract."""

from typing import Annotated

from fastapi import APIRouter, Query, Request

from l2m_manage.api.tenant import resolve_tenant_context
from l2m_manage.schemas.dashboard_overview import DashboardOverview, DashboardQuery
from l2m_manage.server.dashboard_overview import get_overview
from l2m_manage.server.deps import CurrentUserDep, SessionDep

router = APIRouter()


@router.get('/overview', response_model=DashboardOverview)
async def overview(
    session: SessionDep,
    user: CurrentUserDep,
    request: Request,
    query: Annotated[DashboardQuery, Query()],
) -> DashboardOverview:
    ctx = await resolve_tenant_context(
        request,
        user,
        x_organization_id=request.headers.get('X-Organization-Id'),
    )
    return await get_overview(session, ctx, query.period, query.cluster_id)

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
