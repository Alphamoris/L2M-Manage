---
translation_status: translated
---

# Kaldırma { #uninstallation }

L2M Manage genellikle konteynerleştirme kullanılarak kurulur, bu nedenle kaldırma işlemi esas olarak konteynerin ve ilgili veri birimlerinin kaldırılmasını içerir.

Örneğin, L2M Manage `l2m-manage` adlı bir Docker kapsayıcısında çalışıyorsa şunu çalıştırın:

```bash
docker rm -f l2m-manage

```

İsteğe bağlı olarak ilişkili veri birimlerini kaldırmak için şunu kullanın:

```bash
docker volume rm <data_volume_name>

```

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
