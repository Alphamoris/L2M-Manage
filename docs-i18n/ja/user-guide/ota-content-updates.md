# Content updates

L2M Manage ships a bundled catalog and inference backend definitions. Automatic
remote content refresh is disabled until an administrator sets
`L2M_MANAGE_OTA_SERVER_URL` (or `ota_server_url` in server configuration) to an
endpoint they control. The endpoint must implement the content index and document
format used by `l2m_manage/server/sources/probe.py`.

Custom catalog and backend URL sources remain available from the console.
Configure their refresh interval explicitly. A missing update service leaves
bundled content available.

Application release checks are disabled unless `L2M_MANAGE_UPDATE_CHECK_URL` is
configured. That endpoint returns JSON with a `latest_version` field. Build and
deploy new L2M Manage releases from this repository using your own registry.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
