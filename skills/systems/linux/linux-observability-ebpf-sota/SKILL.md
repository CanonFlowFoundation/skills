---
name: linux-observability-ebpf-sota
description: "Investigate Linux performance with bounded measurements, perf, and eBPF where host capabilities allow."
---

# Linux performance observation

Start from a concrete symptom, time window, workload and acceptable latency/resource budget. Use utilization, saturation and errors to select the resource to inspect. Load average, CPU percentage and free memory are clues, not diagnoses.

Read available /proc, cgroup and pressure metrics, then choose a targeted tool. perf/eBPF availability depends on kernel configuration, BTF/symbols, privileges and policy. Neither near-zero overhead nor production safety is universal.

Bound collection by duration, target PID/cgroup, event rate and output volume. Check overhead and lost events. System-wide execution/file/network traces can expose sensitive data; collect only what the investigation needs.

Use on-CPU profiles for CPU work, off-CPU/wait evidence for blocking, and latency distributions for I/O. Validate stack unwinding and symbolization before trusting a flame graph. Sampling bias and dropped events limit conclusions.

Compare before/after under equivalent workloads and record tool/kernel versions and collection parameters. A profile points to observed execution; it does not prove causality or justify tuning an unrelated setting. Stop tracing when the question is answered. Reference: [BPF kernel documentation](https://docs.kernel.org/bpf/).
