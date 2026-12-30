---
translation_status: translated
---

# Установка в изолированной среде { #air-gapped-installation }

L2M Manage можно установить в изолированной (автономной) среде без доступа к Интернету.

После запуска он сам предоставляет эту документацию — см. [Документация](#documentation) ниже.

## Предварительные условия { #prerequisites }

### Драйвер { #driver }

Убедитесь, что в вашей системе установлены соответствующие драйверы графического процессора для вашего оборудования.

Подробную информацию о совместимости драйверов см. в разделе [Требования к установке](./requirements.md).

### Среда работы контейнера { #container-running-environment }

[Docker](https://docs.docker.com/engine/install/) должен быть установлен.

Если ваша система поддерживает набор инструментов для контейнеров, установите и настройте его по мере необходимости (например, NVIDIA Container Toolkit, AMD ROCm Container Toolkit и т. д.).

### Образы контейнеров { #container-images }

L2M Manage предлагает [Селектор образов](../image-selector/index.html), который помогает пользователям легко выбирать образы, которые они хотят загрузить. Он полностью работает в браузере с данными, поставляемыми с этими документами, поэтому работает без доступа в Интернет; его список версий охватывает только выпуски до той, с которой он поставляется. Для более продвинутой или автоматической синхронизации L2M Manage также предоставляет команды управления образами:

- `l2m-manage copy-images`: синхронизировать образы из одного реестра в другой.
- `l2m-manage save-images`: Загрузите образы и сохраните их локально.
- `l2m-manage load-images`: импортировать образы из локальных пакетов.
- `l2m-manage list-images`: показать манифест образов для текущей версии.

Ниже приведены подробные сведения о том, как использовать эти команды CLI.

- **Копировать образы**

L2M Manage предоставляет различные образы контейнеров для разных компонентов и серверов вывода, доступные на [Docker Hub](/help/installation/air-gapped/) и [Quay.io](https://quay.io/user/l2m-manage/).

Чтобы перенести необходимые образы контейнеров во внутренний реестр с компьютера с доступом в Интернет, используйте команду L2M Manage `copy-images`:

```bash
sudo docker run --rm -it --entrypoint "" l2m-manage/l2m-manage \
    l2m-manage copy-images \
    --destination <your_internal_registry> \
    --destination-username <your_username> \
    --destination-password <your_password>
```

Если вы не можете получить образы из `Docker Hub` или загрузка происходит очень медленно, вы можете использовать наше зеркало `Quay.io`, указав исходный реестр на `quay.io`:

```bash hl_lines="3"
sudo docker run --rm -it --entrypoint "" l2m-manage/l2m-manage \
    l2m-manage copy-images \
    --source quay.io \
    --destination <your_internal_registry> \
    --destination-username <your_username> \
    --destination-password <your_password>
```

!!! note

    По умолчанию используется последняя версия. Чтобы настроить таргетинг на конкретную версию, используйте полный тег образа, например l2m-manage/l2m-manage:vx.y.z.

Более подробную информацию о `copy-images` см. в [Справочнике по CLI](../cli-reference/copy-images.md).

- **Список образов**

Если вы не можете напрямую получить доступ к своему внутреннему реестру, вы можете сначала получить образ `l2m-manage/l2m-manage`, а затем использовать команду `list-images`, чтобы увидеть, какие образы необходимо загрузить:

```bash
sudo docker run --rm -it --entrypoint "" \
    l2m-manage/l2m-manage \
    l2m-manage list-images
```

!!! note

    По умолчанию используется последняя версия. Чтобы настроить таргетинг на конкретную версию, используйте полный тег образа, например l2m-manage/l2m-manage:vx.y.z.

Отображаемый список образов включает все поддерживаемые ускорители, механизмы вывода, версии и архитектуры. Если вам нужен только подмножество, см. [Справочник по CLI](../cli-reference/list-images.md), где описаны параметры фильтрации.

- **Копировать и загружать образы**

Если ваша целевая среда изолирована или не имеет доступа к Интернету, вы можете сначала загрузить необходимые образы на компьютер с подключением к Интернету, а затем перенести и загрузить их в автономную среду.

L2M Manage предоставляет команды `save-images` и `load-images` для этого рабочего процесса.

**Копировать образы**

Запустите следующую команду на компьютере, имеющем доступ к Интернету, чтобы загрузить и упаковать необходимые образы:

```bash
sudo docker run --rm -it --entrypoint "" \
 -v ./l2m-manage-air-gapped:/l2m-manage-air-gapped \
 --workdir /l2m-manage-air-gapped \
 l2m-manage/l2m-manage \
 l2m-manage save-images \
 --platform linux/amd64 \
 --backend cuda \
 --backend-version 12.9 \
 --service vllm \
 --service-version 0.15.1 \
 --max-workers 3 \
 --max-retries 3
```

Эта команда загружает все необходимые образы контейнеров на основе указанной платформы, серверной части и конфигурации службы и сохраняет их как локальные пакеты в каталоге `l2m-manage-air-gapped`. В примере команды показано, как применить параметры фильтрации для загрузки только подмножества образов.

!!! note

    По умолчанию используется последняя версия. Чтобы настроить таргетинг на конкретную версию, используйте полный тег образа, например l2m-manage/l2m-manage:vx.y.z.

Вы можете настроить фильтры, чтобы загружать только те образы, которые вам нужны. См. [Справочник по CLI](../cli-reference/save-images.md) для получения информации обо всех доступных параметрах.

После завершения загрузки перенесите созданный каталог в изолированную среду, используя предпочитаемый вами метод (например, USB-накопитель или внутреннюю передачу файлов).

**Загрузить образы**

На целевом компьютере загрузите сохраненные образы в среду выполнения локального контейнера:

```bash
sudo docker run --rm -it --entrypoint "" \
    --volume /var/run/docker.sock:/var/run/docker.sock \
    --volume ./l2m-manage-air-gapped:/l2m-manage-air-gapped \
    --workdir /l2m-manage-air-gapped \
    l2m-manage/l2m-manage \
    l2m-manage load-images \
    --platform linux/amd64 \
    --max-workers 3 \
    --max-retries 3 \
    /l2m-manage-air-gapped
```

Эта команда импортирует все пакеты образов из указанного каталога в локальный демон Docker, делая их доступными для L2M Manage.

!!! note

    По умолчанию используется последняя версия. Чтобы настроить таргетинг на конкретную версию, используйте полный тег образа, например l2m-manage/l2m-manage:vx.y.z.

Более подробную информацию о `load-images` см. в [Справочнике по CLI](../cli-reference/load-images.md).

### Необязательные образы Higress для Helm { #optional-higress-images-for-helm }

Promtail и встроенный Higress Plugin Server по умолчанию отключены. Если вы включаете один из этих компонентов во входящем в комплект чарте Higress, зеркалируйте его образ отдельно. Команды `copy-images` и `save-images` в L2M Manage не включают эти образы, а одного `global.hub` недостаточно — они продолжают загружаться из публичного реестра Higress.

- Зеркалируйте `higress-registry.cn-hangzhou.cr.aliyuncs.com/higress/promtail:2.9.4`
  в `myregistry.example.com/higress/promtail:2.9.4`.
- Зеркалируйте `higress-registry.cn-hangzhou.cr.aliyuncs.com/higress/plugin-server:2.2.8`
  в `myregistry.example.com/higress/plugin-server:2.2.8`.

Добавьте настройки используемых компонентов в файл значений Helm. В этом примере включены оба:

```yaml
global:
  hub: myregistry.example.com
higress-core:
  global:
    o11y:
      enabled: true
      promtail:
        image:
          repository: myregistry.example.com/higress/promtail
          tag: "2.9.4"
    enablePluginServer: true
  pluginServer:
    hub: myregistry.example.com
    tag: "2.2.8"
```

Задайте для `repository` Promtail полный путь к репозиторию, а тег укажите отдельно. Для Plugin Server чарт добавляет `/higress/plugin-server` к `pluginServer.hub`, когда используется имя образа по умолчанию. Если реестр требует аутентификации, добавьте Secret для извлечения в `higress-core.gateway.imagePullSecrets` для Promtail и в `higress-core.pluginServer.imagePullSecrets` для Plugin Server.

## Установка { #installation }

После подготовки внутреннего реестра контейнеров с необходимыми образами вы можете установить L2M Manage в изолированной среде.

```diff
 sudo docker run -d --name l2m-manage \
     --restart unless-stopped \
     --stop-timeout 60 \
     -p 80:80 \
     --volume l2m-manage-data:/var/lib/l2m-manage \
-    l2m-manage/l2m-manage
+    <your_internal_registry>/l2m-manage/l2m-manage \
+    --system-default-container-registry <your_internal_registry>

```

### Извлечение образов серверной части вывода из защищенного реестра. { #pulling-inference-backend-images-from-a-secure-registry }

Если ваш внутренний реестр контейнеров требует аутентификации,
установите следующие переменные среды при запуске работника L2M Manage, чтобы он мог извлекать образ бегуна.

```diff
 sudo docker run -d --name l2m-manage \
     ...
+    --env GPUSTACK_RUNTIME_DEPLOY_DEFAULT_CONTAINER_REGISTRY_USERNAME=<your_internal_registry_username> \
+    --env GPUSTACK_RUNTIME_DEPLOY_DEFAULT_CONTAINER_REGISTRY_PASSWORD=<your_internal_registry_password> \
     <your_internal_registry>/l2m-manage/l2m-manage \
     --system-default-container-registry <your_internal_registry>

```

### Извлечение серверных образов вывода из пространства имен, отличного от стандартного. { #pulling-inference-backend-images-from-non-default-namespace }

Если ваш внутренний реестр контейнеров использует пространство имен, отличное от стандартного `l2m-manage`,
установите следующую переменную среды при запуске работника L2M Manage, чтобы он мог извлекать образ бегуна.

```diff
 sudo docker run -d --name l2m-manage \
     ...
+    --env GPUSTACK_RUNTIME_DEPLOY_DEFAULT_CONTAINER_NAMESPACE=<your_namespace> \
     <your_internal_registry>/l2m-manage/l2m-manage \
     --system-default-container-registry <your_internal_registry>
```

Для воркеров, управляемых через кластер L2M Manage, можно вместо этого задать `container_namespace` в [Worker Configuration YAML](../user-guide/cluster-management.md#worker-configuration-yaml) кластера. Этот параметр применяет пространство имён к стандартным образам воркера, раннера и среды выполнения, поэтому отдельный `image_repo` не требуется, если для образа воркера не нужно собственное переопределение репозитория.

Если задан `container_namespace`, он также применяется к другим стандартным образам `l2m-manage/*`, разрешаемым воркером, включая `benchmark-runner` и образы кэш-сервиса. Зеркалируйте все образы, необходимые для используемых рабочих нагрузок.

## Документация { #documentation }

Сервер хранит эту документацию и обслуживает ее по адресу `/help/`, поэтому в изолированной среде не требуется доступ к онлайн-сайту:

```
http://<your_l2m_manage_server>/help/
```

Это та же документация, что и онлайн-сайт, в той версии, из которой был создан образ сервера, и ее поиск работает в автономном режиме.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
