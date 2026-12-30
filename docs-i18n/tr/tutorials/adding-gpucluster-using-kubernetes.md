---
translation_status: translated
---

# Kubernetes Kullanarak GPU Kümesi Ekleme { #adding-a-gpu-cluster-using-kubernetes }

L2M Manage, Kubernetes kümesinin GPU kümesi olarak eklenmesini destekler.

## Hazırlık { #preparation }

Tüm düğümlerde çalışma zamanı sınıfının kurulu ve yapılandırılmış olduğu bir Kubernetes kümesi oluşturulmalıdır. Bu derste örnek olarak k3s kümesini kullanacağız.

## Kubernetes Kümesi Oluşturun { #create-kubernetes-cluster }

Lütfen [Kubernetes Kümesini Kaydetme](../user-guide/cluster-management.md#register-kubernetes-cluster) bölümündeki adımlara bakın.

Kubernetes kümesi oluştururken aşağıdaki seçenekleri yapılandırabilirsiniz:



Kümeyi oluşturmak için `Save`'e tıklayın.

`Kubernetes` kümesini oluşturduktan sonra `Select Hardware Type` bölümünde bir veya daha fazla donanım türü seçin. Yalnızca CPU kullanan kümeler için `CPU Node` seçeneğini belirleyin.



Kümenin kaydolmaya hazır olduğunu doğrulayan ortam kontrol komut dosyasını almak için `Next` öğesine tıklayın. Komut dosyasını k3s'in kurulu olduğu ana bilgisayarda çalıştırın.



Lütfen k8s'deki `runtimeclass` kaynağının yalnızca bir veri kaydı olduğunu ve her düğümde iyi yapılandırılmış konteyner çalışma zamanını temsil etmediğini unutmayın. Belirtilen GPU satıcısı için kapsayıcı çalışma zamanının yapılandırıldığından emin olun, aksi takdirde çalışan başlatılamaz.

`Run Command` adımındaki scripti kopyalayın ve k3s kurulu hostta çalıştırın.





## İşçilerin Tedarik Edilmesi Bekleniyor { #waiting-for-workers-to-be-provisioned }

Manifestleri Kubernetes kümesine uyguladıktan sonra, `Workers` Sayfasında çalışan düğümlerin doldurulmasını bekleyebiliriz.



Worker `Ready` durumuna ulaştığında modelleri onun üzerine dağıtabilirsiniz.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
