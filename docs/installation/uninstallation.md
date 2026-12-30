# Uninstallation

L2M Manage is typically installed using containerization,
so uninstallation mainly involves removing the container and any associated data volumes.

For example, if L2M Manage is running in a Docker container named `l2m-manage`, run:

```bash
docker rm -f l2m-manage

```

To optionally remove associated data volumes, use:

```bash
docker volume rm <data_volume_name>

```

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
