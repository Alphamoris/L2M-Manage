---
translation_status: translated
---

# Sorun giderme { #troubleshooting }

## L2M Manage Günlüklerini Görüntüle { #view-l2m-manage-logs }

Varsayılan kurulum için L2M Manage günlüklerini aşağıdaki komutlarla görüntüleyebilirsiniz:

```bash
docker logs -f l2m-manage
```

## Hata Ayıklama Modunu Etkinleştir { #enable-debug-mode }

L2M Manage'i çalıştırırken `--debug` bayrağını ayarlayarak `DEBUG` modunu etkinleştirebilirsiniz:

```diff
sudo docker run -d --name l2m-manage \
    ...
    l2m-manage/l2m-manage \
+    --debug
    ...
```

L2M Manage'in hata ayıklama modunu çalışma zamanında **sunucu kapsayıcısı** içinde aşağıdaki komutu çalıştırarak da etkinleştirebilirsiniz:

```bash
l2m-manage reload-config --set debug=true
```

`--debug`, Python bellek ayırma izlemeyi başlatmadan ayrıntılı günlük kaydını etkinleştirir. Bellek profillemesini etkinleştirmek için L2M Manage başlamadan önce `L2M_MANAGE_DEBUG_ENABLE_TRACEMALLOC=true` ayarlayın. Varsayılan değer `false` olur; bu ayar `--debug` seçeneğinden bağımsızdır ve yeniden başlatma gerektirir. İzleme CPU ve bellek yükünü artırdığından, bellek kullanımını araştırırken etkinleştirin.

## Günlük Düzeyini Yapılandır { #configure-log-level }

Günlük düzeyindeki uç noktalar kimlik doğrulama gerektirir.

**sunucu kapsayıcısı** içinde aşağıdaki komutu çalıştırarak L2M Manage sunucusunun günlük düzeyini çalışma zamanında yapılandırabilirsiniz. Yönetici API anahtarıyla kimlik doğrulaması yapın:

```bash
curl -X PUT http://localhost/debug/log_level \
    -H "Authorization: Bearer <YOUR_API_KEY>" \
    -d "debug"
```

