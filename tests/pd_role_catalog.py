from pathlib import Path

import pytest

from l2m_manage.schemas import role_images


def role_catalog() -> role_images.RoleImageCatalog:
    path = Path(__file__).with_name('fixtures') / 'pd_role_images.json'
    return role_images.RoleImageCatalog.model_validate_json(path.read_bytes())


@pytest.fixture
def use_test_role_catalog(monkeypatch):
    monkeypatch.setattr(role_images, 'embedded_role_images', role_catalog)

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
