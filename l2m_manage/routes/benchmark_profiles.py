from fastapi import APIRouter
from l2m_manage.server.deps import CurrentUserDep
from l2m_manage.utils.compat_importlib import pkg_resources
import yaml


router = APIRouter()


@router.get("/default-config")
async def get_default_profiles_config(user: CurrentUserDep):
    builtin_profiles_config_path = get_builtin_profiles_config_file_path()
    with open(builtin_profiles_config_path, "r") as f:
        return yaml.safe_load(f)


def get_builtin_profiles_config_file_path() -> str:
    profiles_config_file_name = "profiles_config.yaml"
    profiles_config_file_path = str(
        pkg_resources.files("l2m_manage.assets.profiles_config").joinpath(
            profiles_config_file_name
        )
    )
    return profiles_config_file_path

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
