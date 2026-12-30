# Integrate with NewAPI

NewAPI can integrate with L2M Manage to aggregate locally deployed LLMs, embeddings, reranking, Speech-to-Text, and Text-to-Speech capabilities into a unified OpenAI-compatible API gateway for enterprise employees.

## Deploying Models in L2M Manage

1. In L2M Manage UI, navigate to the `Deployments` page and click on `Deploy Model` to deploy the models you need. Here are some example models:

- qwen3-8b
- qwen2.5-vl-3b-instruct
- bge-m3
- bge-reranker-v2-m3



2. In the model’s Operations, open `API Access Info` to see how to integrate with this model.



## Create an API Key in L2M Manage

1. Navigate to the `Access Control` > `API Keys` page in L2M Manage, then click on `New API Key`.

2. Fill in the name, then click `Save`.

3. Copy the API key and save it for later use.

## Integrating L2M Manage into NewAPI

1. Access the NewAPI Management Console, navigate to `Channels`  on the left sidebar, and click `Add Channel`

2. Configure the channel parameters as follows:

- **Type**: Select `OpenAI` or `Custom` (L2M Manage provides standard OpenAI-compatible and anthropic endpoints).

- **Name**: Input a Channels name,often same with model-id e.g., `qwen3-8b`.

- **Base URL (Base URL)**: `http://your-l2m-manage-url`, the URL should point to L2M Manage's access url or domain name both with OpenAI-compatible or anthropic(remove v1 because newapi will add it auto). Do not use `localhost` if NewAPI is running in a Docker container, as it refers to the container’s internal network. also can use https if l2m-manage server start with tls

- **Key (密钥)**: Input the L2M Manage API Key you copied in the previous step.

- **Models (模型)**: Enter or select the exact model names deployed in L2M Manage (e.g., `qwen3-8b`, `bge-m3`, `bge-reranker-v2-m3`). Ensure the model names match L2M Manage's deployment names.






3. Configure model pricing.





4. You can click `Test` on the channel list to verify the connection between NewAPI and L2M Manage.



---

## Verifying and Using the Integrated Models in NewAPI

1. Go to the `api keys` page in NewAPI, click `create api key`

* note: api key must select group same with channels config group , or you can not access the model

2. Copy the newly generated NewAPI key (starts with `sk-`).

3. You can now access all L2M Manage-backed models via NewAPI's unified endpoint:

- **Unified Base URL**: `http://your-newapi-url/v1`
- **Unified API Key**: `sk-xxxxxx` (Your NewAPI key)

Example request using `curl`:

```bash
curl http://your-newapi-url/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-your-newapi-token" \
  -d '{
    "model": "qwen3-8b",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
