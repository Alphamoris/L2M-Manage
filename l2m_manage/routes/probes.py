from fastapi import APIRouter
from fastapi.responses import JSONResponse

from l2m_manage.extension import resolve_version_info
from l2m_manage.server import db

# For processes that keep working without a database: workers have none, and
# usage-ingest buffers its reports until the database is back.
router = APIRouter()
# For the API server, which can hardly serve a request without its database.
server_router = APIRouter()


@router.get("/healthz")
@server_router.get("/healthz")
async def healthz():
    return "ok"


@router.get("/readyz")
async def readyz():
    return "ok"


@server_router.get(
    "/readyz",
    name="readyz",
    responses={503: {"description": "The database is unreachable"}},
)
async def server_readyz():
    if db.readiness is None or not await db.readiness.check():
        return JSONResponse(status_code=503, content="database unreachable")
    return "ok"


@router.get("/version")
@server_router.get("/version")
async def version():
    version, git_commit = resolve_version_info()
    return {"version": version, "git_commit": git_commit}

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
