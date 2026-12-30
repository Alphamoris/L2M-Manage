---
hide:
  - toc
translation_status: translated
---

# l2m-manage info

Запустите команду на нужной машине или в контейнере. Она выводит отчёт в формате JSON со сведениями о сборке L2M Manage, версии Python, операционной системе, числе процессоров, памяти и доступных ускорителях.

```bash
l2m-manage info
```

Если список `accelerators` пуст, процесс не обнаружил устройств. Если при обнаружении возникло исключение, его тип указан в поле `accelerator_detection_error`. Проверьте отчёт перед публикацией.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
