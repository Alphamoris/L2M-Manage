---
translation_status: translated
---

# MaxKB との連携 { #integrate-with-maxkb }

MaxKB を L2M Manage と連携させると、ローカルにデプロイした **LLM、埋め込みモデル、リランキングモデル**を使って、ナレッジに基づく AI アシスタントを構築できます。

## モデルのデプロイ { #deploying-models }

1. L2M Manage UI の `Deployments` ページで `Deploy Model` をクリックし、必要なモデルをデプロイします。モデルの例：

* `qwen3.5-35b-a3b`




* `qwen3-embedding-4b`




* `qwen3-reranker-4b`




2. デプロイ後は **Playground** でモデルをテストできます。





## モデルのアクセス情報の取得 { #obtain-model-access-information }

1. L2M Manage のサイドバーから **Routes** ページを開きます。

2. ルートの横の **More actions menu** をクリックし、**API Access Info** を選択します。




次の情報を記録します。

```
Base URL
Model Name
API Key
```

例：

```
Base URL: http://your-l2m-manage-url/v1

Model Name:
qwen3.5-35b-a3b
qwen3-embedding-4b
qwen3-reranker-4b

API Key:
l2m_manage_xxxxxxxxxxxxx
```

!!! note

    UI の案内に従って API キーを作成できます。

## MaxKB のデプロイ { #deploy-maxkb }

MaxKB は Docker でデプロイできます。

```bash
docker run -d \
  --name maxkb \
  --restart always \
  -p 8080:8080 \
  -v ~/.maxkb:/opt/maxkb \
  1panel/maxkb
```

デフォルトの認証情報：

```
admin / MaxKB@123..
```



初回ログイン後、案内に従ってパスワードを変更します。

## MaxKB への L2M Manage の統合 { #integrating-l2m-manage-into-maxkb }

1. MaxKB UI の上部ナビゲーションで **Model** を開きます。



2. **Add Model** をクリックし、モデルを設定します。





モデル設定時の注意点：

* **Base Model**：L2M Manage にデプロイしたモデル名と一致させます。
* **API URL**: `http://your-l2m-manage-url/v1`
* **API Key**：L2M Manage で作成した API キー。

!!! note

    **Base Model を入力して Enter を押した後**に、`API URL` と `API Key` フィールドが表示されます。

3. 同じ方法で埋め込みモデルとリランキングモデルを追加します。

* `qwen3-embedding-4b`



* `qwen3-reranker-4b`

  **qwen3-reranker-4b** では **Generic Proxy** を有効にします。



  MaxKB が次のエンドポイントを使用するため、この設定が必要です。

  ```
  /v2/rerank
  ```



設定後、モデル一覧にモデルが表示されます。



## ナレッジベースの作成 { #create-a-knowledge-base }

1. **Knowledge** ページに移動します。

2. **Create** をクリックし、**Web Knowledge** を選択します。



3. ドキュメントの URL またはほかのデータソースを入力します。MaxKB が内容を自動でクロールし、解析します。



クロールが完了した状態：



## AI エージェントの作成 { #create-an-ai-agent }

1. **Agent** ページに移動します。

2. **Create** をクリックして新しいエージェントを作成します。




3. 次の項目を設定します。

* チャットモデル
* ナレッジベース
* 検索設定

4. **Publish** をクリックしてエージェントを有効にします。



## ナレッジベースとのチャット { #chat-with-the-knowledge-base }

チャット画面を開き、アシスタントと対話します。




接続したナレッジベースと L2M Manage にデプロイしたモデルに基づき、アシスタントが質問に回答できるようになります。

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
