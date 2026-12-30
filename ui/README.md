# L2M Manage web console

The console source is maintained with the backend in this repository.

```sh
pnpm install --frozen-lockfile
pnpm dev
pnpm test
pnpm check:locales
pnpm build
```

Run `make build-ui` from the repository root to build and copy the console into
`l2m_manage/ui` for wheel and container packaging. Configure `PROXY_HOST` for a
development backend. Product links resolve to the bundled `/help/` documentation.
The shared component library remains an external dependency; see ../NOTICE.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
