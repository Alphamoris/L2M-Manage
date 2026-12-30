---
translation_status: translated
---

# Dify との連携 { #integrate-with-dify }

Dify を L2M Manage と連携させると、ローカルにデプロイした LLM、埋め込み、リランキング、画像生成、音声認識、音声合成を利用できます。

## モデルのデプロイ { #deploying-models }

1. L2M Manage UI の `Deployments` ページで `Deploy Model` をクリックし、必要なモデルをデプロイします。モデルの例：

- qwen3-8b
- qwen2.5-vl-3b-instruct
- bge-m3
- bge-reranker-v2-m3



2. モデルの操作メニューで `API Access Info` を開き、連携方法を確認します。



## API キーの作成 { #create-an-api-key }

1. `Access Control` > `API Keys` ページで `New API Key` をクリックします。

2. 名前を入力し、`Save` をクリックします。

3. API キーをコピーし、後で使えるよう保存します。

## Dify への L2M Manage の統合 { #integrating-l2m-manage-into-dify }

1. Dify UI の右上で `PLUGINS` をクリックし、`Install from Marketplace` を選択します。L2M Manage プラグインを検索してインストールします。



2. インストール後、`Settings > Model Provider > L2M Manage` で `Add Model` を選択し、次を入力します。

- Model Type：モデルに応じた種類を選択します。

- Model Name：L2M Manage にデプロイしたモデル名と一致させます。

- Server URL：`http://your-l2m-manage-url`。`localhost` はコンテナー内部を指すため使用しないでください。カスタムポートを使う場合はポートも含めます。Dify コンテナー内からアクセス可能かも確認してください（`curl` でテストできます）。

- API Key：前の手順でコピーした API キーを入力します。

`Save` をクリックしてモデルを追加します。



必要に応じてほかのモデルも追加し、`System Model Settings` で追加したモデルを選択して保存します。



`Studio` と `Knowledge` でモデルを利用できます。簡単な例を示します。

1. `Knowledge` でナレッジを作成し、文書をアップロードします。



2. Chunk Settings と Retrieval Settings を設定します。埋め込みモデルで文書の埋め込みを生成し、リランクモデルで検索結果の順位を調整します。



3. 文書のインポート後、`Studio` でアプリケーションを作成します。作成済みのナレッジを追加し、チャットモデルを選択して対話します。



4. モデルを `qwen2.5-vl-3b-instruct` に切り替え、追加済みのナレッジベースを削除し、`Vision` を有効にします。チャットに画像をアップロードすると、マルチモーダル入力を利用できます。

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