Aynı durum L2M Manage çalışanları için de geçerlidir. Yerel çalışan jetonuyla kimlik doğrulama yapın (varsayılanı `/var/lib/l2m_manage/worker_token`'dır):

```bash
curl -X PUT http://localhost:10150/debug/log_level \
    -H "Authorization: Bearer $(cat /var/lib/l2m_manage/worker_token)" \
    -d "debug"
```

Mevcut günlük seviyeleri şunlardır: `trace`, `debug`, `info`, `warning`, `error`, `critical`.

## Yönetici Şifresini Sıfırla { #reset-admin-password }

Yönetici şifresini unutmanız durumunda, **sunucu kapsayıcısı** içinde aşağıdaki komutu çalıştırarak şifreyi sıfırlayabilirsiniz:

```bash
l2m-manage reset-admin-password
```

L2M Manage'i başlatırken `--port` kullanarak varsayılan bağlantı noktasını değiştirdiyseniz, `--server-url` parametresini kullanarak L2M Manage URL'sini belirtin. Sunucuda yerel olarak çalıştırılmalı ve `localhost` üzerinden erişilmelidir:

```bash
l2m-manage reset-admin-password --server-url http://localhost:9090
```

## Hızlandırıcı Tespit Teşhisine Yardımcı Olun { #assist-in-accelerators-detection-diagnosis }

L2M Manage Worker'ı [kurulum kılavuzunda](./installation/requirements.md) açıklandığı gibi başarıyla dağıttıktan sonra,
Çalışan herhangi bir cihazı tespit edemezse,
lütfen ilgili Worker kapsayıcısını girin, aşağıdaki komutu çalıştırın ve sonuçları [L2M Manage](/help/contributing/)'e bildirin.

```bash
time GPUSTACK_RUNTIME_LOG_LEVEL=debug GPUSTACK_RUNTIME_LOG_EXCEPTION=1 gpustack-runtime detect --format json
```

## Model Dağıtım Teşhisine Yardımcı Olun { #assist-in-model-deployment-diagnosis }

Bir modeli dağıttıktan sonra sorunlarla karşılaşırsanız lütfen ilgili Worker kapsayıcısına girin, aşağıdaki komutu çalıştırın ve sonuçları [L2M Manage](/help/contributing/)'e bildirin.

```bash
gpustack-runtime inspect <model instance name>
```

## Tünel Worker'ı Aynı Adreste Yeniden Kaydolduktan Sonra Erişilemez Kalıyor { #tunnel-worker-stays-unreachable-after-re-registering-on-the-same-address }

[tünel proxy modundaki](user-guide/cluster-management.md#tunnel-mode-worker-behind-a-firewall-or-nat) bir Worker, aynı makinede aynı `--worker-ip` ile kaldırılıp yeniden kaydedildikten sonra şu mesajla birlikte `Not Ready` gösterir:

```text
Server cannot access the worker's health check endpoint at http://<advertise_address>:<port>/healthz.
Please verify the port requirements in the documentation
```

Nabız çalışmaya devam eder ve Worker, sunucu yeniden başlatılana kadar bu durumda kalır.

Sunucu günlüğü, nedeni her birkaç saniyede bir `l2m_manage.websocket_proxy.message_server` günlükçüsünde gösterir:

```text
[Server] Rejecting client <worker-uuid> claiming CIDRs owned by another client: <ip>/32 (owner <other-worker-uuid>)
```

Her adres aynı anda yalnızca bir tünel tarafından sunulabilir. Önceki Worker hâlâ `<ip>` için talebi elinde tutuyor: ya kaydı silinirken süreci çalışmaya devam etti, ya da tüneli yarı açık hâle geldi (NAT arkasında bağlantı koptu ama sunucu fark etmedi) ve hiçbir zaman bağlantı kesilmesi bildirmedi. `owner` kimliği, talebi elinde tutan Worker'ın `worker_uuid` değeridir; birden fazla sunuculu bir kümede bir sonraki adımı o Worker'ın bağlı olduğu sunucuda uygulayın.

1. Sahibini `worker_uuid` değerinden bulun. Hâlâ listedeyse arayüzden kaldırın. Bir Worker'ı kaldırmak tünelini her sunucuda serbest bırakır ve süreci hâlâ çalışıyorsa tünelini kapatır.
2. Sahip artık listede yoksa tüneli yarı açıktır. Tünel canlılık denetimine sahip bir sunucu, tünel okuma zaman aşımı boyunca sessiz kaldığında onu toplar; aksi hâlde sunucuyu yeniden başlatın.
3. Reddedilen Worker kendi başına yeniden bağlanır ve `Ready` olur. Worker'ı yeniden başlatmak gerekmez.

Diğer nedenlerle yapılan reddetmeler farklı bir ifadeyle günlüğe yazılır ve başka bir şey anlamına gelir:

```text
[Server] Rejecting client <worker-uuid> with invalid claims: [...]
[Server] Rejecting client <worker-uuid> claiming CIDRs outside its addresses: [...]
[Server] Rejecting client <worker-uuid>: its worker is no longer registered
```

İlk ikisi, Worker'ın sunmasına izin verilmeyen bir adres veya soket yolu bildirdiğini gösterir ve yanlış bir `--worker-ip` veya değiştirilmiş bir istemciye işaret eder. Üçüncüsü, kaydı silinmiş bir Worker'dır: süreci yeniden kaydolana kadar yeniden bağlanmayı sürdürür ve reddedilir.

Bu mesajlardan önceki sürümler yukarıdakilerin tamamını `Rejecting client <worker-uuid> with out-of-policy claims: [...]` olarak günlüğe yazar ve sahibi belirtmez. Bu durumda eski talebi temizlemek için sunucuyu yeniden başlatın ya da Worker'ı farklı bir `--worker-ip` ile yeniden kaydedin.

## Kubernetes Küme Ayarları Kaydedilemiyor { #kubernetes-cluster-settings-cannot-be-saved }

Bir `Kubernetes` kümesinin herhangi bir alanını düzenlemek şu hatayla başarısız olur:

```text
The first k8s_options.volumeMounts entry is reserved for the l2m-manage data dir (/var/lib/l2m-manage) and is required. Send back the entry the cluster already carries, or omit k8s_options entirely to leave the stored options unchanged.
```

Bir Kubernetes kümesinin ilk `volumeMounts` girişi, ayrılmış l2m-manage veri dizinidir ve gönderilen her `k8s_options` bunu taşımak zorundadır — bkz. [Volume Mounts](user-guide/cluster-management.md#kubernetes-cluster-options). Bu kümede böyle bir giriş kayıtlı değildir, dolayısıyla geri gönderilecek bir şey yoktur: `GET /v2/clusters/<id>` ya yanıtta `k8s_options` alanını hiç döndürmez ya da onu `volumeMounts` olmadan döndürür. Ayarlar formu her kaydetmede bir `k8s_options` nesnesi eklediği için her düzenleme reddedilir; yalnızca `k8s_options` alanını hiç içermeyen bir `PUT` kabul edilir.

Bu durum, varsayılan kümesi sunucu tarafından bir Kubernetes kümesi olarak oluşturulmuş (Helm grafiği `L2M_MANAGE_DEFAULT_CLUSTER_KUBERNETES=true` ayarını yapar) ve bu girişi başlangıçta oluşturan sürümden önceki kurulumları etkiler. Eski kümeleri onaran geri doldurma işlemi, varsayılan küme oluşturulmadan önce çalışır; bu nedenle bu satırı hiç görmemiştir ve bir kez damgalandıktan sonra yeniden çalışmaz — boş seçenekler yükseltmelerden sonra da kalır. Sunum etkilenmez: çalışan bildirimleri veri diziniyle işlenmeye devam eder ve grafik tarafından yönetilen çalışanlar hacimlerini grafikten alır. Yalnızca ayar kaydetme engellenir.

Kayıtlı satırı API üzerinden onarın. Önce kümeyi okuyun: `PUT`, `k8s_options` alanının tamamını değiştirir, bu nedenle taşıdığı diğer anahtarlar (`namespace`, `gpuInstanceOptions`, …) yüke eklenmelidir ve `name` kümenin geçerli adıyla eşleşmelidir.

```bash
# Read the cluster.
curl -s http://<server>/v2/clusters/<id> \
  -H "Authorization: Bearer <YOUR_API_KEY>"

# Send it back with the reserved entry in the first slot.
curl -X PUT http://<server>/v2/clusters/<id> \
  -H "Authorization: Bearer <YOUR_API_KEY>" -H "Content-Type: application/json" \
  -d '{
    "name": "<current cluster name>",
    "k8s_options": {
      "volumeMounts": [{
        "name": "l2m-manage-data-dir",
        "mountPath": "/var/lib/l2m-manage",
        "readOnly": false,
        "volumeSource": {"hostPath": {"path": "/var/lib/l2m-manage", "type": "DirectoryOrCreate"}}
      }]
    }
  }'
```

Doğrulama *boş* bir `volumeMounts` listesini reddeder; girişin depolamada zaten var olmasını gerektirmez, bu nedenle bu istek onu yazar. Sonrasında `GET` girişi döndürür, ayarlar formunun gidiş dönüşü doğrulamadan geçer ve kaydetme yeniden çalışır — yeniden başlatma gerekmez. Bu girişi oluşturan bir sürümle oluşturulan kümeler bu duruma hiç düşmez.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
