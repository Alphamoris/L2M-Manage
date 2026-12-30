---
translation_status: translated
---

# Краткое руководство { #quickstart }

В этом руководстве рассказывается, как запустить L2M Manage на локальных серверах с графическим процессором. Чтобы использовать [облачные графические процессоры](./tutorials/adding-gpucluster-using-digitalocean.md) или интегрироваться с [существующим кластером Kubernetes](./tutorials/adding-gpucluster-using-kubernetes.md), см. соответствующие руководства.

!!! info "Предварительные условия"

    1. Узел как минимум с одним графическим процессором NVIDIA. Для других типов графических процессоров ознакомьтесь с рекомендациями в пользовательском интерфейсе L2M Manage при добавлении работника или обратитесь к [Документации по установке](./installation/requirements.md) для получения более подробной информации.
    2. Убедитесь, что драйвер NVIDIA, [Docker](https://docs.docker.com/engine/install/) и [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html) установлены на рабочем узле.
    3. **(Необязательно)** Узел ЦП для размещения сервера L2M Manage. Сервер L2M Manage не требует графического процессора и может работать на машине только с процессором. [Docker](https://docs.docker.com/engine/install/) должен быть установлен. Также поддерживается Docker Desktop (для Windows и macOS). Если выделенный узел ЦП недоступен, сервер L2M Manage можно установить на том же компьютере, что и рабочий узел ГП.
    4. Для рабочих узлов L2M Manage поддерживается только Linux. Если вы используете Windows, рассмотрите возможность использования WSL2 и избегайте использования Docker Desktop. macOS не поддерживается для рабочих узлов L2M Manage.

## Установите L2M Manage. { #install-l2m-manage }

Выполните следующую команду, чтобы установить и запустить сервер L2M Manage с помощью [Docker](https://docs.docker.com/engine/install/):

```bash
sudo docker run -d --name l2m-manage \
    --restart unless-stopped \
    --stop-timeout 60 \
    -p 80:80 \
    --volume l2m-manage-data:/var/lib/l2m-manage \
    l2m-manage/l2m-manage
```

??? Note "Альтернатива: использовать зеркало реестра контейнеров Quay."

    Если вы не можете получить образы из Docker Hub или загрузка происходит очень медленно, вы можете использовать наше зеркало реестра контейнеров Quay, указав свой реестр на `quay.io`:

    ```bash
    sudo docker run -d --name l2m-manage \
        --restart unless-stopped \
        --stop-timeout 60 \
        -p 80:80 \
        --volume l2m-manage-data:/var/lib/l2m-manage \
        quay.io/l2m-manage/l2m-manage \
        --system-default-container-registry quay.io
    ```

Проверьте журналы запуска L2M Manage:

```bash
sudo docker logs -f l2m-manage
```

После запуска L2M Manage выполните следующую команду, чтобы получить пароль администратора по умолчанию:

```bash
sudo docker exec l2m-manage cat /var/lib/l2m-manage/initial_admin_password
```

Откройте браузер и перейдите к `http://your_host_ip`, чтобы получить доступ к пользовательскому интерфейсу L2M Manage. Для входа используйте имя пользователя по умолчанию `admin` и пароль, который вы получили выше.

## Настройка кластера графических процессоров { #set-up-a-gpu-cluster }

1. В пользовательском интерфейсе L2M Manage перейдите на страницу `Clusters`.

2. Нажмите кнопку `Add Cluster`.

3. Выберите `Docker` в качестве поставщика кластера.

4. Заполните поля `Name` и `Description` для нового кластера, затем нажмите кнопку `Save`.

5. Выполните шаги в `Add Worker`. Команда Docker на шаге `Run command` уже содержит токен кластера для регистрации рабочего узла. В примере ниже вместо токена указано `your_cluster_registration_token`.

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

6. Выполните команду на рабочем узле, чтобы подключить его к серверу L2M Manage.

7. После успешного подключения рабочего узла он появится на странице `Workers` в пользовательском интерфейсе L2M Manage.

## Развертывание модели { #deploy-a-model }

1. Перейдите на страницу `Catalog` в пользовательском интерфейсе L2M Manage.

2. Выберите модель `Qwen3.5-0.8B` из списка доступных моделей.

3. После прохождения проверок совместимости развертывания нажмите кнопку `Save`, чтобы развернуть модель.



4. L2M Manage начнет загрузку файлов модели и ее развертывание. Когда статус развертывания показывает `Running`, модель развернута успешно.

!!! note

    L2M Manage использует контейнеры для запуска моделей. При первом развертывании модели может потребоваться некоторое время для загрузки файлов модели и образов контейнеров. Вы можете нажать `View Logs` в пользовательском интерфейсе, чтобы отслеживать ход развертывания.



5. Нажмите `Playground - Chat` в меню навигации и убедитесь, что модель `qwen3.5-0.8b` выбрана в правом верхнем углу раскрывающегося списка `Model`. Теперь вы можете общаться с моделью в Песочнице пользовательского интерфейса.



## Используйте модель через API. { #use-the-model-via-api }

1. Перейдите на страницу `Access Control` > `API Keys`, затем нажмите кнопку `New API Key`.

2. Заполните `Name` и нажмите кнопку `Save`.

3. Скопируйте сгенерированный ключ API и сохраните его в безопасном месте. Обратите внимание, что вы можете увидеть его только один раз при создании.

4. Теперь вы можете использовать ключ API для доступа к конечным точкам API, совместимым с OpenAI, предоставляемым L2M Manage. Например, используйте Curl следующим образом:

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

## Очистка { #cleanup }

После завершения использования развернутой модели вы можете перейти на страницу `Deployments` в пользовательском интерфейсе L2M Manage и удалить модель, чтобы освободить ресурсы.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
