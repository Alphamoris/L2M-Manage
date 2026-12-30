# L2M Manage

![L2M Manage](docs/assets/l2m-manage-logo.svg)

L2M Manage manages GPU clusters and serves AI models through OpenAI-compatible
APIs. It includes a FastAPI server, scheduler, worker runtime, model catalog,
GPU instance management, monitoring integrations, and a web console.

## Develop

Use Python 3.11 or 3.12, Node.js 22 or newer, pnpm 9.3, and uv.
Install dependencies explicitly when preparing a development environment:

```sh
uv sync --locked
pnpm --dir ui install --frozen-lockfile
```

Build the console from the source included in this repository and the Python
distribution:

```sh
make build-ui
uv build
```

The command is `l2m-manage`; the Python import package is `l2m_manage`, which
avoids a collision with Python's standard `operator` module. Configuration uses
the `L2M_MANAGE_` prefix, such as `L2M_MANAGE_DATA_DIR=/var/lib/l2m-manage`.

## Deploy

Build your own image before starting a server or registering workers:

```sh
docker build -f pack/Dockerfile -t l2m-manage/l2m-manage:v0.0.0 .
docker run -d --name l2m-manage-server --restart unless-stopped \
  -p 80:80 -v l2m-manage-data:/var/lib/l2m-manage l2m-manage/l2m-manage:v0.0.0
docker exec l2m-manage-server cat /var/lib/l2m-manage/initial_admin_password
```

Open the server URL, sign in as `admin`, and use the console's cluster and worker
registration flow. Worker hosts need the relevant GPU drivers and container
runtime. Configure worker images to use the L2M Manage image you built and
published to a registry accessible to those hosts. Images shown above are local
build tags, not published releases. See [installation](docs/installation/installation.md),
[configuration](docs/cli-reference/start.md), and [development](docs/development.md).

## Validate

```sh
python3 hack/check_branding.py
uv run pytest
make lint
pnpm --dir ui test
pnpm --dir ui check:locales
pnpm --dir ui build
uv build
```

This is a fresh project snapshot with independent Git history, maintained at
[Alphamoris/L2M-Manage](https://github.com/Alphamoris/L2M-Manage). Product release
feeds and community services can be configured for your own deployment. Automatic upstream product update checks and OTA refreshes are disabled
unless an endpoint is explicitly configured. Bundled catalogs remain available.

See [LICENSE](LICENSE) and [NOTICE](NOTICE) for licensing and third-party notices.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->

When upgrading an existing deployment, update service commands, environment
variables, image names, and volume paths together. Back up persistent data and
map the existing data volume to `/var/lib/l2m-manage`.
