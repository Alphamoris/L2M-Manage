# Contributing to L2M Manage

L2M Manage is maintained from this independent repository. Use the repository's own
issue tracker and pull requests once a remote has been configured. Target `main`.

## Development

See the root [README](../README.md) for environment preparation and local builds.
Python modules live in `l2m_manage/`, the console source in `ui/`, container
packaging in `pack/`, and Kubernetes manifests in `charts/l2m-manage-chart/`.

Run focused Python tests with `uv run --no-sync pytest <test paths>`, `make lint`,
and the console's `pnpm test` and `pnpm check:locales` after preparing dependencies.
`python hack/check_branding.py` audits retained integration identifiers separately
from the L2M Manage product identity.

## Updating documentation

Edit `docs/` and register navigation entries in `mkdocs.yml`. Translations under
`docs-i18n/` follow the same page paths. Build local documentation with
`make build-docs`; use `make serve-docs` for a local preview. No deployment or
publication destination is configured by default.

Preserve the Apache license, `NOTICE`, and notices in bundled dependencies.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
