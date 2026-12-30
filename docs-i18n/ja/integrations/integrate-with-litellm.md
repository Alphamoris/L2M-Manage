---
translation_status: translated
---

# LiteLLM との連携 { #integrate-with-litellm }

LiteLLM を L2M Manage と連携させると、ローカルにデプロイした LLM、埋め込み、リランキング、音声認識、音声合成を、従業員向けの統一された OpenAI 互換・Anthropic API ゲートウェイに集約できます。

## L2M Manage でのモデルのデプロイ { #deploying-models-in-l2m-manage }

1. L2M Manage UI の `Deployments` ページで `Deploy Model` をクリックし、必要なモデルをデプロイします。モデルの例：

- qwen3-8b
- qwen2.5-vl-3b-instruct
- bge-m3
- bge-reranker-v2-m3



2. モデルの操作メニューで `API Access Info` を開き、連携方法を確認します。



## L2M Manage での API キーの作成 { #create-an-api-key-in-l2m-manage }

1. L2M Manage の `Access Control` > `API Keys` ページで `New API Key` をクリックします。

2. 名前を入力し、`Save` をクリックします。

3. API キーをコピーし、後で使えるよう保存します。

## LiteLLM への L2M Manage の統合 { #integrating-l2m-manage-into-litellm }

1. LiteLLM の管理 UI を開きます。

```
http://your-litellm-url:4000/ui
```



2. models+endpoints メニューを開き、モデルを追加します。




3. LiteLLM のプレイグラウンドでテストします。

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
