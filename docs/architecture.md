# Architecture

The diagram below provides a high-level view of the L2M Manage architecture.



The diagram below details the internal components and their interactions.



### Server

The L2M Manage server consists of the following components:

- **API Server:** Provides a RESTful interface for clients to interact with the system. It handles authentication and authorization.
- **Scheduler:** Responsible for assigning model instances to workers.
- **Controllers:** Manages the state of resources in the system. For example, they handle the rollout and scaling of model instances to match the desired number of replicas.

### Worker

The L2M Manage worker consists of the following components:

- **L2M Manage Runtime:** Detects GPU devices and interacts with the container runtime to deploy model instances.
- **Serving Manager:** Manages the lifecycle of model instances on the worker.
- **Metric Exporter:** Exports metrics about the model instances and their performance.

### AI Gateway

The AI Gateway handles incoming API requests from clients. It routes requests to the appropriate model instances based on the requested model. L2M Manage uses [Higress](https://github.com/alibaba/higress) for API routing and load balancing.

The gateway is meant to sit on the inference data path only. Worker control traffic — registration, heartbeats, model/instance watches, and the `tunnel`-mode WebSocket — goes from each worker to the server, but by default it takes the server's *external* URL, which on Helm is usually the gateway; keeping it off the gateway is a configuration step, not something the architecture guarantees. Without it, a gateway failure disconnects every worker — see [Connecting Workers Directly to the Server](installation/helm.md#connecting-workers-directly-to-the-server). Gateway resource sizing is covered in [Sizing the Higress Gateway](installation/helm.md#sizing-the-higress-gateway).

### SQL Database

The L2M Manage server connects to a SQL database as the datastore. L2M Manage uses an Embedded PostgreSQL by default, but you can configure it to use an external database as well. See [Database Requirements](installation/requirements.md#database-requirements) for the list of compatible databases and verified versions.

### Inference Server

Inference servers are the backends that perform the inference tasks. L2M Manage supports [vLLM](https://github.com/vllm-project/vllm), [SGLang](https://github.com/sgl-project/sglang), [Ascend MindIE](https://www.hiascend.com/en/software/mindie) and [VoxBox](https://github.com/gpustack/vox-box) as the built-in inference server. You can also add custom inference backends.

### Ray

[Ray](https://ray.io) is a distributed computing framework that L2M Manage utilizes to run distributed vLLM. L2M Manage bootstraps Ray cluster on-demand to run distributed vLLM across multiple workers.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
