---
name: modern-linux
description: "Route Linux administration work using the host distribution, init system, capabilities, and operational constraints."
---

# Linux administration compass

Inspect the actual environment before selecting commands: distribution, kernel, init system, container/VM boundary, available tools, filesystem and privilege model. systemd, cgroup v2, a particular resolver and UEFI are capabilities to detect, not properties of every Linux host.

Start with bounded read-only observations and select the relevant topic: services, process/resource control, permissions, authentication, networking, storage, boot, containers, packaging or profiling. Prefer structured interfaces where they are available; human-oriented command output can still be useful for diagnosis.

Preserve the deployment's chosen managers. Avoid editing networkd files on a NetworkManager-managed host, changing firewall backends beneath a manager, or replacing a bootloader/storage stack during an unrelated fix. Modern alternatives are options whose compatibility must be established.

For a requested configuration change, prepare the concrete diff, validate it with the host's tools, apply within existing authorization and verify the intended behavior. For changes that can sever remote access or damage data, establish recovery and rollback appropriate to that actual change. Do not add approval loops for routine already-authorized work.

Distinguish commands that inspect state from commands that mutate it in examples. A dry-run or syntax check does not establish successful runtime configuration. Report observed results and any capability or privilege gap.
