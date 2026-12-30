---
translation_status: translated
---

# Hızlı Başlangıç { #quickstart }

Bu kılavuz, L2M Manage'i kendi kendine barındırılan GPU sunucularında çalıştırma konusunda size yol gösterir. [bulut GPU'larını](./tutorials/adding-gpucluster-using-digitalocean.md) kullanmak veya [mevcut bir Kubernetes kümesiyle](./tutorials/adding-gpucluster-using-kubernetes.md) entegre etmek için ilgili eğitimlere bakın.

!!! info "Önkoşullar"

    1. En az bir NVIDIA GPU'ya sahip bir düğüm. Diğer GPU türleri için lütfen bir çalışan eklerken L2M Manage kullanıcı arayüzündeki yönergeleri kontrol edin veya daha fazla ayrıntı için [Kurulum belgelerine](./installation/requirements.md) bakın.
    2. NVIDIA sürücüsünün, [Docker](https://docs.docker.com/engine/install/) ve [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html)'in çalışan düğümde yüklü olduğundan emin olun.
    3. **(İsteğe bağlı)** L2M Manage sunucusunu barındırmak için bir CPU düğümü. L2M Manage sunucusu GPU gerektirmez ve yalnızca CPU içeren bir makinede çalışabilir. [Docker](https://docs.docker.com/engine/install/) kurulu olmalıdır. Docker Desktop (Windows ve macOS için) de desteklenmektedir. Özel bir CPU düğümü yoksa L2M Manage sunucusu, GPU çalışan düğümüyle aynı makineye kurulabilir.
    4. L2M Manage çalışan düğümleri için yalnızca Linux desteklenir. Windows kullanıyorsanız WSL2 kullanmayı düşünün ve Docker Desktop'ı kullanmaktan kaçının. macOS, L2M Manage çalışan düğümleri için desteklenmez.

## L2M Manage'i yükleyin { #install-l2m-manage }

[Docker](https://docs.docker.com/engine/install/) kullanarak L2M Manage sunucusunu kurmak ve başlatmak için aşağıdaki komutu çalıştırın:

```bash
sudo docker run -d --name l2m-manage \
    --restart unless-stopped \
    --stop-timeout 60 \
    -p 80:80 \
    --volume l2m-manage-data:/var/lib/l2m-manage \
    l2m-manage/l2m-manage
```

??? Note "Alternatif: Quay Container Registry Mirror'ı kullanın"

    Docker Hub'dan görüntü alamıyorsanız veya indirme işlemi çok yavaşsa kayıt defterinizi `quay.io`'e yönlendirerek Quay Container Registry aynamızı kullanabilirsiniz:

    ```bash
    sudo docker run -d --name l2m-manage \
        --restart unless-stopped \
        --stop-timeout 60 \
        -p 80:80 \
        --volume l2m-manage-data:/var/lib/l2m-manage \
        quay.io/l2m-manage/l2m-manage \
        --system-default-container-registry quay.io
    ```

L2M Manage başlangıç günlüklerini kontrol edin:

```bash
sudo docker logs -f l2m-manage
```

L2M Manage başladıktan sonra varsayılan yönetici şifresini almak için aşağıdaki komutu çalıştırın:

```bash
sudo docker exec l2m-manage cat /var/lib/l2m-manage/initial_admin_password
```

Tarayıcınızı açın ve L2M Manage kullanıcı arayüzüne erişmek için `http://your_host_ip` seçeneğine gidin. Giriş yapmak için varsayılan kullanıcı adı olan `admin`'i ve yukarıda aldığınız şifreyi kullanın.

## GPU Kümesi Kurma { #set-up-a-gpu-cluster }

1. L2M Manage kullanıcı arayüzünde `Clusters` sayfasına gidin.

2. `Add Cluster` düğmesine tıklayın.

3. Küme sağlayıcısı olarak `Docker`'ı seçin.

4. Yeni küme için `Name` ve `Description` alanlarını doldurun ve ardından `Save` düğmesine tıklayın.

5. `Add Worker` adımlarını izleyin. `Run command` adımındaki Docker komutu, çalışan düğümün kaydı için gereken küme kayıt belirtecini içerir. Aşağıdaki örnekte `your_cluster_registration_token` bu belirtecin yerini tutar.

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

6. Çalışan düğümü L2M Manage sunucusuna bağlamak için komutu çalıştırın.

7. Çalışan düğüm başarıyla bağlandıktan sonra L2M Manage kullanıcı arayüzündeki `Workers` sayfasında görünecektir.

## Bir Model Dağıtın { #deploy-a-model }

1. L2M Manage kullanıcı arayüzünde `Catalog` sayfasına gidin.

2. Mevcut modeller listesinden `Qwen3.5-0.8B` modelini seçin.

3. Dağıtım uyumluluğu kontrolleri başarılı olduktan sonra modeli dağıtmak için `Save` düğmesine tıklayın.



4. L2M Manage model dosyalarını indirmeye ve modeli dağıtmaya başlayacaktır. Dağıtım durumu `Running` gösterdiğinde model başarıyla dağıtılmıştır.

!!! note

    L2M Manage, modelleri çalıştırmak için konteynerleri kullanır. İlk kez model dağıtımında, model dosyalarının ve kapsayıcı görüntülerinin indirilmesi biraz zaman alabilir. Dağıtım ilerlemesini izlemek için kullanıcı arayüzünde `View Logs` seçeneğine tıklayabilirsiniz.



5. Gezinme menüsünde `Playground - Chat` seçeneğine tıklayın, sağ üstteki `Model` açılır menüsünden `qwen3.5-0.8b` modelinin seçildiğini kontrol edin. Artık kullanıcı arayüzü oyun alanında modelle sohbet edebilirsiniz.



## Modeli API aracılığıyla kullanın { #use-the-model-via-api }

1. `Access Control` > `API Keys` sayfasına gidin, ardından `New API Key` düğmesine tıklayın.

2. `Name` alanını doldurun ve `Save` düğmesine tıklayın.

3. Oluşturulan API anahtarını kopyalayın ve güvenli bir yere kaydedin. Oluşturulduğunda yalnızca bir kez görebileceğinizi lütfen unutmayın.

4. Artık L2M Manage tarafından sağlanan OpenAI uyumlu API uç noktalarına erişmek için API anahtarını kullanabilirsiniz. Örneğin, curl'u aşağıdaki gibi kullanın:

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

## Temizleme { #cleanup }

Dağıtılan modeli kullanmayı tamamladıktan sonra, L2M Manage kullanıcı arayüzünde `Deployments` sayfasına gidebilir ve kaynakları boşaltmak için modeli silebilirsiniz.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
