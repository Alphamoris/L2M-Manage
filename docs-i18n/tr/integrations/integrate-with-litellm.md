---
translation_status: translated
---

# LiteLLM ile entegrasyon { #integrate-with-litellm }

LiteLLM, yerel olarak dağıtılan LLM'leri, gömme modellerini, yeniden sıralamayı, Konuşmadan Metne ve Metinden Konuşmaya yeteneklerini kurumsal çalışanlar için birleşik bir OpenAI uyumlu/Anthropic API ağ geçidinde toplamak için L2M Manage ile entegre olabilir.

## Modelleri L2M Manage'ta Dağıtma { #deploying-models-in-l2m-manage }

1. L2M Manage kullanıcı arayüzünde, `Deployments` sayfasına gidin ve ihtiyacınız olan modelleri dağıtmak için `Deploy Model`'e tıklayın. İşte bazı örnek modeller:

- qwen3-8b
- qwen2.5-vl-3b-instruct
- bge-m3
- bge-reranker-v2-m3



2. Modelin İşlemlerinde, bu modele nasıl entegre edileceğini görmek için `API Access Info`'ı açın.



## L2M Manage'te bir API Anahtarı oluşturun { #create-an-api-key-in-l2m-manage }

1. L2M Manage'te `Access Control` > `API Keys` sayfasına gidin, ardından `New API Key`'ye tıklayın.

2. Adı girin ve ardından `Save`'a tıklayın.

3. API anahtarını kopyalayın ve daha sonra kullanmak üzere kaydedin.

## L2M Manage'i LiteLLM'ye entegre etme { #integrating-l2m-manage-into-litellm }

1. LiteLLM yönetim kullanıcı arayüzünü açın

```
http://your-litellm-url:4000/ui
```



2. modeller+uç noktalar menüsünü aç -> model ekle




3. litellm'de test ->oyun alanı

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
