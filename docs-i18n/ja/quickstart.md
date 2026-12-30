---
translation_status: translated
---

# クイックスタート { #quickstart }

このガイドでは、自己管理の GPU サーバーで L2M Manage を実行する手順を説明します。[クラウド GPU](./tutorials/adding-gpucluster-using-digitalocean.md) の利用や、[既存の Kubernetes クラスター](./tutorials/adding-gpucluster-using-kubernetes.md)との統合については、対応するチュートリアルをご覧ください。

!!! info "前提条件"

    1. NVIDIA GPU を 1 基以上搭載したノード。ほかの GPU については、ワーカー追加時に L2M Manage UI に表示される案内、または[インストールドキュメント](./installation/requirements.md)を確認してください。
    2. ワーカーノードに NVIDIA ドライバー、[Docker](https://docs.docker.com/engine/install/)、[NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html) がインストールされていることを確認します。
    3. **（任意）** L2M Manage サーバーを実行する CPU ノード。L2M Manage サーバーに GPU は不要で、CPU のみのマシンでも実行できます。[Docker](https://docs.docker.com/engine/install/) が必要です。Docker Desktop（Windows、macOS）にも対応しています。専用の CPU ノードがない場合は、GPU ワーカーノードと同じマシンに L2M Manage サーバーをインストールできます。
    4. L2M Manage ワーカーノードは Linux のみに対応しています。Windows を使用する場合は WSL2 を検討し、Docker Desktop は使用しないでください。macOS は L2M Manage ワーカーノードに対応していません。

## L2M Manage のインストール { #install-l2m-manage }

次のコマンドを実行し、[Docker](https://docs.docker.com/engine/install/) で L2M Manage サーバーをインストールして起動します。

```bash
sudo docker run -d --name l2m-manage \
    --restart unless-stopped \
    --stop-timeout 60 \
    -p 80:80 \
    --volume l2m-manage-data:/var/lib/l2m-manage \
    l2m-manage/l2m-manage
```

??? Note "代替方法：Quay Container Registry ミラーを使用する"

    Docker Hub からイメージを取得できない、またはダウンロードが非常に遅い場合は、レジストリを `quay.io` に指定して Quay Container Registry ミラーを使用できます。

    ```bash
    sudo docker run -d --name l2m-manage \
        --restart unless-stopped \
        --stop-timeout 60 \
        -p 80:80 \
        --volume l2m-manage-data:/var/lib/l2m-manage \
        quay.io/l2m-manage/l2m-manage \
        --system-default-container-registry quay.io
    ```

L2M Manage の起動ログを確認します。

```bash
sudo docker logs -f l2m-manage
```

L2M Manage が起動したら、次のコマンドでデフォルトの管理者パスワードを取得します。

```bash
sudo docker exec l2m-manage cat /var/lib/l2m-manage/initial_admin_password
```

ブラウザーで `http://your_host_ip` を開き、L2M Manage UI にアクセスします。デフォルトのユーザー名 `admin` と、取得したパスワードでログインします。

## GPU クラスターのセットアップ { #set-up-a-gpu-cluster }

1. L2M Manage UI の `Clusters` ページに移動します。

2. `Add Cluster` ボタンをクリックします。

3. クラスタープロバイダーとして `Docker` を選択します。

4. 新しいクラスターの `Name` と `Description` を入力し、`Save` ボタンをクリックします。

5. `Add Worker` の手順に従います。`Run command` に表示される Docker コマンドには、ワーカーの登録に使うクラスタートークンが含まれています。以下の例では `your_cluster_registration_token` がトークンのプレースホルダーです。

```bash
sudo docker run -d --name l2m-manage-worker \
      --restart=unless-stopped \
      --privileged \
      --network=host \
      --volume /var/run/docker.sock:/var/run/docker.sock \
      --volume l2m-manage-data:/var/lib/l2m-manage \
      --runtime nvidia \
      l2m-manage/l2m-manage \
      --server-url http://your_l2m_manage_server_url \
      --token your_cluster_registration_token \
      --advertise-address 192.168.1.2
```

6. ワーカーノードでコマンドを実行して L2M Manage サーバーに接続します。

7. 接続が成功すると、L2M Manage UI の `Workers` ページにワーカーノードが表示されます。

## モデルのデプロイ { #deploy-a-model }

1. L2M Manage UI の `Catalog` ページに移動します。

2. 使用可能なモデルの一覧から `Qwen3.5-0.8B` を選択します。

3. デプロイの互換性チェックが成功したら、`Save` ボタンをクリックしてモデルをデプロイします。



4. L2M Manage がモデルファイルのダウンロードとデプロイを開始します。デプロイの状態が `Running` になれば、モデルのデプロイは成功です。

!!! note

    L2M Manage はコンテナーでモデルを実行します。初回のデプロイでは、モデルファイルとコンテナーイメージのダウンロードに時間がかかることがあります。UI の `View Logs` をクリックして進行状況を確認できます。



5. ナビゲーションメニューの `Playground - Chat` をクリックし、右上の `Model` ドロップダウンで `qwen3.5-0.8b` が選択されていることを確認します。UI のプレイグラウンドでモデルとチャットできます。



## API 経由でのモデル利用 { #use-the-model-via-api }

1. `Access Control` > `API Keys` ページに移動し、`New API Key` ボタンをクリックします。

2. `Name` を入力し、`Save` ボタンをクリックします。

3. 生成された API キーをコピーし、安全な場所に保存します。キーが表示されるのは作成時の 1 回だけです。

4. API キーを使用して L2M Manage が提供する OpenAI 互換 API エンドポイントにアクセスできます。たとえば、次のように curl を使用します。

```bash
# Replace `your_api_key` and `your_l2m_manage_server_url`
# with your actual API key and L2M Manage server URL.
export L2M_MANAGE_API_KEY=your_api_key
curl http://your_l2m_manage_server_url/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $L2M_MANAGE_API_KEY" \
  -d '{
    "model": "qwen3.5-0.8b",
    "messages": [
      {
        "role": "system",
        "content": "You are a helpful assistant."
      },
      {
        "role": "user",
        "content": "Tell me a joke."
      }
    ],
    "stream": true
  }'
```

## クリーンアップ { #cleanup }

デプロイしたモデルの利用が終わったら、L2M Manage UI の `Deployments` ページでモデルを削除してリソースを解放できます。

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
