---
translation_status: translated
---

# アンインストール { #uninstallation }

L2M Manage は通常コンテナーとしてインストールするため、
アンインストールでは主にコンテナーと関連するデータボリュームを削除します。

たとえば、`l2m-manage` という名前の Docker コンテナーで L2M Manage を実行している場合は、次を実行します。

```bash
docker rm -f l2m-manage

```

必要に応じて、次のコマンドで関連するデータボリュームも削除できます。

```bash
docker volume rm <data_volume_name>

```

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
