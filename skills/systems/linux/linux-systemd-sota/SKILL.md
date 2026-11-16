---
name: linux-systemd-sota
description: "Create, debug, or harden systemd services, timers, and sockets on systems that use systemd."
---

# systemd units

Check systemd version, system/user manager and distribution conventions. Inspect the effective unit and drop-ins with `systemctl cat` before editing. Prefer a focused drop-in over replacing a vendor unit.

Choose service type, readiness, restart behavior and dependencies from the application's lifecycle. Ordering is not readiness; `After=` alone does not start a dependency. Use a timer for the requested scheduling behavior, accounting for missed runs, time zones and overlap.

Keep `ExecStart` arguments literal according to systemd parsing; it is not an interactive shell command. Use the supported credential/environment mechanism and avoid secrets in unit text or process arguments. Define working directory, service identity and file ownership explicitly.

Apply sandboxing and resource controls that the service actually supports. Dynamic users, read-only paths, capability bounds and network restrictions can break legitimate work; test the required operations. Container/user-manager capabilities may differ.

Validate syntax with available systemd tooling, reload the correct manager after a unit change and inspect status/journal plus actual application behavior. A running process is not necessarily healthy. Establish rollback for a production service change within the user's authorized scope. Reference: [systemd manuals](https://www.freedesktop.org/software/systemd/man/latest/).
