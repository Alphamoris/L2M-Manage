---
translation_status: translated
---

# RAGFlow ile entegrasyon { #integrate-with-ragflow }

RAGFlow, yerel olarak dağıtılan LLM'lerden, görsel modellerden, gömme modellerinden, yeniden sıralamadan, Konuşmadan Metne ve Metinden Konuşmaya yeteneklerinden yararlanmak için L2M Manage ile entegre olabilir. RAGFlow, L2M Manage'te çalışan modelleri kendisi bulur; bir kez bağlanıp eklenecek modelleri seçmeniz yeterlidir.

!!! note

    Bu kılavuz, L2M Manage kurulum kartını ekleyen ve v1.0.0-rc3'ten sonra gelen bir RAGFlow sürümü gerektirir.

## Modelleri Dağıtma { #deploying-models }

1. L2M Manage kullanıcı arayüzünde `Deployments` sayfasına gidin ve ihtiyacınız olan modelleri dağıtmak için `Deploy Model` düğmesine tıklayın. RAGFlow yalnızca çalışan ve rotası olan modelleri bulduğundan `Enable Model Route` seçeneğini açık bırakın. Örnek modeller:

    | Model | RAGFlow'daki türü |
    | --- | --- |
    | `qwen3-4b` | Chat |
    | `qwen2.5-vl-3b-instruct` | Chat + Vision |
    | `bge-m3` | Embedding |
    | `bge-reranker-v2-m3` | Rerank |
    | `faster-whisper-small` | Speech to text |
    | `cosyvoice2-0.5b` | Text to speech |

2. Her modelin replikaları hazır olana kadar bekleyin:



## API Anahtarı Oluşturma { #create-an-api-key }

1. `Access Control` > `API Keys` sayfasına gidin, ardından `Add API Key` düğmesine tıklayın.

2. Adı girin ve `Access Permissions` altında `Model Access` seçili kalacak şekilde `All models` seçeneğini koruyun. Varsayılan `Expiration` değeri `1 month` olduğundan, RAGFlow bu anahtarı kullanmaya devam edecekse daha uzun bir süre seçin. Ardından `Save` düğmesine tıklayın.



3. API anahtarını kopyalayın ve daha sonra kullanmak üzere saklayın. Bundan sonra `API Keys` sayfası yalnızca maskelenmiş değeri gösterir.

## L2M Manage'i RAGFlow'a Entegre Etme { #integrating-l2m-manage-into-ragflow }

1. RAGFlow arayüzünü açın, `Model providers` sayfasını açmak için sağ üst köşedeki avatara tıklayın, ardından `Available models` altından `L2M Manage` seçeneğini seçin.

2. Aşağıdaki alanları doldurun, ardından `Connect` düğmesine tıklayın:

    - Instance name: Bu L2M Manage sunucusunu RAGFlow'da tanımlayan herhangi bir ad, örneğin `l2m-manage`.
    - L2M Manage server URL: `/v1` yolu olmadan `http://your-l2m-manage-url`. Özel bir bağlantı noktası kullanıyorsanız ekleyin. `localhost` RAGFlow kapsayıcısını gösterdiği için kullanmayın. L2M Manage, RAGFlow ile aynı ana makinede çalışıyorsa `http://host.docker.internal:<port>` kullanabilirsiniz.
    - API key: Önceki adımlarda kopyaladığınız API anahtarı.

3. RAGFlow çalışan modelleri türe göre gruplandırarak bağlam uzunluklarıyla birlikte listeler. Eklemek istemediğiniz modellerin onay kutusunu temizleyin. L2M Manage bir modelin görüntü kabul edip etmediğini bildirmediğinden, `qwen2.5-vl-3b-instruct` gibi görsel modelleri `Chat + Vision` olarak ayarlayın:



    Bağlantı başarısız olursa RAGFlow nedeni formun altında gösterir:

    - `L2M Manage rejected this API key.`: API anahtarını `Access Control` > `API Keys` altında kontrol edin.
    - `Cannot reach this server from RAGFlow.`: URL ve bağlantı noktasını RAGFlow kapsayıcısının içinden kontrol edin. Örneğin, RAGFlow `docker` dizininde aşağıdaki komutu çalıştırın; `"ok"` döndürmelidir:

        ```bash
        docker compose exec ragflow-cpu curl http://your-l2m-manage-url/healthz
        ```

4. Listenin altındaki `Add 6 models` düğmesine tıklayın (sayı, seçiminize göre değişir). Eklenen modeller örnekte görünür:



    Daha sonra L2M Manage'te başka modeller dağıtırsanız, bunları bulup eklemek için örnekteki `Refresh` düğmesine tıklayın.

5. `Set default models` düğmesine tıklayın ve her tür için bir model seçin. Her seçim hemen kaydedilir:



## Modelleri Kullanma { #using-the-models }

Artık modelleri `Dataset` ve `Chat` içinde kullanabilirsiniz. Basit bir örnek:

1. `Dataset` bölümüne gidin ve bir veri kümesi oluşturun. Varsayılan gömme modeli zaten seçilidir:



2. `Add file` > `Upload file` düğmesine tıklayın, `Parse on creation` seçeneğini açın, dosyanızı seçin ve `Save` düğmesine tıklayın. Ayrıştırma bittiğinde dosya, parça sayısını gösterir:



3. `Retrieval testing` bölümüne gidin, `Rerank model` değerini `bge-reranker-v2-m3` olarak ayarlayın, bir soru girin ve `Run` düğmesine tıklayın:



4. `Chat` içinde bir sohbet oluşturup açın. Sağ üst köşedeki ayarlar simgesine tıklayın, `Datasets` altından veri kümesini seçin, `Model` altındaki sohbet modelini kontrol edin ve `Save` düğmesine tıklayın:



    `Retrieval testing` bölümünde seçilen yeniden sıralama modeli sohbetlere uygulanmaz. Bir sohbetin aramasını yeniden sıralamak için aynı ayarlarda `Advanced settings` > `Naive` bölümünü genişletin, `Rerank model` değerini `bge-reranker-v2-m3` olarak ayarlayın ve `Save` düğmesine tıklayın.

5. Bir mesaj gönderin. Artık modelle etkileşime geçebilir ve veri kümesini sorgulayabilirsiniz:



6. Yanıtların sesli okunması için `Advanced settings` altında `Text to speech` seçeneğini açın ve `Save` düğmesine tıklayın. Bir yanıtın üzerine gelin ve hoparlör simgesine tıklayın; ses çalarken simge duraklatma simgesine dönüşür:



7. Sesli giriş için mesaj kutusundaki mikrofon simgesine tıklayın, konuşun ve durdurmak için simgeye yeniden tıklayın. RAGFlow kaydı varsayılan Speech to text modeliyle metne dönüştürür ve mesajınız olarak gönderir.

8. Bir görüntü hakkında sohbet etmek için sohbet ayarlarında `Model` değerini `qwen2.5-vl-3b-instruct` olarak değiştirin ve yanıtlara ilgisiz belgelerden alıntılar karışmaması için `Datasets` alanını temizleyin. `Save` düğmesine tıklayın, yeni bir konuşma başlatın, ataş simgesiyle bir görüntü ekleyin ve sorunuzu gönderin:

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
