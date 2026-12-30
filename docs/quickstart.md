# Quickstart

This guide walks you through running L2M Manage on self-hosted GPU servers. To use [cloud GPUs](./tutorials/adding-gpucluster-using-digitalocean.md) or to integrate with an [existing Kubernetes cluster](./tutorials/adding-gpucluster-using-kubernetes.md), see the relevant tutorials.

!!! info "Prerequisites"

    1. A node with at least one NVIDIA GPU. For other GPU types, please check the guidelines in the L2M Manage UI when adding a worker, or refer to the [Installation documentation](./installation/requirements.md) for more details.
    2. Ensure the NVIDIA driver, [Docker](https://docs.docker.com/engine/install/) and [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html) are installed on the worker node.
    3. **(Optional)** A CPU node for hosting the L2M Manage server. The L2M Manage server does not require a GPU and can run on a CPU-only machine. [Docker](https://docs.docker.com/engine/install/) must be installed. Docker Desktop (for Windows and macOS) is also supported. If no dedicated CPU node is available, the L2M Manage server can be installed on the same machine as a GPU worker node.
    4. Only Linux is supported for L2M Manage worker nodes. If you use Windows, consider using WSL2 and avoid using Docker Desktop. macOS is not supported for L2M Manage worker nodes.

## Install L2M Manage

Run the following command to install and start the L2M Manage server using [Docker](https://docs.docker.com/engine/install/):

```bash
sudo docker run -d --name l2m-manage \
    --restart unless-stopped \
    --stop-timeout 60 \
    -p 80:80 \
    --volume l2m-manage-data:/var/lib/l2m-manage \
    l2m-manage/l2m-manage
```

??? Note "Alternative: Use Quay Container Registry Mirror"

    If you cannot pull images from Docker Hub or the download is very slow, you can use our Quay Container Registry mirror by pointing your registry to `quay.io`:

    ```bash
    sudo docker run -d --name l2m-manage \
        --restart unless-stopped \
        --stop-timeout 60 \
        -p 80:80 \
        --volume l2m-manage-data:/var/lib/l2m-manage \
        quay.io/l2m-manage/l2m-manage \
        --system-default-container-registry quay.io
    ```

Check the L2M Manage startup logs:

```bash
sudo docker logs -f l2m-manage
```

After L2M Manage starts, run the following command to get the default admin password:

```bash
sudo docker exec l2m-manage cat /var/lib/l2m-manage/initial_admin_password
```

Open your browser and navigate to `http://your_host_ip` to access the L2M Manage UI. Use the default username `admin` and the password you retrieved above to log in.

## Set Up a GPU Cluster

1. On the L2M Manage UI, navigate to the `Clusters` page.

2. Click the `Add Cluster` button.

3. Select `Docker` as the cluster provider.

4. Fill in the `Name` and `Description` fields for the new cluster, then click the `Save` button.

5. Follow the `Add Worker` steps. The Docker command in `Run command` includes the cluster registration token used to register the worker. The example below uses `your_cluster_registration_token` as a placeholder.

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

6. Execute the command on the worker node to connect it to the L2M Manage server.

7. After the worker node connects successfully, it will appear on the `Workers` page in the L2M Manage UI.

## Deploy a Model

1. Navigate to the `Catalog` page in the L2M Manage UI.

2. Select the `Qwen3.5-0.8B` model from the list of available models.

3. After the deployment compatibility checks pass, click the `Save` button to deploy the model.



4. L2M Manage will start downloading the model files and deploying the model. When the deployment status shows `Running`, the model has been deployed successfully.

!!! note

    L2M Manage uses containers to run models. The first-time model deployment may take some time to download the model files and container images. You can click `View Logs` in the UI to monitor the deployment progress.



5. Click `Playground - Chat` in the navigation menu, check that the model `qwen3.5-0.8b` is selected from the top-right `Model` dropdown. Now you can chat with the model in the UI playground.



## Use the model via API

1. Navigate to the `Access Control` > `API Keys` page, then click the `New API Key` button.

2. Fill in the `Name` and click the `Save` button.

3. Copy the generated API key and save it somewhere safe. Please note that you can only see it once on creation.

4. You can now use the API key to access the OpenAI-compatible API endpoints provided by L2M Manage. For example, use curl as the following:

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

## Cleanup

After you complete using the deployed model, you can go to the `Deployments` page in the L2M Manage UI and delete the model to free up resources.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
