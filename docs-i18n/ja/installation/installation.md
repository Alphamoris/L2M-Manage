# Install L2M Manage

L2M Manage is built from this repository. The `l2m-manage/l2m-manage` image name in
these guides is a local build name; publish to your own registry before deploying
on other machines. No public L2M Manage package or download endpoint is assumed.

## Build from source

Use Python 3.11 or 3.12, Node.js 22, pnpm 9.3, and uv. Prepare dependencies when
setting up a development environment, then build:

```sh
uv sync --locked
pnpm --dir ui install --frozen-lockfile
make build-ui
uv build
```

Install the resulting wheel from `dist/` in the intended runtime environment.
`l2m-manage start` runs the server. Configuration uses `L2M_MANAGE_` environment
variables or a YAML file supplied with `--config-file`.

## Container

```sh
docker build -f pack/Dockerfile -t l2m-manage/l2m-manage:v0.0.0 .
docker run -d --name l2m-manage --restart unless-stopped -p 80:80 \
  -v l2m-manage-data:/var/lib/l2m-manage l2m-manage/l2m-manage:v0.0.0
```

The container build includes the console, documentation and runtime tools.
Read the bootstrap password with
`docker exec l2m-manage cat /var/lib/l2m-manage/initial_admin_password`.
Review [requirements](requirements.md) and [CLI configuration](../cli-reference/start.md).
For workers and Kubernetes deployments, publish your image and configure that
registry and repository explicitly. Retain the external controller, gateway,
and inference runner artifacts listed in the deployment configuration.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
