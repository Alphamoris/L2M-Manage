---
translation_status: translated
template: overview.html
---

<br>

<p align="center">

</p>

<br>

<p align="center">


</p>

<!-- github-buttons -->

# Genel Bakış { #overview }

L2M Manage, AI modellerini sunmak ve GPU örnekleri sağlamak için açık kaynaklı bir GPU küme yöneticisidir. vLLM, SGLang, TensorRT-LLM veya kendi çıkarım motorlarınızı yapılandırıp düzenler ve talep üzerine SSH ile erişilebilen GPU örnekleri başlatmanıza olanak tanır.

<div class="grid cards" markdown>

-   :material-server-network:{ .lg .middle .icon-blue } __Çok Kümeli GPU Yönetimi__

    ---

    Şirket içi sunucular, Kubernetes ve bulut sağlayıcıları genelinde GPU kümelerini yönetir. Model dağıtımları ve GPU örnekleri için yapılandırılabilir VRAM ve hesaplama kaynağı tahsisleriyle GPU dilimlemeyi destekler.

-   :material-engine-outline:{ .lg .middle .icon-green } __Takılabilir Çıkarım Motorları__

    ---

    vLLM, SGLang ve TensorRT-LLM gibi yüksek performanslı çıkarım motorlarını otomatik olarak yapılandırır. Gerektiğinde özel çıkarım motorları da ekleyebilirsiniz.

-   :material-speedometer:{ .lg .middle .icon-red } __Performans İçin Optimize Edilmiş__

    ---

    Düşük gecikme veya yüksek verim için önceden ayarlanmış modlar sunar. Prefill/decode ayrıştırmasını, platform tarafından yönetilen paylaşımlı KV önbelleğini ve spekülatif kod çözmeyi destekler.

-   :material-chart-line:{ .lg .middle .icon-green } __Yerleşik Performans Testleri__

    ---

    Auto Tune, eşzamanlılık düzeylerini veya istek hızlarını otomatik olarak değiştirerek en yüksek verimi veya hizmet düzeyi hedeflerinizi (SLO) karşılayan en yüksek eşzamanlılık düzeyini bulur.

-   :material-server-outline:{ .lg .middle .icon-blue } __GPU Örnekleri__

    ---

    Geliştirme, ince ayar ve etkileşimli iş yükleri için talep üzerine SSH ile erişilebilen GPU örnekleri başlatır.

-   :material-shield-check-outline:{ .lg .middle .icon-purple } __Kurumsal Düzeyde İşlemler__

    ---

    Otomatik arıza kurtarma, yük dengeleme, izleme, kimlik doğrulama ve erişim kontrolü için destek sunar.

</div>

## Mimari { #architecture }

L2M Manage, geliştirme ekiplerinin, BT organizasyonlarının ve hizmet sağlayıcılarının geniş ölçekte Hizmet Olarak Model sunmasına olanak tanır. LLM, ses, görüntü ve video modelleri için endüstri standardı API'leri destekler. Platform, yerleşik kullanıcı kimlik doğrulaması ve erişim kontrolünü, GPU performansının ve kullanımının gerçek zamanlı izlenmesini ve belirteç kullanımı ile API istek oranlarının ayrıntılı ölçümünü içerir.

Aşağıdaki şekil, tek bir L2M Manage sunucusunun hem şirket içi hem de bulut ortamlarında birden fazla GPU kümesini nasıl yönetebileceğini göstermektedir. L2M Manage zamanlayıcı, kaynak kullanımını en üst düzeye çıkarmak için GPU'ları tahsis eder ve optimum performans için uygun çıkarım motorlarını seçer. Yöneticiler ayrıca entegre Grafana ve Prometheus kontrol panelleri aracılığıyla sistem sağlığına ve ölçümlere ilişkin tam görünürlük elde eder.



## Bir Bakışta Küme Görünürlüğü { #cluster-visibility-at-a-glance }

[L2M Manage Enterprise](/help/enterprise/)'deki GPU Küme Topolojisi görünümü, gerçek zamanlı kullanım, tahsis ve sağlık durumuyla birlikte tüm filonuzun (her çalışan, GPU ve model dağıtımı) tek bir yerde canlı, kuşbakışı görünümünü sağlar.



## Optimize Edilmiş Çıkarım Performansı { #optimized-inference-performance }

L2M Manage'in otomatik motor seçimi ve parametre optimizasyonu, kutudan çıktığı haliyle güçlü çıkarım performansı sunar. Aşağıdaki şekil, varsayılan vLLM yapılandırmalarına göre aktarım hızı iyileştirmelerini göstermektedir:



Ayrıntılı kıyaslama yöntemleri ve sonuçları için [Çıkarım Performans Laboratuvarımızı](performance-lab/overview.md) ziyaret edin.

L2M Manage'in yerleşik performans testleriyle dağıtımınızın ne kadar yük kaldırabileceğini keşfedin. **Auto Tune**, yükü uyarlanabilir biçimde ayarlayarak en yüksek verimi veya hizmet düzeyi hedeflerinizi (SLO) karşılayan en yüksek eşzamanlılık düzeyini otomatik olarak bulur. Ayrıntılı verim ve gecikme grafikleri kapasite planlamasına yol gösterir.



## Desteklenen Hızlandırıcılar { #supported-accelerators }

L2M Manage, yapay zeka çıkarımı için çok çeşitli hızlandırıcıları destekler:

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

Ayrıntılı gereksinimler ve kurulum talimatları için [Yükleme Gereksinimleri](installation/requirements.md) belgelerine bakın.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
