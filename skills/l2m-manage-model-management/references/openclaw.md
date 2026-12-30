# Using this skill with OpenClaw

OpenClaw loads skills from `SKILL.md` folders and talks to OpenAI-compatible model servers through custom
providers, so it can both manage L2M Manage models (this skill) and use them as its own model.

## Install the skill

Read `/llms.txt` on your L2M Manage server to discover the read-only MCP endpoint
and the skill files. To install the skill in the default OpenClaw workspace,
replace the example server URL and run these commands. They overwrite existing copies.

```bash
export L2M_MANAGE_URL="https://l2m-manage.example.com"
skills_dir="$HOME/.openclaw/workspace/skills"
name="l2m-manage-model-management"
(
  set -e
  mkdir -p "$skills_dir/$name/references"
  for file in SKILL.md references/api.md references/gotchas.md references/openclaw.md; do
    curl -fsS "$L2M_MANAGE_URL/skills/$name/$file" -o "$skills_dir/$name/$file"
  done
  openclaw skills list
)
```

The skill needs `curl` on the host, and its `L2M_MANAGE_URL` and `L2M_MANAGE_API_KEY` environment variables.
Either export them before starting OpenClaw, or set them in the skill's entry in the OpenClaw config.
OpenClaw applies these to the host process for the agent run (not inside a sandbox), and only where the
variable is not already set:

```json5
{
  skills: {
    entries: {
      "l2m-manage-model-management": {
        enabled: true,
        env: {
          L2M_MANAGE_URL: "http://your-l2m-manage-server",
          L2M_MANAGE_API_KEY: "l2m_manage_...",
        },
      },
    },
  },
}
```

Use an API key with `management` scope here. Ask the agent things like "list the models on L2M Manage",
"deploy Qwen/Qwen3-8B with vLLM on cluster 1" or "scale qwen3-8b to 2 replicas".

## Use a L2M Manage model as OpenClaw's model

Register L2M Manage as a custom provider with the `openai-completions` adapter. The model `id` is the
L2M Manage route name (as listed by `GET /v1/models`), and `baseUrl` ends in `/v1`:

```json5
{
  agents: {
    defaults: {
      model: { primary: "l2m-manage/qwen3-8b" },
    },
  },
  models: {
    mode: "merge",
    providers: {
      l2mManage: {
        baseUrl: "http://your-l2m-manage-server/v1",
        apiKey: "l2m_manage_...",
        api: "openai-completions",
        models: [
          {
            id: "qwen3-8b",
            name: "Qwen3 8B (L2M Manage)",
            contextWindow: 32768,
            maxTokens: 8192,
          },
        ],
      },
    },
  },
}
```

- Use a key with `inference` scope for the provider, separate from the management key above.
- Set `contextWindow` and `maxTokens` to what the deployment actually serves (for vLLM, its
  `--max-model-len`).
- A route owned by a non-platform L2M Manage organization is addressed as `<org>/<route>`; use that as the
  model `id`.
- If the L2M Manage model is served by llama.cpp and you want OpenClaw to use tools with it, add
  `compat: { supportsTools: true, toolSchemaProfile: "llamacpp" }` to the model entry, as OpenClaw
  recommends for llama.cpp servers.

See OpenClaw's [Creating skills](https://docs.openclaw.ai/tools/creating-skills) and
[custom providers](https://docs.openclaw.ai/gateway/config-tools/custom-providers) documentation for the
full configuration reference.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
