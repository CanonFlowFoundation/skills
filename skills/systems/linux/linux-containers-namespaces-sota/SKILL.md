---
name: linux-containers-namespaces-sota
description: "Reason about Linux container isolation using namespaces, cgroups, capabilities, mounts, and actual runtime settings."
---

# Containers and namespaces

Inventory runtime, rootless/rootful mode, user mappings, namespace membership, cgroup controllers, mounts, devices, networking and security profiles. A container image is packaging; actual runtime configuration defines isolation.

Namespaces separate views and identifiers. Cgroups constrain/account resources. Capabilities, seccomp and MAC constrain operations. None of these alone constitutes a hostile-workload security guarantee, and rootless operation does not make host-mounted files safe from the container's authorized user.

Use the existing runtime's supported configuration for the requested capability. Minimize host mounts, devices and privileges. Avoid `--privileged` as a generic permission fix. Understand mount propagation and writable bind mounts before running third-party workloads.

For debugging, inspect the correct namespace and host/container path mapping; a service can listen inside its namespace without being published to the host. Entering a namespace is an operational action with the target's actual access implications.

Verify the workload can perform its required operation while prohibited access and resource overuse are controlled. Retain image digest and runtime configuration when reproducibility matters. Do not treat a dev container with the home directory mounted as a sandbox for untrusted code. Reference: [Linux namespaces manual](https://man7.org/linux/man-pages/man7/namespaces.7.html).
