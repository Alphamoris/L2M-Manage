from fastapi import FastAPI
import pytest

from l2m_manage.api.exceptions import register_handlers
from l2m_manage.routes.routes import management_router


@pytest.fixture(scope="session")
def management_app():
    app = FastAPI()
    register_handlers(app)
    app.include_router(management_router)
    return app

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
