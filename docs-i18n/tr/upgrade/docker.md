---
translation_status: translated
---

# Docker aracılığıyla yükseltme { #upgrade-via-docker }

Docker tabanlı L2M Manage kurulumunu, daha yeni bir imaj çekip kapları yeniden oluşturarak yükseltebilirsiniz.

Aşağıdaki yükseltme talimatları yalnızca L2M Manage v2.0 ve üzeri için geçerlidir.

V0.7'den önceki kurulumlar için lütfen [geçiş kılavuzuna](../migration.md) bakın.

!!! note

    1. Yükseltme yaparken önce L2M Manage sunucusunu yükseltin, ardından çalışanları yükseltin.

    2. main(dev) sürümünden veya sürüm adayı (rc) sürümünden kararlı sürüme ya da bu sürümlere **yükseltme yapmayın**; geriye dönük uyumluluğu bozan değişiklikler içerebilirler. main veya rc sürümlerini denemek için temiz bir kurulum kullanın.

!!! warning

    **Önce Yedekleme:** Yükseltme işlemine devam etmeden önce veritabanınızı yedeklemeniz önemle tavsiye edilir.

    Gömülü PostgreSQL veritabanını kullanan varsayılan kurulumlar için, L2M Manage sunucusunu durdurun ve kapsayıcının içinde bulunan PostgreSQL veritabanı dizininin bir yedeğini şu adreste oluşturun:

    ```
    /var/lib/l2m-manage/postgresql/data
    ```

    Harici bir veritabanı kullanıyorsanız, bunun yerine veritabanı sağlayıcınızın yedekleme prosedürünü izleyin.

Önce **sunucuyu**, ardından **worker'ları** yükseltin. Sunucuyu yükseltmek için yeni imajı (belirli bir sürüm etiketi veya `latest` etiketi) çekin, eski konteyneri kaldırın ve güncellenmiş imajdan **aynı argümanlar ve birimlerle** yeni bir konteyner başlatın.

!!! note

    Dağıtım ayarlarını ve `L2M_MANAGE_SYSTEM_SETTINGS_KEY` değerini veritabanından ayrı yedekleyin. Anahtarı Docker oluşturduysa veri birimindeki `<data_dir>/system_settings_key` dosyasını koruyun.

    Aşamalı yükseltme sırasında Ayarlar özelliğini destekleyen tüm sunucularda [`L2M_MANAGE_SYSTEM_SETTINGS_READ_ONLY=true`](../environment-variables.md#authentication-security) ayarını kullanın. Tüm replikalarda aynı anahtarı ve dağıtım seçeneklerini koruyun. Bir dağıtım seçeneği askıya alınmamış bir ayar grubunu geçersiz kılacaksa yeni replika hazır duruma geçmeden durur. Çakışan seçeneği eski değerine döndürüp yeniden deneyin. Tüm sunucuları yükselttikten sonra arayüzü güncelleyin ve salt okunur modu kaldırın.

    Yalnızca Loki sorgu URL’sini destekleyen bir sürüme dönmeden önce yazmaya izin verilirken geçerli arayüzden sorgu kimlik bilgilerini temizleyin. Ayarlar özelliğini desteklemeyen bir sürüme dönmeden önce gerekli entegrasyonları dağıtım yapılandırmasında geri yükleyin.

## Sunucuyu Yükseltme { #upgrade-the-server }

Yerleşik ağ geçidi ve yerleşik Tempo birlikte kullanıldığında sunucu, Worker izlerini geri döngü adresindeki `30082` numaralı TCP portundan alır. Başka bir işlem bu portu dinliyorsa Worker kimlik bilgilerini korumak için sunucu başlatılmaz. Yükseltmeden önce `L2M_MANAGE_TRACE_INGEST_PORT` için boş bir port seçin veya L2M Manage tarafından yönetilen izlemeyi devre dışı bırakmak için `L2M_MANAGE_DISABLE_TRACING=true` ayarını kullanın. Alıcı portunu dış erişime açmayın.

```bash
docker pull l2m-manage/l2m-manage:latest  # or: docker pull l2m-manage/l2m-manage:vx.y.z

docker stop -t 60 l2m-manage
docker rm l2m-manage

docker run -d --name l2m-manage \
  --stop-timeout 60 \
  ... \
  l2m-manage/l2m-manage:latest
  ...
```

`--stop-timeout 60` olmadan oluşturulan mevcut konteynerler 60 saniyelik durdurma zaman aşımını otomatik olarak devralmaz; bunları durdururken `docker stop -t 60` kullanın ve konteyneri yeniden oluştururken `--stop-timeout 60` ekleyin.

## İşçileri Yükselt { #upgrade-the-workers }

Sunucu yeni sürümle çalışır hale geldikten sonra her kümedeki işçileri yükseltin. Docker, Kubernetes ve bulut kümesi prosedürleri için [Küme Dağıtımını Yükseltme](cluster.md) konusuna bakın.

DP Attention kullanan SGLang dağıtımlarında önceki bir sürümden kalan eksik port rezervasyonları bulunabilir. Katılan tüm worker'ları yükselttikten sonra dağıtım üzerinde **Restart Model** işlemini kullanın veya modeli yeniden dağıtarak eksiksiz port rezervasyonlarına sahip yeni örnekler oluşturun. Yalnızca motor sürecini veya worker'ı yeniden başlatmak, mevcut örneğin portlarını korur.

Özel `run_command` şablonlarında DP Attention seçeneklerini modelin veya rolün `backend_parameters` alanında belirtin; böylece port planlaması başlatmadan önce gereken aralığı ayırabilir. Worker, şablon parametreleri yerine konmuş komutu denetler ve yayımlanmış portları değiştirmeden yetersiz rezervasyonları bildirir.

## Docker Compose aracılığıyla yükseltme { #upgrade-via-docker-compose }

L2M Manage klonlanmış bir depodan Docker Compose ile dağıtıldıysa yeni sürüm etiketine geçin ve konteynerleri güncellenmiş imajla yeniden oluşturun:

```bash
cd l2m-manage

# Fetch the tags and check out the target stable release
git fetch --tags
git checkout <new-tag>   # e.g. vx.y.z

cd docker-compose

# Pull the new image and recreate the containers
sudo docker compose -f docker-compose.server.yaml pull
sudo docker compose -f docker-compose.server.yaml up -d
```

!!! note

    Birlikte gelen `docker-compose.server.yaml` dosyası, gömülü servislerin düzgün şekilde kapanabilmesi için L2M Manage sunucu servisinde `stop_grace_period: 60s` ayarını yapılandırır; özel Docker Compose dosyalarında da `stop_grace_period: 60s` ayarlanmalı ve tek başına `docker run` kurulumlarında `--stop-timeout 60` belirtilmelidir. Konteyner içinde gömülü PostgreSQL servisi `40s` sürelik bir s6 `timeout-kill` sınırı ile kısıtlıdır; dolayısıyla yalnızca `--stop-timeout`, `docker stop -t` veya `stop_grace_period` değerini artırmak bu 40 saniyelik PostgreSQL kapanış sınırını uzatmaz.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
