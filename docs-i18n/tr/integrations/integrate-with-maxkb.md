---
translation_status: translated
---

# MaxKB ile entegrasyon { #integrate-with-maxkb }

MaxKB, bilgiye dayalı yapay zeka asistanları oluşturmak için yerel olarak dağıtılan **LLM'lerden, gömme modellerinden ve yeniden sıralama modellerinden** yararlanmak için L2M Manage ile entegre olabilir.

## Modelleri Dağıtma { #deploying-models }

1. L2M Manage kullanıcı arayüzünde, `Deployments` sayfasına gidin ve ihtiyacınız olan modelleri dağıtmak için `Deploy Model`'e tıklayın. İşte bazı örnek modeller:

* `qwen3.5-35b-a3b`




* `qwen3-embedding-4b`




* `qwen3-reranker-4b`




2. Dağıtımdan sonra modeli **Playground**'de test edebilirsiniz.





## Model Erişim Bilgilerini Alın { #obtain-model-access-information }

1. L2M Manage kenar çubuğunda **Routes** sayfasını açın.

2. Rotanın yanındaki **Diğer eylemler menüsüne** tıklayın ve **API Erişim Bilgisi**'yi seçin.




Aşağıdaki bilgileri kaydedin:

```
Base URL
Model Name
API Key
```

Örnek:

```
Base URL: http://your-l2m-manage-url/v1

Model Name:
qwen3.5-35b-a3b
qwen3-embedding-4b
qwen3-reranker-4b

API Key:
l2m_manage_xxxxxxxxxxxxx
```

!!! note

    Kullanıcı arayüzündeki talimatları izleyerek API Anahtarı oluşturabilirsiniz.

## MaxKB'yi dağıtın { #deploy-maxkb }

MaxKB, Docker kullanılarak dağıtılabilir:

```bash
docker run -d \
  --name maxkb \
  --restart always \
  -p 8080:8080 \
  -v ~/.maxkb:/opt/maxkb \
  1panel/maxkb
```

Varsayılan kimlik bilgileri:

```
admin / MaxKB@123..
```



İlk kez giriş yaptıktan sonra şifreyi değiştirmek için yönlendirmeyi takip edin.

## L2M Manage'i MaxKB'ye entegre etme { #integrating-l2m-manage-into-maxkb }

1. MaxKB kullanıcı arayüzünde, üst gezinme çubuğunda **Model** seçeneğine gidin.



2. **Model Ekle** seçeneğine tıklayın ve modeli yapılandırın.





Modeli yapılandırırken:

* **Temel Model**: L2M Manage'te dağıtılan model adıyla eşleşmelidir.
* **API URL'si**: `http://your-l2m-manage-url/v1`
* **API Key**: L2M Manage'ta oluşturulan API anahtarı.

!!! note

`API URL` ve `API Key` alanları, **Base Model değerini girip Enter tuşuna bastıktan sonra** görünür.

3. Aynı yöntemi kullanarak gömme ve yeniden sıralama modellerini ekleyin:

* `qwen3-embedding-4b`



* `qwen3-reranker-4b`

  **qwen3-reranker-4b** için **Generic Proxy**'i etkinleştirin.



  MaxKB aşağıdaki uç noktayı kullandığından bu gereklidir:

  ```
  /v2/rerank
  ```



Yapılandırma sonrasında modeller model listesinde görünmelidir.



## Bilgi Tabanı Oluşturun { #create-a-knowledge-base }

1. **Bilgi** sayfasına gidin.

2. **Oluştur**'e tıklayın ve **Web Bilgisi**'yi seçin.



3. Bir dokümantasyon URL'si veya başka bir veri kaynağı girin. MaxKB, içeriği otomatik olarak tarayacak ve ayrıştıracaktır.



Tarama tamamlandıktan sonra:



## Bir AI Aracısı Oluşturun { #create-an-ai-agent }

1. **Acente** sayfasına gidin.

2. Yeni bir temsilci oluşturmak için **Oluştur**'e tıklayın.




3. Aracıyı şununla yapılandırın:

* Sohbet modeli
* Bilgi tabanı
* Alma ayarları

4. Aracıyı etkinleştirmek için **Yayınla**'e tıklayın.



## Bilgi Bankasıyla Sohbet Edin { #chat-with-the-knowledge-base }

Asistanla etkileşime geçmek için sohbet arayüzünü açın.




Asistan artık bağlı bilgi tabanına ve L2M Manage'te dağıtılan modellere dayalı olarak soruları yanıtlayabilir.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
