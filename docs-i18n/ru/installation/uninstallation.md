---
translation_status: translated
---

# Удаление { #uninstallation }

L2M Manage обычно устанавливается с использованием контейнеризации, поэтому удаление в основном включает в себя удаление контейнера и всех связанных с ним томов данных.

Например, если L2M Manage работает в контейнере Docker с именем `l2m-manage`, запустите:

```bash
docker rm -f l2m-manage

```

Чтобы при необходимости удалить связанные тома данных, используйте:

```bash
docker volume rm <data_volume_name>

```

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
