---
name: linux-networking-sota
description: "Diagnose or configure Linux connectivity, routes, DNS, and firewalls using the host network manager."
---

# Linux networking

Diagnose in layers: interface/link, address, route, name resolution, listening service and application protocol. Use `ip`/`ss` where available and inspect the correct namespace. A failed ping does not prove TCP failure; a DNS answer does not prove the application can connect.

Determine whether NetworkManager, networkd, another manager or container runtime owns configuration. Use its persistent interface rather than editing a generated resolver file or installing competing firewall rules. nftables is not a reason to bypass firewalld/ufw or a runtime-managed ruleset.

For remote changes prepare a bounded diff and recovery appropriate to the risk of losing the active connection. Check IPv4 and IPv6, stateful return traffic, DNS/search domains and default routes. Do not flush a production ruleset as a diagnostic shortcut.

Inspect structured output when automating, but verify command availability and schema for the host version. Avoid logging credentials, URL tokens and packet contents unless required and authorized.

Verify the intended service from the relevant client/network and inspect actual rules/routes after application. A local listening socket does not establish external reachability, TLS identity or authorization. Reference: [iproute2 source and documentation](https://git.kernel.org/pub/scm/network/iproute2/iproute2.git/).
