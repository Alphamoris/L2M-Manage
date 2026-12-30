# FAQ

## Support Matrix

### Hybrid Cluster Support

L2M Manage supports heterogeneous clusters spanning NVIDIA, AMD, Ascend NPUs, Hygon DCUs, T-Head PPUs, MetaX, Moore Threads, Iluvatar, Cambricon, Intel GPUs and Denglin GPUs, and works across both AMD64 and ARM64 architectures.

### Distributed Inference Support

**Single-Node Multi-GPU**

- [x] vLLM
- [x] SGLang
- [x] MindIE

**Multi-Node Multi-GPU**

- [x] vLLM
- [x] SGLang
- [x] MindIE

!!! tip

    Related documentations:

    **vLLM**: [Distributed Inference and Serving](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/)

    **SGLang**: [Multi-Node Deployment](https://docs.sglang.io/references/multi_node_deployment/multi_node_index.html)

    **MindIE**: [Multi-Node Inference](https://www.hiascend.com/document/detail/zh/mindie/20RC2/envdeployment/instg/mindie_instg_0027.html)

## Installation

### How can I change the registered worker name?

You can set it to a custom name using the `--worker-name` flag when running L2M Manage:

```diff
sudo docker run -d --name l2m-manage \
    ...
    l2m-manage/l2m-manage \
+    --worker-name New-Name
```

### How can I change the registered worker IP?

You can set it to a custom IP using the `--worker-ip` flag when running L2M Manage:

```diff
sudo docker run -d --name l2m-manage \
    ...
    l2m-manage/l2m-manage \
+    --worker-ip xx.xx.xx.xx
```

### Where are L2M Manage's data stored?

When running the L2M Manage container, the Docker volume is mounted using `--volume/-v` parameter. The default data path is under the Docker data directory, specifically in the volumes subdirectory, and the default path is:

```bash
/var/lib/docker/volumes/l2m-manage-data/_data
```

You can check it by the following method:

```bash
docker volume ls
docker volume inspect l2m-manage-data
```

If you need to change it to a custom path, modify the mount configuration when running container. For example, to mount the host directory `/data/l2m-manage`:

```diff
sudo docker run -d --name l2m-manage \
    ...
    --volume /var/run/docker.sock:/var/run/docker.sock \
-    --volume l2m-manage-data:/var/lib/l2m-manage \
+    --volume /data/l2m-manage:/var/lib/l2m-manage \
    ...
    l2m-manage/l2m-manage
```

### Where are model files stored?

When running the L2M Manage container, the Docker volume is mounted using `--volume/-v` parameter. The default cache path is under the Docker data directory, specifically in the volumes subdirectory, and the default path is:

```bash
/var/lib/docker/volumes/l2m-manage-data/_data/cache
```

You can check it by the following method:

```bash
docker volume ls
docker volume inspect l2m-manage-data
```

If you need to change it to a custom path, modify the mount configuration when running container.

For example, to mount the host directory `/data/model-cache`:

```diff
sudo docker run -d --name l2m-manage \
    ...
    --volume l2m-manage-data:/var/lib/l2m-manage \
+    --volume /data/model-cache:/var/lib/l2m-manage/cache \
    ...
    l2m-manage/l2m-manage
```

### Can I run multiple L2M Manage workers on the same host?

No. L2M Manage supports only one worker per host (one per Docker daemon or Kubernetes node). Running multiple workers on the same host—including running a standalone worker alongside a server started with `--enable-worker`—is not supported and causes conflicts:

- **Orphan workload cleanup**: Each worker cleans up runtime workloads on the host that are not assigned to itself, which can delete another worker's running model containers.
- **Resource double-counting**: Each worker reports the host's GPUs, CPU, memory, and disk, causing the scheduler to over-allocate shared hardware.
- **Port collisions**: Port reservations only track a single worker process, so workers sharing the host network can collide on service, Ray, and engine ports.

To run the server and a standalone worker on the same machine, start the server without `--enable-worker` and run a single standalone worker. To target specific GPUs on a host, run one worker and use manual GPU selection when deploying models.

!!! note

    For testing purposes only, you can set a large `L2M_MANAGE_WORKER_ORPHAN_WORKLOAD_CLEANUP_GRACE_PERIOD` (for example, `99999`) on each worker to delay automatic orphan cleanup, along with separate data directories, ports, and `GPUSTACK_RUNTIME_DEPLOY_MIRRORED_NAME`. Workloads older than the grace period are still removed, and this setup is not supported for production use.

---

## Managing Models

### How can I deploy the model from Hugging Face?

To deploy models from Hugging Face, the server node and the worker nodes where the model instances are scheduled must have access to Hugging Face, or you can use a mirror.

For example, configure the `hf-mirror.com` mirror:

```diff
sudo docker run -d --name l2m-manage \
+    -e HF_ENDPOINT=https://hf-mirror.com \
    ...
    l2m-manage/l2m-manage
```

---

### How can I deploy the model from Local Path?

When deploying models from Local Path, ensure the model path is accessible on the target workers.

If the model is stored on a specific worker, you can use the worker selector to deploy the model to that worker.

Another option is to mount a shared storage across multiple nodes.

The model files must also be mounted into the container, and the host directory and the container mount path must be identical.

When deploying Safetensors models from Local Path, the path **must point to the absolute path of the model directory which contain `*.safetensors`, `config.json`, and other files**.

When deploying GGUF models from Local Path, the path **must point to the absolute path of the `.gguf` file**. For sharded model files, use the absolute path of the first `.gguf` file (00001).

---

### What should I do if the model is stuck in `Pending` state?

`Pending` means that no workers currently meet the model's requirements. Hover over the `Pending` status to view the reason.

First, check the `Workers` section to ensure that the worker status is Ready.

Then, each backend has its own handling logic. For example, for vLLM:

vLLM requires that all GPUs have more than 90% of their memory available by default (controlled by the `--gpu-memory-utilization` parameter). Ensure that there is enough allocatable GPU memory exceeding 90%. Note that even if other models are in an `Error` or `Downloading` state, the GPU memory has already been allocated.

If all GPUs have more than 90% available memory but still show `Pending`, it indicates insufficient memory. For `safetensors` models, the required GPU memory (GB) can be estimated as:

```
GPU Memory (GB) = Model weight size (GB) * 1.2 + 2
```

If the allocatable GPU memory is less than 90%, but you are sure the model can run with a lower allocation, you can adjust the `--gpu-memory-utilization` parameter. For example, add `--gpu-memory-utilization=0.5` in `Edit Model` → `Advanced` → `Backend Parameters` to allocate 50% of the GPU memory.

**Note**: If the model encounters an error after running and the logs show `CUDA: out of memory`, it means the allocated GPU memory is insufficient. You will need to further adjust `--gpu-memory-utilization`, add more resources, or deploy a smaller model.

The context size for the model also affects the required GPU memory. You can adjust the `--max-model-len` parameter (or `--context-length` for SGLang) to set a smaller context. During deployment evaluation in the UI, L2M Manage recommends a resource-aware default up to `131072` (falling back to `8192` on tight GPUs) and pre-populates it in backend parameters. If this parameter is omitted when deploying via CLI/API, the backend uses the model's native maximum context length.

You can adjust it to a smaller context as needed, for example, `--max-model-len=2048`. However, keep in mind that the max tokens for each inference request cannot exceed the value of `--max-model-len`. Therefore, setting a very small context may cause inference truncation.

The `--enforce-eager` parameter also helps reduce GPU memory usage. However, this parameter in vLLM forces the model to execute in eager execution mode, meaning that operations are executed immediately as they are called, rather than being deferred for optimization in graph-based execution (like in lazy execution). This can make the execution slower but easier to debug. However, it can also reduce performance due to the lack of optimizations provided by graph execution.

**SGLang** and **MindIE** follow a similar process, differing only in their parameters. For more information, see the [Built-in Inference Backends](user-guide/built-in-inference-backends.md) section.

---

### What should I do if the model is stuck in `Scheduled` state?

Try restarting the L2M Manage container where the model is scheduled. If the issue persists, check the worker logs [here](troubleshooting.md#view-l2m-manage-logs) to analyze the cause.

### What should I do if the model is stuck in `Error` state?

Hover over the `Error` status to view the reason. If there is a `View More` button, click it to check the error messages in the model logs and analyze the cause of the error.

### Why does the model fail to start when using a custom backend version based on the official vLLM image with `PYPI_PACKAGES_INSTALL`?

When deploying a model using a custom vLLM backend version based on the official vLLM image, the model may fail to start if `PYPI_PACKAGES_INSTALL` is used to install additional Python packages.

You may see an error similar to:

```bash
/l2m-manage-command-xxxxxxxx: 40: /path/to/your_model: Permission denied
```

This happens because the container starts with a custom command instead of the image’s default entrypoint.

In `Inference Backends` → `vLLM` → `Edit` → `Versions Config`, edit the corresponding version and set Override Image Entrypoint to:

```bash
vllm serve
```

### Why doesn’t deleting a model free up disk space?

This is to avoid re-downloading the model when redeploying. You need to clean it up in `Model Files` manually.

---

## Using Models

### How can I resolve the error: At most 1 image(s) may be provided in one request?

This is a limitation of vLLM. You can adjust the `--limit-mm-per-prompt` parameter in `Edit Model → Advanced → Backend Parameters` as needed. For example, `--limit-mm-per-prompt={"image": 4}` means that it supports up to 4 images per inference request, see the details [here](https://docs.vllm.ai/en/latest/configuration/engine_args/#-limit-mm-per-prompt).

---

## Managing L2M Manage

### How do I use L2M Manage behind a proxy?

We recommend passing standard proxy environment variables when running L2M Manage.

The following case demonstrates how to configure L2M Manage to forward all requests to the target proxy, except for requests to addresses specified in the NO_PROXY environment variable.

```bash
docker run -d --name l2m-manage \
    -e HTTPS_PROXY="http://proxy-server:port" \
    -e HTTP_PROXY="http://proxy-server:port" \
    -e NO_PROXY="127.0.0.1,10.0.0.0/8,192.168.0.0/16,172.16.0.0/16,localhost,cluster.local" \
    ...
```

!!! note

    - Replace the IP address/proxy address accordingly.
    - If your proxy requires authentication, use the format `http://username:password@proxy-server:port`. Be aware that special characters in passwords may need URL encoding.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
