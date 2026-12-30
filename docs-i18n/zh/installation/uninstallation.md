# 卸载 { #uninstallation }

L2M Manage 通常通过容器部署，因此卸载主要涉及移除容器及关联的数据卷。

例如，L2M Manage 运行在名为 `l2m-manage` 的 Docker 容器中时，执行：

```bash
docker rm -f l2m-manage

```

如需同时移除关联的数据卷，可以执行：

```bash
docker volume rm <data_volume_name>

```

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
