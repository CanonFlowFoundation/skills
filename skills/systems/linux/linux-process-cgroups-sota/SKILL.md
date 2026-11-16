---
name: linux-process-cgroups-sota
description: "Investigate Linux process lifecycles, CPU/memory pressure, and cgroup resource limits."
---

# Processes and cgroups

Identify the process, namespace/container, parent and supervising service before signalling it. Use read-only process and cgroup observations to distinguish CPU use, waiting, memory growth, I/O and restart loops.

Detect cgroup v1/v2 and controller availability; do not assume the host exposes every controller in a container or user session. Prefer the existing supervisor's resource controls over writing competing values directly into its managed cgroup tree.

Translate a budget into the correct control: weight is relative contention priority, quota caps CPU time, memory pressure/high-water behavior differs from a hard memory limit, and process/thread limits constrain different failure modes. Account for child processes and shared workload contention.

Use graceful shutdown first where the program supports it, wait within a defined budget, and escalate only as the authorized operation requires. Killing a PID does not necessarily terminate its descendants or release an externally committed job. Guard against PID reuse in automation.

Test limits under representative load and observe pressure, throttling, latency and OOM behavior. A limit's configured value is not evidence of an acceptable application response. Reference: [cgroup v2 kernel documentation](https://docs.kernel.org/admin-guide/cgroup-v2.html).
