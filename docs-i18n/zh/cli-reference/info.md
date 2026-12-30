---
hide:
  - toc
---

# l2m-manage info

在需要排查问题的机器或容器中运行此命令。它会输出 JSON 格式的报告，包含 L2M Manage 构建信息、Python 版本、操作系统、CPU 数量、内存和可见的加速设备。

```bash
l2m-manage info
```

`accelerators` 列表为空表示该进程未检测到设备。如果检测时发生异常，`accelerator_detection_error` 会显示异常类型。将报告附加到 Issue 前请先检查内容。

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
