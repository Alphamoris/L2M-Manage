---
translation_status: translated
---

# Dağıtılmış vLLM ile DeepSeek R1 671B'yi Çalıştırma { #running-deepseek-r1-671b-with-distributed-vllm }

Bu eğitim, bir L2M Manage kümesinde **Distributed vLLM** kullanarak orijinal **DeepSeek R1 671B**'yi yapılandırma ve çalıştırma sürecinde size rehberlik eder. Modelin son derece büyük boyutundan dolayı, genellikle birden fazla çalışana dağıtılmış çıkarım yapılması gerekir.

L2M Manage, vLLM kullanarak dağıtılmış çıkarımın kolay kurulumunu ve düzenlenmesini sağlayarak DeepSeek R1 gibi büyük modellerin minimum manuel yapılandırmayla çalıştırılmasını mümkün kılar.

## Önkoşullar { #prerequisites }

Başlamadan önce aşağıdaki gereksinimlerin karşılandığından emin olun:

- Her biri gerekli GPU'larla donatılmış yeterli sayıda Linux düğümüne erişiminiz var. Örneğin:

<div class="center-table" markdown>

| **GPU** | **Düğüm Sayısı** |
| ---------------- | ------------------- |
| H100/H800:8      | 2                   |
| A100/A800-80GB:8 | 4                   |
| A100/A800:8      | 8                   |

</div>
- Optimum performans için NVLink veya InfiniBand gibi yüksek hızlı ara bağlantılar önerilir.
- Model dosyaları her düğümde aynı yola indirilmelidir. L2M Manage anında model indirmeyi desteklerken, ağ hızına bağlı olarak zaman alıcı olabileceğinden ön indirme önerilir.

!!! note

    - Bu eğitimde, her biri 8 A800-80GB GPU ile donatılmış ve 200G InfiniBand aracılığıyla bağlanan 4 düğümden oluşan bir kurulum varsayıyoruz.
    - A100/A800 GPU'lar, orijinal olarak DeepSeek R1 tarafından kullanılan FP8 hassasiyetini desteklemez. Bu nedenle [Unsloth](https://huggingface.co/unsloth/DeepSeek-R1-BF16)'in BF16 versiyonunu kullanıyoruz.

## Adım 1: L2M Manage Sunucusunu Kurun { #step-1-install-l2m-manage-server }

[Installation](../installation/installation.md)'e göre L2M Manage sunucusunu başlatmak için aşağıdaki komutu kullanabilirsiniz:

```bash
sudo docker run -d --name l2m-manage \
    --restart unless-stopped \
    -p 80:80 \
    --volume l2m-manage-data:/var/lib/l2m-manage \
    --volume /path/to/your/model:/path/to/your/model \
    l2m-manage/l2m-manage

```

!!! note

    - `/path/to/your/model`'i gerçek yolla değiştirin.

L2M Manage sunucusu açıldıktan ve çalışmaya başladıktan sonra, başlangıç yönetici şifresini almak için aşağıdaki komutları çalıştırın:

```bash
sudo docker exec l2m-manage \
    cat /var/lib/l2m-manage/initial_admin_password

```

## Adım 2: L2M Manage Kullanıcı Arayüzü'ne erişin { #step-2-access-l2m-manage-ui }

`admin` kullanıcısını ve elde edilen şifreyi kullanarak L2M Manage kullanıcı arayüzünde oturum açın.

```
http://your_l2m_manage_server_ip_or_hostname
```

## Adım 3: L2M Manage Workers'ı yükleyin { #step-3-install-l2m-manage-workers }

L2M Manage kullanıcı arayüzünde `Workers` sayfasına gidin, işçi ekleme komutunu almak için `Add Worker` düğmesine tıklayın.

Ve ardından **her çalışan düğümünde**, bir L2M Manage çalışanını başlatmak için çalışan ekleme komutunu çalıştırın:

```bash
sudo docker run -d --name l2m-manage \
    --restart unless-stopped \
    --privileged \
    --network host \
    --volume /var/run/docker.sock:/var/run/docker.sock \
    --volume l2m-manage-data:/var/lib/l2m-manage \
    --volume /path/to/your/model:/path/to/your/model \
    --runtime nvidia \
    l2m-manage/l2m-manage \
    --server-url http://your_l2m_manage_server_ip_or_hostname \
	--token your_l2m_manage_cluster_token

```

!!! note

    - Yer tutucu yollarını, IP adresini/ana bilgisayar adını ve küme belirtecini uygun şekilde değiştirin.
    - `/path/to/your/model`'i, sisteminizde DeepSeek R1 model dosyalarının depolandığı gerçek yolla değiştirin.

Tüm çalışanlar eklendikten sonra L2M Manage kullanıcı arayüzüne geri dönün.

Tüm çalışanların Hazır durumda olduğunu ve GPU'larının listelendiğini doğrulamak için `Workers` sayfasına gidin.



## Adım 4: DeepSeek R1 Modelini Dağıtın { #step-4-deploy-the-deepseek-r1-model }

1. `Deployments` sayfasına gidin.
2. `Deploy Model`'a tıklayın.
3. Kaynağınız olarak `Local Path`'ı seçin.
4. `Name` alanına bir ad girin (ör. `DeepSeek-R1`).
5. Her çalışan düğümde DeepSeek R1 model dosyalarını içeren dizin olarak `Model Path`'ı belirtin.
6. `Backend`'nin `vLLM` olarak ayarlandığından emin olun.
7. Uyumluluk kontrolünü geçtikten sonra dağıtmak için `Save` seçeneğine tıklayın.



## Adım 5: Dağıtımı İzleyin { #step-5-monitor-deployment }

Dağıtım durumunu `Deployments` sayfasından izleyebilirsiniz. GPU ve çalışan kullanımını görüntülemek için `distributed across workers`'in üzerine gelin. Model yükleme ilerlemesini gösteren gerçek zamanlı günlükleri görmek için `View Logs`'ye tıklayın. Modelin yüklenmesi birkaç dakika sürebilir.



Model çalıştıktan sonra GPU kullanımını kontrol etmek için `Workers` sayfasına gidin. Varsayılan olarak vLLM, GPU belleğinin %90'ını kullanır. Bunu model yapılandırma ayarlarından ayarlayabilirsiniz.



## Adım 6: Çıkarımı Oyun Alanı Aracılığıyla Çalıştırın { #step-6-run-inference-via-playground }

Model dağıtıldıktan ve çalıştırıldıktan sonra L2M Manage Playground'u kullanarak test edebilirsiniz.

1. `Playground` -> `Chat` seçeneğine gidin.
2. Yalnızca bir model dağıtılırsa varsayılan olarak seçilecektir. Aksi takdirde, `DeepSeek-R1` seçeneğini seçmek için açılır menüyü kullanın.
3. İstemleri girin ve modelle etkileşime geçin.



Eşzamanlı çıkarım senaryolarını test etmek için `Compare` sekmesini de kullanabilirsiniz.



Artık DeepSeek R1 671B'yi Dağıtılmış vLLM'yi kullanarak L2M Manage kümesinde başarıyla dağıttınız ve çalıştırdınız. Modelin performansını ve yeteneklerini kendi uygulamalarınızda keşfedin.

Daha fazla yardım için L2M Manage topluluğu veya destek ekibiyle iletişime geçmekten çekinmeyin.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
