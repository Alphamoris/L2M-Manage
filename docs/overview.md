---
template: overview.html
---

<br>

<p align="center">

</p>

<br>

<p align="center">


</p>

<!-- github-buttons -->

# Overview

L2M Manage is an open-source GPU cluster manager for AI model serving and GPU instance provisioning. It configures and orchestrates inference engines — vLLM, SGLang, TensorRT-LLM, or your own — and lets you launch SSH-accessible GPU instances on demand.

<div class="grid cards" markdown>

-   :material-server-network:{ .lg .middle .icon-blue } __Multi-Cluster GPU Management__

    ---

    Manages GPU clusters across on-premises servers, Kubernetes, and cloud providers. Supports GPU slicing for model deployments and GPU instances, with configurable VRAM and compute allocations.

-   :material-engine-outline:{ .lg .middle .icon-green } __Pluggable Inference Engines__

    ---

    Automatically configures high-performance inference engines such as vLLM, SGLang, and TensorRT-LLM. You can also add custom inference engines as needed.

-   :material-speedometer:{ .lg .middle .icon-red } __Performance-Optimized Configurations__

    ---

    Offers pre-tuned modes for low latency or high throughput. Supports prefill/decode disaggregation, platform-managed shared KV cache, and speculative decoding.

-   :material-chart-line:{ .lg .middle .icon-green } __Built-in Benchmarking__

    ---

    Auto Tune automatically explores concurrency or request rates to find peak throughput or the highest concurrency that meets your service-level objectives (SLOs).

-   :material-server-outline:{ .lg .middle .icon-blue } __GPU Instances__

    ---

    Launches SSH-accessible GPU instances on demand for development, fine-tuning, and interactive workloads.

-   :material-shield-check-outline:{ .lg .middle .icon-purple } __Enterprise-Grade Operations__

    ---

    Offers support for automated failure recovery, load balancing, monitoring, authentication, and access control.

</div>

## Architecture

L2M Manage enables development teams, IT organizations, and service providers to deliver Model-as-a-Service at scale. It supports industry-standard APIs for LLM, voice, image, and video models. The platform includes built-in user authentication and access control, real-time monitoring of GPU performance and utilization, and detailed metering of token usage and API request rates.

The figure below illustrates how a single L2M Manage server can manage multiple GPU clusters across both on-premises and cloud environments. The L2M Manage scheduler allocates GPUs to maximize resource utilization and selects the appropriate inference engines for optimal performance. Administrators also gain full visibility into system health and metrics through integrated Grafana and Prometheus dashboards.



## Cluster Visibility at a Glance

The GPU Cluster Topology view in [L2M Manage Enterprise](/help/enterprise/) provides a live, bird's-eye view of your entire fleet — every worker, GPU, and model deployment in one place, with real-time utilization, allocation, and health status.



## Optimized Inference Performance

L2M Manage's automated engine selection and parameter optimization deliver strong inference performance out of the box. The following figure shows throughput improvements over default vLLM configurations:



For detailed benchmarking methods and results, visit our [Inference Performance Lab](performance-lab/overview.md).

Discover what your deployment can handle with L2M Manage's built-in benchmarking. **Auto Tune** adaptively adjusts load to uncover peak throughput or find the highest concurrency that meets your service-level objectives (SLOs), with detailed throughput and latency charts to guide capacity planning.



## Supported Accelerators

L2M Manage supports a wide range of accelerators for AI inference:

<div class="logo-tile-grid">
    <div class="logo-tile" data-tooltip="NVIDIA GPU">

    </div>
    <div class="logo-tile" data-tooltip="AMD GPU">

    </div>
    <div class="logo-tile" data-tooltip="Ascend NPU">

    </div>
    <div class="logo-tile" data-tooltip="Hygon DCU">

    </div>
    <div class="logo-tile" data-tooltip="T-Head PPU">

    </div>
    <div class="logo-tile" data-tooltip="MetaX GPU">

    </div>
    <div class="logo-tile" data-tooltip="MThreads GPU">

    </div>
    <div class="logo-tile" data-tooltip="Iluvatar GPU">

    </div>
    <div class="logo-tile" data-tooltip="Cambricon MLU">

    </div>
    <div class="logo-tile" data-tooltip="Intel GPU">

    </div>
    <div class="logo-tile" data-tooltip="Denglin GPU">

    </div>
</div>

For detailed requirements and setup instructions, see the [Installation Requirements](installation/requirements.md) documentation.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
