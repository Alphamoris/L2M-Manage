from l2m_manage.utils.api_keys import get_masked_api_key_value


def test_get_masked_api_key_value_shows_access_key_prefix():
    assert get_masked_api_key_value("abcd1234") == "l2m_manage_abcd***"


def test_get_masked_api_key_value_handles_short_access_key():
    assert get_masked_api_key_value("abcd") == "l2m_manage_***"


def test_get_masked_api_key_value_handles_custom_key():
    assert get_masked_api_key_value("abcd1234", is_custom=True) == "Custom API Key"

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
