import pytest

from l2m_manage.api.exceptions import BadRequestException
from l2m_manage.routes import debug


def test_memory_profile_explains_how_to_enable_tracing(monkeypatch):
    monkeypatch.setattr(debug.tracemalloc, "is_tracing", lambda: False)
    with pytest.raises(BadRequestException) as exc:
        debug.get_memory_profile()
    assert "L2M_MANAGE_DEBUG_ENABLE_TRACEMALLOC=true" in exc.value.message
    assert "restart" in exc.value.message

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
