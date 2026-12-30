---
translation_status: translated
---

# Обновление развертывания кластера { #upgrade-a-cluster-deployment }

L2M Manage организует рабочие узлы в [кластеры](../user-guide/cluster-management.md). На этой странице описано обновление рабочего развертывания кластера после обновления сервера L2M Manage.

!!! note

    1. Сначала обновите L2M Manage **сервер** (см. [Обновление через Docker](docker.md) или [Обновление через Helm](helm.md)), затем обновите развертывания кластера.

    2. Обновите работника до **той же версии**, что и сервер. Не смешивайте рабочий образ `main`(dev) или релиз-кандидат(rc) со стабильным сервером.

Процедура обновления отражает исходное развертывание кластера (см. [Управление кластером](../user-guide/cluster-management.md)): повторно запустите развертывание для кластера Docker или повторно примените манифесты для кластера Kubernetes, используя новый образ.

## Докер-кластер { #docker-cluster }

Воркеры в кластере Docker запускаются как контейнеры, запущенные командой `docker run` с шага `Add Worker` кластера. Обновите каждого рабочего, вытащив новый образ, удалив старый контейнер и воссоздав его с **теми же аргументами и томами**, что и раньше:

```bash
docker pull l2m-manage/l2m-manage:vx.y.z   # match the server version

docker stop l2m-manage-worker
docker rm l2m-manage-worker

docker run -d --name l2m-manage-worker \
  ... \
  l2m-manage/l2m-manage:vx.y.z \
  --server-url http://your_l2m_manage_server_url \
  --token your_cluster_registration_token \
  --advertise-address your_worker_ip
```

!!! tip

    Вы можете получить актуальную команду `docker run` для целевой версии из пользовательского интерфейса L2M Manage: на странице `Clusters` откройте шаг `Add Worker` кластера и скопируйте сгенерированный `Run command`.

### Включение трассировки на существующих воркерах Docker { #enable-tracing-on-existing-docker-workers }

Когда на сервере включён встроенный Tempo, обновлённые воркеры Docker автоматически пересылают трассировки через API сервера с аутентификацией без публикации порта `4317`. Для связи сервера со встроенным Tempo требуется взаимный TLS.

Чтобы перейти на внешний приёмник, сначала пересоздайте контейнер сервера с `L2M_MANAGE_TRACE_OTLP_ENDPOINT=<server-reachable-host>:<port>` и оставьте `L2M_MANAGE_TRACE_INGEST_URL` незаданной. Затем пересоздайте контейнер каждого воркера с `-e L2M_MANAGE_TRACE_OTLP_ENDPOINT=<worker-reachable-host>:<port>`, сохранив прежнее имя воркера и том данных, чтобы сохранить его идентификатор.

После обновления перезапустите существующие экземпляры моделей, чтобы они получили собственные учётные данные трассировки.

## Кластер Kubernetes { #kubernetes-cluster }

Рабочие процессы в кластере Kubernetes развертываются как наборы DaemonSet, управляемые оператором L2M Manage, из манифестов, применяемых во время регистрации кластера. Для обновления повторно примените манифесты, созданные для новой версии:

1. Перейдите на страницу `Clusters` и найдите кластер Kubernetes, который вы хотите обновить.
2. Нажмите кнопку с многоточием в столбце операций, затем выберите `Register Cluster`.
3. Выполните действия до шага `Run command` и скопируйте сгенерированную команду.
4. Запустите команду в среде, где установлен `kubectl` и `kubeconfig` настроен для целевого кластера. При этом обновленные манифесты будут повторно применены, а оператор переведет рабочие DaemonSets на новую версию.

Как только рабочие модули достигают `Ready`, в кластере запускается новая версия.

Для релиза Helm только с воркерами повторно примените сгенерированную конфигурацию регистрации или задайте `tracing.endpoint` равным адресу приёмника, доступному воркерам и контейнерам инференса. Экспорт журналов настраивается отдельно с помощью `logging.endpoint`. См. [Настройка Helm](../user-guide/observability.md#configure-helm).

## Кластер облачных провайдеров { #cloud-provider-cluster }

Для облачных кластеров (например, DigitalOcean) каждый рабочий узел загружается с помощью Cloud-init, который записывает рабочую конфигурацию в `/var/lib/l2m_manage/config.yaml` и запускает контейнер `l2m-manage-worker` через `/opt/l2m-manage-run-worker.sh`. Чтобы обновить существующий узел, подключитесь к нему по SSH и заново создайте контейнер с новым образом, повторно используя ту же конфигурацию и тома:

```bash
# SSH into the worker node, then:
NEW_IMAGE=l2m-manage/l2m-manage:vx.y.z   # match the server version

docker pull "$NEW_IMAGE"

docker rm -f l2m-manage-worker

docker run -d --name l2m-manage-worker \
  -e "GPUSTACK_RUNTIME_DEPLOY_MIRRORED_NAME=l2m-manage-worker" \
  --restart=unless-stopped \
  --privileged \
  --network=host \
  -v /var/lib/l2m-manage:/var/lib/l2m-manage \
  -v /var/run/docker.sock:/var/run/docker.sock \
  "$NEW_IMAGE" \
  --config-file=/var/lib/l2m_manage/config.yaml
```

!!! note

    Чтобы **новые подготовленные** узлы (например, в результате масштабирования рабочего пула) появлялись и в новой версии, также обновите конфигурацию образа кластера в пользовательском интерфейсе. См. [Управление кластером](../user-guide/cluster-management.md#operating-worker-pools).

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
