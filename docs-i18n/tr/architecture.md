---
translation_status: translated
---

# Mimari { #architecture }

Aşağıdaki şema L2M Manage mimarisinin üst düzey görünümünü sağlar.



Aşağıdaki diyagram dahili bileşenleri ve bunların etkileşimlerini detaylandırmaktadır.



### Sunucu { #server }

L2M Manage sunucusu aşağıdaki bileşenlerden oluşur:

- **API Sunucusu:** İstemcilerin sistemle etkileşime girmesi için RESTful bir arayüz sağlar. Kimlik doğrulama ve yetkilendirme işlemlerini gerçekleştirir.
- **Zamanlayıcı:** Model örneklerini çalışanlara atamaktan sorumludur.
- **Kontrolörler:** Sistemdeki kaynakların durumunu yönetir. Örneğin, istenen sayıda kopyayla eşleşecek şekilde model örneklerinin kullanıma sunulmasını ve ölçeklendirilmesini yönetiyorlar.

### İşçi { #worker }

L2M Manage çalışanı aşağıdaki bileşenlerden oluşur:

- **L2M Manage Çalışma Zamanı:** GPU cihazlarını algılar ve model örneklerini dağıtmak için konteyner çalışma zamanı ile etkileşime girer.
- **Serving Manager:** Çalışandaki model örneklerinin yaşam döngüsünü yönetir.
- **Metrik Aktarıcı:** Model örnekleri ve performanslarıyla ilgili metrikleri dışa aktarır.

### Yapay Zeka Ağ Geçidi { #ai-gateway }

AI Ağ Geçidi, istemcilerden gelen API isteklerini yönetir. Talepleri, talep edilen modele göre uygun model örneklerine yönlendirir. L2M Manage, API yönlendirme ve yük dengeleme için [Higress](https://github.com/alibaba/higress)'i kullanır.

Ağ geçidi yalnızca çıkarım veri yolunda durmak üzere tasarlanmıştır. Çalışan kontrol düzlemi trafiği — kayıt, kalp atışları, model/örnek watch'ları ve `tunnel` modu WebSocket'i — her çalışandan sunucuya gider; ancak varsayılan olarak sunucunun *dış* URL'sini kullanır ve Helm'de bu genellikle ağ geçididir. Bu trafiği ağ geçidinden uzak tutmak bir yapılandırma adımıdır, mimarinin garanti ettiği bir şey değildir. Bu yapılandırma olmadan ağ geçidi arızası tüm çalışanları keser — [Çalışanları Sunucuya Doğrudan Bağlama](installation/helm.md#connecting-workers-directly-to-the-server) bölümüne bakın. Ağ geçidi kaynak boyutlandırması için [Higress Ağ Geçidi Kaynak Boyutlandırma](installation/helm.md#sizing-the-higress-gateway) bölümüne bakın.

### SQL Veritabanı { #sql-database }

L2M Manage sunucusu veri deposu olarak bir SQL veritabanına bağlanır. L2M Manage varsayılan olarak Gömülü PostgreSQL kullanır, ancak bunu harici bir veritabanı kullanacak şekilde de yapılandırabilirsiniz. Uyumlu veritabanlarının ve doğrulanmış sürümlerin listesi için [Veritabanı Gereksinimleri](installation/requirements.md#database-requirements)'e bakın.

### Çıkarım Sunucusu { #inference-server }

Çıkarım sunucuları, çıkarım görevlerini gerçekleştiren arka uçlardır. L2M Manage, yerleşik çıkarım sunucusu olarak [vLLM](https://github.com/vllm-project/vllm), [SGLang](https://github.com/sgl-project/sglang), [Ascend MindIE](https://www.hiascend.com/en/software/mindie) ve [VoxBox](https://github.com/gpustack/vox-box)'yi destekler. Ayrıca özel çıkarım arka uçları da ekleyebilirsiniz.

### Ray { #ray }

[Ray](https://ray.io), L2M Manage'in dağıtılmış vLLM'yi çalıştırmak için kullandığı dağıtılmış bir bilgi işlem çerçevesidir. L2M Manage, birden fazla çalışan arasında dağıtılmış vLLM'yi çalıştırmak için isteğe bağlı olarak Ray kümesini önyükler.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
