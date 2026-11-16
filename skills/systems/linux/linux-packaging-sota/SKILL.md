---
name: linux-packaging-sota
description: "Install or reproduce Linux tooling through the host package policy, trusted repositories, and project-scoped environments."
---

# Linux packaging and environments

Inspect the distribution, package manager, existing repositories, project lockfiles and requested installation scope. A host package, user-local SDK, container, Flatpak or Nix environment can each fit a different task. Preserve the user's selected deployment model.

Prefer supported signed repositories and verify repository identity and key fingerprint from the vendor's primary channel. Per-repository key scoping limits trust. A downloaded key file is not trusted merely because a command succeeded.

Use package-manager interfaces intended for automation and the actual distribution/version. Do not add floating `latest` images or unpinned package references while claiming reproducibility. Record resolved versions/digests and rebuild constraints.

Rootless development containers often share the user's home and sockets; they are useful environment separation, not a hostile-code sandbox. Flatpak permissions vary. A Nix shell without a pinned input does not guarantee the same future package set.

For updates account for service restarts, security policy and rollback. Verify the installed executable identity and required behavior without altering unrelated global configuration. Do not impose a new package manager for a small dependency fix.
