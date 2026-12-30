---
hide:
  - toc
---

# l2m-manage info

Run this command on the machine or inside the container you want to diagnose. It prints a JSON report with the L2M Manage build, Python version, operating system, CPU count, memory and visible accelerators.

```bash
l2m-manage info
```

An empty `accelerators` list means the process detected no devices. If detection raises an exception, `accelerator_detection_error` gives its type. Review the report before attaching it to an issue.

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
