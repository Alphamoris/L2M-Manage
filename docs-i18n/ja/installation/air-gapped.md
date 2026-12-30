---
translation_status: translated
---

# エアギャップ環境へのインストール { #air-gapped-installation }

L2M Manage は、インターネットに接続できないエアギャップ（オフライン）環境にインストールできます。

起動後はサーバー自体がこのドキュメントを配信します。下の[ドキュメント](#documentation)をご覧ください。

## 前提条件 { #prerequisites }

### ドライバー { #driver }

ハードウェアに適した GPU ドライバーがシステムにインストールされていることを確認します。

ドライバーの互換性については、[インストール要件](./requirements.md)をご覧ください。

### コンテナー実行環境 { #container-running-environment }

[Docker](https://docs.docker.com/engine/install/) が必要です。

システムがコンテナーツールキットに対応している場合は、必要に応じてインストール・設定します（NVIDIA Container Toolkit、AMD ROCm Container Toolkit など）。

### コンテナーイメージ { #container-images }

L2M Manage の[イメージセレクター](../image-selector/index.html)を使用すると、ダウンロードするイメージを簡単に選択できます。このドキュメントに同梱されたデータを使い、すべてブラウザー内で実行するため、インターネット接続なしでも動作します。バージョン一覧には、同梱時点までのリリースのみが含まれます。高度な同期や自動同期には、次のイメージ管理コマンドも使用できます。

- `l2m-manage copy-images`：レジストリ間でイメージを同期します。
- `l2m-manage save-images`：イメージをダウンロードしてローカルに保存します。
- `l2m-manage load-images`：ローカルパッケージからイメージをインポートします。
- `l2m-manage list-images`：現在のバージョンのイメージマニフェストを表示します。

以下では、これらの CLI コマンドの使い方を説明します。

- **イメージのコピー**

L2M Manage は、各種コンポーネントと推論バックエンドのコンテナーイメージを [Docker Hub](/help/installation/air-gapped/) と [Quay.io](https://quay.io/user/l2m-manage/) で提供しています。

インターネットに接続できるマシンから必要なコンテナーイメージを内部レジストリに転送するには、L2M Manage の `copy-images` コマンドを使用します。

```bash
sudo docker run --rm -it --entrypoint "" l2m-manage/l2m-manage \
    l2m-manage copy-images \
    --destination <your_internal_registry> \
    --destination-username <your_username> \
    --destination-password <your_password>
```

`Docker Hub` からイメージを取得できない、またはダウンロードが非常に遅い場合は、ソースレジストリを `quay.io` に指定して `Quay.io` ミラーを使用できます。

```bash hl_lines="3"
sudo docker run --rm -it --entrypoint "" l2m-manage/l2m-manage \
    l2m-manage copy-images \
    --source quay.io \
    --destination <your_internal_registry> \
    --destination-username <your_username> \
    --destination-password <your_password>
```

!!! note

    デフォルトでは最新バージョンを使用します。特定のバージョンを対象にするには、l2m-manage/l2m-manage:vx.y.z のような完全なイメージタグを指定します。

`copy-images` の詳細は、[CLI リファレンス](../cli-reference/copy-images.md)をご覧ください。

- **イメージ一覧の表示**

内部レジストリに直接アクセスできない場合は、まず `l2m-manage/l2m-manage` イメージを取得し、`list-images` コマンドでダウンロードが必要なイメージを確認できます。

```bash
sudo docker run --rm -it --entrypoint "" \
    l2m-manage/l2m-manage \
    l2m-manage list-images
```

!!! note

    デフォルトでは最新バージョンを使用します。特定のバージョンを対象にするには、l2m-manage/l2m-manage:vx.y.z のような完全なイメージタグを指定します。

表示される一覧には、対応するすべてのアクセラレーター、推論バックエンド、バージョン、アーキテクチャが含まれます。一部のみ必要な場合は、[CLI リファレンス](../cli-reference/list-images.md)でフィルタリングのオプションを確認してください。

- **イメージのコピーと読み込み**

対象がエアギャップ環境、またはインターネットに接続できない環境の場合は、接続可能なマシンで必要なイメージをダウンロードし、オフライン環境へ転送して読み込みます。

この手順には、L2M Manage の `save-images` と `load-images` コマンドを使用します。

**イメージのコピー**

インターネットに接続できるマシンで次のコマンドを実行し、必要なイメージをダウンロードしてパッケージ化します。

```bash
sudo docker run --rm -it --entrypoint "" \
 -v ./l2m-manage-air-gapped:/l2m-manage-air-gapped \
 --workdir /l2m-manage-air-gapped \
 l2m-manage/l2m-manage \
 l2m-manage save-images \
 --platform linux/amd64 \
 --backend cuda \
 --backend-version 12.9 \
 --service vllm \
 --service-version 0.15.1 \
 --max-workers 3 \
 --max-retries 3
```

このコマンドは、指定したプラットフォーム、バックエンド、サービス構成に基づいて必要なコンテナーイメージを取得し、`l2m-manage-air-gapped` ディレクトリにローカルパッケージとして保存します。この例では、フィルターで一部のイメージだけをダウンロードする方法を示しています。

!!! note

    デフォルトでは最新バージョンを使用します。特定のバージョンを対象にするには、l2m-manage/l2m-manage:vx.y.z のような完全なイメージタグを指定します。

フィルターを調整して、必要なイメージだけをダウンロードできます。すべてのオプションは、[CLI リファレンス](../cli-reference/save-images.md)をご覧ください。

ダウンロードが完了したら、USB ドライブや内部のファイル転送など、任意の方法で生成されたディレクトリをエアギャップ環境に移します。

**イメージの読み込み**

対象のマシンで、保存済みのイメージをローカルのコンテナーランタイムに読み込みます。

```bash
sudo docker run --rm -it --entrypoint "" \
    --volume /var/run/docker.sock:/var/run/docker.sock \
    --volume ./l2m-manage-air-gapped:/l2m-manage-air-gapped \
    --workdir /l2m-manage-air-gapped \
    l2m-manage/l2m-manage \
    l2m-manage load-images \
    --platform linux/amd64 \
    --max-workers 3 \
    --max-retries 3 \
    /l2m-manage-air-gapped
```

このコマンドは、指定したディレクトリ内のすべてのイメージパッケージをローカル Docker デーモンにインポートし、L2M Manage から利用できるようにします。

!!! note

    デフォルトでは最新バージョンを使用します。特定のバージョンを対象にするには、l2m-manage/l2m-manage:vx.y.z のような完全なイメージタグを指定します。

`load-images` の詳細は、[CLI リファレンス](../cli-reference/load-images.md)をご覧ください。

### Helm 向けのオプションの Higress イメージ { #optional-higress-images-for-helm }

Promtail と Higress 内蔵の Plugin Server はデフォルトで無効です。同梱の Higress チャートでどちらかを有効にする場合は、そのイメージを個別にミラーリングしてください。L2M Manage の `copy-images` と `save-images` コマンドにはこれらのイメージが含まれず、`global.hub` を設定するだけでは公開の Higress レジストリから取得されます。

- `higress-registry.cn-hangzhou.cr.aliyuncs.com/higress/promtail:2.9.4` を
  `myregistry.example.com/higress/promtail:2.9.4` へミラーリングします。
- `higress-registry.cn-hangzhou.cr.aliyuncs.com/higress/plugin-server:2.2.8` を
  `myregistry.example.com/higress/plugin-server:2.2.8` へミラーリングします。

使用するコンポーネントの設定を Helm の values ファイルに追加します。以下の例では両方を有効にしています。

```yaml
global:
  hub: myregistry.example.com
higress-core:
  global:
    o11y:
      enabled: true
      promtail:
        image:
          repository: myregistry.example.com/higress/promtail
          tag: "2.9.4"
    enablePluginServer: true
  pluginServer:
    hub: myregistry.example.com
    tag: "2.2.8"
```

Promtail の `repository` にはリポジトリの完全パスを指定し、タグは別に指定します。Plugin Server では、デフォルトのイメージ名を使用する場合、チャートは `pluginServer.hub` の後に `/higress/plugin-server` を付加します。レジストリに認証が必要な場合は、Promtail には `higress-core.gateway.imagePullSecrets`、Plugin Server には `higress-core.pluginServer.imagePullSecrets` に取得用 Secret を追加します。

## インストール { #installation }

必要なイメージを内部コンテナーレジストリに用意したら、エアギャップ環境に L2M Manage をインストールできます。

```diff
 sudo docker run -d --name l2m-manage \
     --restart unless-stopped \
     --stop-timeout 60 \
     -p 80:80 \
     --volume l2m-manage-data:/var/lib/l2m-manage \
-    l2m-manage/l2m-manage
+    <your_internal_registry>/l2m-manage/l2m-manage \
+    --system-default-container-registry <your_internal_registry>

```

### 認証が必要なレジストリからの推論バックエンドイメージの取得 { #pulling-inference-backend-images-from-a-secure-registry }

内部コンテナーレジストリで認証が必要な場合は、
L2M Manage ワーカーの起動時に次の環境変数を設定し、ランナーイメージを取得できるようにします。

```diff
 sudo docker run -d --name l2m-manage \
     ...
+    --env GPUSTACK_RUNTIME_DEPLOY_DEFAULT_CONTAINER_REGISTRY_USERNAME=<your_internal_registry_username> \
+    --env GPUSTACK_RUNTIME_DEPLOY_DEFAULT_CONTAINER_REGISTRY_PASSWORD=<your_internal_registry_password> \
     <your_internal_registry>/l2m-manage/l2m-manage \
     --system-default-container-registry <your_internal_registry>

```

### デフォルト以外の名前空間からの推論バックエンドイメージの取得 { #pulling-inference-backend-images-from-non-default-namespace }

内部コンテナーレジストリでデフォルトの `l2m-manage` 以外の名前空間を使用する場合は、
L2M Manage ワーカーの起動時に次の環境変数を設定し、ランナーイメージを取得できるようにします。

```diff
 sudo docker run -d --name l2m-manage \
     ...
+    --env GPUSTACK_RUNTIME_DEPLOY_DEFAULT_CONTAINER_NAMESPACE=<your_namespace> \
     <your_internal_registry>/l2m-manage/l2m-manage \
     --system-default-container-registry <your_internal_registry>
```

L2M Manage クラスターで管理するワーカーでは、代わりにクラスターの [Worker Configuration YAML](../user-guide/cluster-management.md#worker-configuration-yaml) で `container_namespace` を設定できます。この設定はデフォルトのワーカー、ランナー、ランタイムイメージに適用されるため、ワーカーイメージに個別のリポジトリー上書きが必要な場合を除き、`image_repo` を別途設定する必要はありません。

`container_namespace` を設定すると、ワーカーが解決する他のデフォルト `l2m-manage/*` イメージにも適用されます。これには `benchmark-runner` とキャッシュサービスイメージが含まれます。使用するワークロードに必要なすべてのイメージをミラーしてください。

## ドキュメント { #documentation }

サーバーにはこのドキュメントが同梱され、`/help/` で配信されるため、エアギャップ環境からオンラインサイトに接続する必要はありません。

```
http://<your_l2m_manage_server>/help/
```

内容はサーバーイメージのビルド元バージョンのオンラインドキュメントと同じで、検索もオフラインで動作します。

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
