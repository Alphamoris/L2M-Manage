# L2M Manage console development

The React/Umi console is in `src/`. Shared components are consumed from the
third-party dependency `@gpustack/core-ui`; preserve that dependency identifier.
Use existing form, table, request and theme patterns. Product text, assets and
configuration must identify L2M Manage. Product links are configured in
`src/constants/external-links.ts` and documentation links use the local `/help/`.

With dependencies prepared, use `node scripts/test.mjs <paths>` for focused tests,
`pnpm check:locales` for locale parity and `pnpm build` for a production console.
Generated output is copied by `../hack/build-ui.sh` to `../l2m_manage/ui/`.
Preserve Apache license notices; use the root `NOTICE` for provenance.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
