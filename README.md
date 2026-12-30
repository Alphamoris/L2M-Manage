<div align="center">

# L2M Manage

### GPU infrastructure. Model delivery. Operational control.

Bring model serving, GPU workspaces, traffic management, and inference observability into one platform.

![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-2563eb)
![Python: 3.11–3.12](https://img.shields.io/badge/Python-3.11–3.12-3776ab)
![Console: React + TypeScript](https://img.shields.io/badge/Console-React_%2B_TypeScript-7c3aed)
![Deployment: Docker + Kubernetes](https://img.shields.io/badge/Deployment-Docker_%2B_Kubernetes-0891b2)

[Explore the capabilities](#what-you-can-build) · [Understand the architecture](#how-the-platform-works) · [Get started](#from-source-to-a-working-endpoint) · [Develop](#developing-l2m-manage)

</div>

---

L2M Manage connects the infrastructure needed to run AI with the operational tools needed to maintain it. Register compute, deploy a model, expose an authenticated API, inspect its behavior, and refine the configuration from a shared console and management API.

The platform serves two complementary needs: **Model Service** turns accelerator capacity into managed inference endpoints; **GPU Service** gives users configurable, SSH-accessible compute environments on Kubernetes. Routing, identity, usage reporting, and diagnostic workflows bring these resources into a common management experience.

## What you can build

| Your objective | What L2M Manage provides |
| --- | --- |
| Deliver a private AI API | Deploy models on your own workers and expose OpenAI-compatible endpoints with scoped API keys. |
| Run several model families | Manage language, vision-language, embedding, reranking, image, speech, and supported video workloads through suitable inference backends. |
| Combine private and hosted inference | Put local deployments and external model providers behind named routes, traffic policies, and fallback targets. |
| Offer shared GPU workspaces | Create Kubernetes-backed instances with templates, SSH keys, resource allocations, and persistent storage. |
| Investigate serving behavior | Correlate deployment state, engine metrics, hardware measurements, inference logs, request traces, and benchmark reports. |
| Plan and tune deployments | Evaluate placement, compare configurations, run controlled benchmarks, and use an assistant that presents changes for approval. |

## A closer look at the capabilities

### Model delivery across the AI application stack

L2M Manage separates the application-facing API from the engine that executes a model. Applications can use a consistent entry point while administrators choose an appropriate runtime, model source, and deployment configuration.

- **Conversational and generative models:** chat, text completion, responses, vision-language interactions, and engine-supported multimodal generation.
- **Retrieval workloads:** text and supported multimodal embeddings, plus reranking endpoints for search and retrieval pipelines.
- **Creative and speech workloads:** image generation and editing, speech synthesis, transcription, and supported video tasks.
- **Deployment controls:** replica configuration, worker and GPU selection, backend parameters, environment variables, logs, and instance lifecycle management.
- **Reusable configurations:** model catalogs, deployment recipes, custom recipes, and compatibility evaluation help turn a working configuration into a repeatable starting point.
- **Advanced serving:** supported backends offer distributed execution, LoRA adapters, speculative decoding, and separate prefill/decode roles.

Built-in backend integrations include **vLLM, SGLang, Ascend MindIE, and VoxBox**. Custom backend definitions extend the runtime choices. A feature is available only when the selected model, engine version, hardware, and deployment mode support it; API compatibility does not make every engine support every task.

Explore the [backend guide](docs/user-guide/built-in-inference-backends.md), [deployment guide](docs/user-guide/model-deployment-management.md), and [API compatibility reference](docs/integrations/inference-apis.md).

### Placement that considers the workload

A free GPU is only one part of a placement decision. The scheduler evaluates resource fit and backend requirements before ranking eligible placements.

- Filter workers and devices using deployment constraints and available resources.
- Estimate model memory requirements and evaluate supported single-device, multi-device, and multi-worker arrangements.
- Choose between **binpack** and **spread** placement strategies.
- Prefer placements where required model files are already available, reducing avoidable transfers.
- Apply a separate scale-down policy that considers instance health, placement, and relevant offload characteristics.

Backend-specific selectors preserve engine-specific requirements. Distributed vLLM deployments can use Ray clusters provisioned for the workload. Placement estimates remain estimates: context length, runtime settings, KV cache, and model architecture affect actual memory consumption.

See [scheduling decisions](docs/scheduler.md) and [compatibility checks](docs/user-guide/compatibility-check.md).

### One API surface for multiple serving destinations

The AI gateway provides a controlled entry point for model traffic. Named routes let application teams use stable model aliases while serving destinations evolve.

| Routing capability | Operational purpose |
| --- | --- |
| Weighted targets | Distribute requests across selected model destinations. |
| Fallback targets | Configure an alternate destination when the primary selection cannot serve a request. |
| Session affinity | Keep related requests associated with a target where the configured policy supports it. |
| Least inflight requests | Account for the number of active requests when selecting a destination. |
| Decision service routing | Use a configured decision service to influence model selection. |
| Hosted provider integration | Bring external model APIs into the same routing surface as private deployments. |
| Route authorization | Control which callers may use a route through model access settings. |

Provider integrations include OpenAI, Azure, Amazon Bedrock, Anthropic, Google Gemini, and other supported services. Provider credentials and protocol behavior are configured per integration.

The gateway and compatible engines also support **inference request priority**. Administrators define priority classes and policies; API keys inherit or select priorities within the permitted bounds. Priority must be enabled on a supported deployment, and affects waiting request order according to the engine scheduler.

Read about [model routes](docs/user-guide/model-route-management.md), [providers](docs/user-guide/model-provider-management.md), and [API key permissions and priority](docs/user-guide/api-key-management.md).

### GPU workspaces with a managed lifecycle

GPU Service provides configurable compute instances for development, experimentation, fine-tuning, and other workloads that need direct access to an execution environment.

- Create instances from templates that specify images, commands, environment variables, and resource settings.
- Use GPU instance types or CPU-only configurations.
- Allocate full devices, supported logical GPU shares, or hardware MIG profiles on compatible, appropriately configured devices.
- Configure SSH public keys and instance access.
- Attach persistent storage backed by Kubernetes persistent volume claims.
- Track instance state, resource lifecycle events, runtime consumption, and storage usage.

**These instances are Kubernetes Pods with a VM-like user experience.** Kubernetes is required for GPU Service. Each cluster is configured for either Model Service or GPU Service; multiple clusters let a platform offer both workflows. Persistent storage follows the capabilities and access modes of its cluster's storage provisioner.

Start with [GPU instances](docs/user-guide/gpuservice-instances.md), [instance templates](docs/user-guide/gpuservice-instance-templates.md), and [persistent storage](docs/user-guide/gpuservice-storage.md).

### Performance tools for different bottlenecks

L2M Manage exposes several independent mechanisms for improving serving efficiency. Each addresses a different constraint and should be evaluated against a representative workload.

**Prefill/decode disaggregation.** Split prompt processing and token generation into independently configured roles, with a router coordinating requests. Role-specific replicas, backend settings, and environment overrides let each stage use an appropriate configuration. Validated recipes describe compatible engine, KV transfer, and router combinations. The benefit depends on workload shape and the interconnect available for KV transfer.

**Shared KV caching.** Manage per-worker cache services for compatible built-in vLLM and SGLang deployments within the same cluster. Depending on the cache provider, configure memory capacity and secondary storage such as local directories, Redis/Valkey, or S3-compatible storage. Provider definitions and backend compatibility govern the available options.

**Repeatable benchmarks.** Run benchmark workloads against healthy model instances and supported routes. Inspect progress, logs, results, and saved monitoring; export results and reuse configurations for further comparisons. Reports distinguish verified launch settings from reference configuration when a matching startup snapshot is unavailable.

**Engine-specific optimization.** Configure supported quantization, parallelism, adapter, and speculative decoding options through the relevant backend and deployment recipe. These remain engine capabilities that L2M Manage helps configure and operate.

See [prefill/decode](docs/user-guide/pd-disaggregation.md), [cache services](docs/user-guide/cache-service-management.md), and [benchmarking](docs/user-guide/benchmarking.md).

### Evidence for day-to-day operations

The monitoring experience brings deployment behavior and infrastructure conditions together without treating them as interchangeable measurements.

- **Model monitoring:** engine runtime metrics, latency statistics where supported, instance filters, and prefill/decode role views.
- **Infrastructure monitoring:** worker, GPU, host, and supported high-speed network link health measurements.
- **Request investigation:** inference logs, request traces, and configurable exported log redaction.
- **Usage reporting:** token consumption, GPU/CPU instance runtime, storage capacity usage, and underlying resource events.
- **Observability integration:** embedded Prometheus and Grafana for the default deployment, with external observability configuration available.
- **Exportable views:** authorized chart, table, and CSV results use consistent monitoring queries.

Monitoring distinguishes missing, unsupported, stale, and failed measurements instead of reporting every gap as zero. Hardware measurements may include other workloads sharing a physical device or host. Usage reporting attributes consumption; it is not a promise of a particular billing or accounting integration.

See [observability](docs/user-guide/observability.md) and [usage reporting](docs/user-guide/usage.md).

### Identity, permissions, and assisted operations

Local accounts, platform roles, organization context, and API key scopes control access to management resources and inference services. API keys can have expirations and model allowlists subject to their selected scopes. **OIDC, SAML, and CAS** integrations support external sign-in, with one SSO method active at a time.

The built-in assistant can help with deployment planning, troubleshooting, optimization, and documentation lookup using permitted resource context. Proposed changes are presented in confirmation cards for review before execution. Deployment previews and resource estimates help explain a proposal; they do not reserve capacity.

For external agents and IDE clients, a built-in **read-only MCP server** exposes authorized inspection and planning tools over Streamable HTTP at `/mcp`. It dynamically filters available tools by the caller's permissions and organization context. Approved external write workflows use the REST API and bundled agent skills.

See [user management](docs/user-guide/user-management.md), [SSO](docs/user-guide/sso.md), [assistant behavior](docs/user-guide/assistant.md), and [MCP integration](docs/integrations/mcp-server.md).

## How the platform works

L2M Manage combines a Python control plane, a React console, worker-side execution, and an inference gateway. The control plane manages desired state; workers execute workloads; the gateway handles application inference traffic.

```mermaid
flowchart TB
    Users[Platform users] --> Console[React and TypeScript console]
    Agents[Automation and AI clients] --> Management[REST API and read-only MCP]
    Console --> Management

    subgraph Control[Control plane]
        Management --> Auth[Identity and authorization]
        Auth --> Controllers[Controllers and scheduler]
        Controllers <--> DB[(SQL datastore)]
    end

    Controllers --> Workers[Worker agents]
    Controllers --> K8s[Kubernetes resources]
    Workers --> Engines[Model serving engines]
    K8s --> Workspaces[GPU and CPU workspaces]

    Apps[AI applications] --> Gateway[AI gateway]
    Gateway --> Engines
    Gateway --> Providers[External model providers]

    Workers --> Telemetry[Metrics, logs, and traces]
    Engines --> Telemetry
    Gateway --> Telemetry
    Telemetry --> Views[Monitoring and diagnostics]
```

The diagram shows logical responsibilities. Network paths depend on deployment configuration; for example, workers should use the direct server address when control traffic needs to remain independent of gateway availability.

### From a deployment request to a usable model

1. **Describe the workload.** Select a model, backend, replicas, resource constraints, and runtime settings through the console or API.
2. **Evaluate fit.** Compatibility checks and backend-specific resource estimation identify feasible placements and configuration issues.
3. **Place the instances.** The scheduler filters candidates and scores them using the selected placement strategy and model file locality.
4. **Prepare and launch.** Workers manage required artifacts and start the configured serving processes or containers. Controllers track progress toward the desired deployment state.
5. **Publish access.** Gateway configuration makes eligible destinations available through model routes and authorized inference APIs.
6. **Observe and refine.** Use health, logs, metrics, traces, usage, and benchmark results to guide changes to replicas, routing, or runtime configuration.

### The engineering problems the design addresses

| Engineering challenge | Design response | Practical boundary |
| --- | --- | --- |
| Devices and inference engines have different resource requirements | Backend-specific candidate selection sits behind shared scheduling and lifecycle interfaces. | Hardware and model support still depend on the selected runtime. |
| Models may fit across several GPUs but placement can create fragmentation | Resource evaluation, binpack/spread scoring, explicit device constraints, and distributed candidates make placement deliberate. | Estimated memory fit requires validation under the intended runtime load. |
| Large model downloads delay new instances | Model file management and locality-aware scoring prefer usable cached artifacts. | Cache locality is a preference among feasible placements. |
| Prompt processing and token generation have different resource profiles | Prefill/decode roles have separate configuration and replica counts, coordinated by validated deployment recipes. | KV transfer bandwidth and additional components introduce costs. |
| Gateway changes should not force application rewrites | Stable route names separate the client-facing model identifier from serving destinations. | Fallback models can differ in behavior and capability. |
| Resource changes and user requests happen asynchronously | Controllers reconcile desired resources while workers report lifecycle and health updates. | Recovery depends on component connectivity and the underlying runtime. |
| Performance evidence can be ambiguous | Engine metrics, gateway observations, hardware measurements, and benchmark configuration provenance remain distinguishable. | Missing samples and unverified historical settings are surfaced explicitly. |
| AI-assisted administration can affect live services | Permission-aware tools, configuration previews, and explicit confirmation gate proposed assistant mutations. | A preview is not a capacity reservation or a guarantee of deployment success. |
| Shared infrastructure needs controlled access | Role checks, organization context, scoped keys, and model access policies apply at management and inference boundaries. | Production exposure still requires appropriate network, TLS, and identity configuration. |

These are implementation choices and their tradeoffs. Performance and availability must be measured for the chosen deployment; this README does not claim benchmark results or service guarantees that have not been established for your environment.

## From source to a working endpoint

### 1. Build the application image

From the repository root, with Docker available:

```bash
docker build -f pack/Dockerfile -t l2m-manage:local .
```

The multi-stage image build prepares the console and Python application. It requires access to the dependencies and build artifacts referenced by the Dockerfile. `l2m-manage:local` is a local image tag created by this command.

### 2. Start the server

```bash
docker run -d \
  --name l2m-manage-server \
  --restart unless-stopped \
  -p 80:80 \
  -v l2m-manage-data:/var/lib/l2m-manage \
  l2m-manage:local
```

After initialization, retrieve the bootstrap administrator password:

```bash
docker exec l2m-manage-server \
  cat /var/lib/l2m-manage/initial_admin_password
```

Open `http://localhost` and sign in as `admin`. The named volume retains server data across container replacement. Plan database backups, TLS, and external access for a production deployment using the installation documentation.

### 3. Connect compute and deploy

Use the console to create a Model Service cluster and register workers with the instructions generated for that cluster. Worker machines need compatible accelerator drivers and the appropriate container runtime. Select a catalog entry or configure a model deployment, review its placement and runtime settings, then wait for a healthy instance.

For GPU Service, create a cluster with the GPU Service purpose and connect the required Kubernetes infrastructure instead. Follow the [cluster guide](docs/user-guide/cluster-management.md) for registration and connectivity details.

### 4. Call the model

Create an API key with inference access to your deployed model or route. Replace the example model value with its actual serving name:

```bash
export L2M_MANAGE_API_KEY='YOUR_INFERENCE_API_KEY'

curl http://localhost/v1/chat/completions \
  -H "Authorization: Bearer $L2M_MANAGE_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "YOUR_DEPLOYED_MODEL_OR_ROUTE",
    "messages": [
      {"role": "user", "content": "Explain how this model is being served."}
    ],
    "stream": true
  }'
```

Applications using an OpenAI-compatible client can point its base URL to `http://localhost/v1`. Additional task endpoints and backend-specific compatibility details are covered in the [inference API guide](docs/integrations/inference-apis.md).

## Deployment choices

| Environment | Recommended documentation |
| --- | --- |
| Initial server and worker setup | [Installation](docs/installation/installation.md) and [system requirements](docs/installation/requirements.md) |
| Kubernetes deployment | [Helm installation](docs/installation/helm.md) |
| Restricted or disconnected networks | [Air-gapped installation](docs/installation/air-gapped.md) |
| External identity provider | [Single sign-on](docs/user-guide/sso.md) |
| External monitoring services | [Observability configuration](docs/user-guide/observability.md) |
| Environment-specific runtime settings | [Environment variables](docs/environment-variables.md) and [CLI reference](docs/cli-reference/start.md) |

The server uses a SQL datastore, with embedded PostgreSQL in the default packaged deployment and external database options documented in the requirements. Worker registration, routing reachability, model storage, and observability endpoints should be planned together for multi-host installations.

## Developing L2M Manage

### Technology and source map

| Layer | Technology | Where to start |
| --- | --- | --- |
| Management APIs | Python, FastAPI, Pydantic | [`l2m_manage/routes/`](l2m_manage/routes/), [`l2m_manage/schemas/`](l2m_manage/schemas/) |
| Resource orchestration | Controllers, scheduler, placement policies | [`l2m_manage/server/`](l2m_manage/server/), [`l2m_manage/scheduler/`](l2m_manage/scheduler/), [`l2m_manage/policies/`](l2m_manage/policies/) |
| Worker execution | Device detection and backend lifecycle management | [`l2m_manage/worker/`](l2m_manage/worker/), [`l2m_manage/detectors/`](l2m_manage/detectors/) |
| Gateway integration | Higress configuration and API routing | [`l2m_manage/gateway/`](l2m_manage/gateway/) |
| Persistent state | SQLModel, SQLAlchemy, Alembic | [`l2m_manage/migrations/`](l2m_manage/migrations/) |
| Web console | React, TypeScript, Umi, Ant Design | [`ui/`](ui/) |
| Telemetry | Prometheus, Grafana, OpenTelemetry | [`l2m_manage/observability/`](l2m_manage/observability/), [`l2m_manage/monitoring/`](l2m_manage/monitoring/) |
| Packaging | Docker, Helm, Python distributions | [`pack/`](pack/), [`charts/`](charts/), [`pyproject.toml`](pyproject.toml) |
| Verification | Python and console tests | [`tests/`](tests/), [`ui/scripts/test.mjs`](ui/scripts/test.mjs) |

The distribution and command are **`l2m-manage`**, Python imports use **`l2m_manage`**, and environment settings use the **`L2M_MANAGE_`** prefix. Keeping these interfaces explicit makes scripts, documentation, and deployment configuration easier to maintain together.

### Build and verification workflow

Use **Python 3.11 or 3.12**, **Node.js 22 or newer**, **pnpm 9.3**, and **uv**. Prepare dependencies according to the [development guide](docs/development.md) before running the following commands.

```bash
# Build console assets into the application, then package Python distributions.
make build-ui
uv build

# Check product references and Python style.
python3 hack/check_branding.py
make lint

# Run backend and console verification with prepared dependencies.
uv run --no-sync pytest
pnpm --dir ui test
pnpm --dir ui check:locales
pnpm --dir ui build
```

Use focused tests while changing a subsystem, then run the checks relevant to the final change. Backend integrations, API schemas, generated clients, database migrations, and console behavior should evolve together when a feature crosses those boundaries.

Natural extension points include custom inference backend definitions, deployment recipes, model catalogs, placement policies, provider integrations, metrics mappings, and console pages. Preserve API authorization and organization scoping when adding management features. See [`AGENTS.md`](AGENTS.md) for repository conventions.

## Find the next guide

- **Operate a model:** [model catalogs](docs/user-guide/model-catalog.md), [model files](docs/user-guide/model-file-management.md), [deployments](docs/user-guide/model-deployment-management.md).
- **Manage compute:** [clusters](docs/user-guide/cluster-management.md), [GPU instances](docs/user-guide/gpuservice-instances.md), [storage](docs/user-guide/gpuservice-storage.md).
- **Connect applications:** [inference APIs](docs/integrations/inference-apis.md), [MCP](docs/integrations/mcp-server.md), [agent skills](docs/integrations/agent-skills.md).
- **Diagnose a problem:** [troubleshooting](docs/troubleshooting.md), [monitoring](docs/user-guide/observability.md), [benchmarking](docs/user-guide/benchmarking.md).
- **Understand internals:** [architecture](docs/architecture.md), [scheduler](docs/scheduler.md), [API reference](docs/api-reference.md).

## License

L2M Manage is distributed under the [Apache License 2.0](LICENSE). Applicable attribution and third-party notices are maintained in [NOTICE](NOTICE).

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
