# L2M Manage development

The Python distribution is `l2m-manage`, its CLI is `l2m-manage`, and its import
package is `l2m_manage`. Keep the standard-library `operator` module available.
The console source is in `ui/`; generated console assets belong in `l2m_manage/ui/`.

Use Python 3.11 or 3.12. Match surrounding code and preserve tenant isolation and
API authorization. Keep external dependency package names, Kubernetes CRD groups,
and gateway plugin protocols intact. See `NOTICE` for retained license notices.

Format Python with Black (line length 88, skip string normalization) and lint with
Flake8 using `.flake8`. Generated clients come from `l2m_manage/codegen/`.
Keep tests alongside their owner under `tests/`. Run focused tests with
`uv run --no-sync pytest <paths>` and the console tests from `ui/` when dependencies
are available. Do not install dependencies unless requested.

Build the checked-in console with `make build-ui`, then create the Python wheel
with `uv build`. Console dependencies must already be prepared. Keep branding
consistent with `python hack/check_branding.py`. Follow Conventional Commits.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
