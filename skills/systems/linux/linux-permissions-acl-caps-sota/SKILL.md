---
name: linux-permissions-acl-caps-sota
description: "Diagnose Linux access failures and design narrow DAC, ACL, capability, and MAC permissions."
---

# Linux permissions

Identify the effective user/groups, parent-directory traversal, file mode, ACL mask, mount options and MAC policy. Check the exact denied operation before changing permissions; opening, creating, renaming and deleting have different requirements.

Grant only the requested principal and operation. Mode bits can be sufficient; ACLs help when multiple named principals need distinct access. Default ACLs affect newly created entries, and the effective mask can restrict named permissions. A recursive chmod can alter that mask and executable bits unexpectedly.

Capabilities grant particular powers but some are broad and can enable escalation. Prefer service-level capability bounds or socket activation where appropriate. Review file capabilities together with ownership and who can replace or execute the file.

SELinux/AppArmor can deny an operation allowed by DAC. Inspect the policy denial and use a persistent supported policy/label adjustment. A transient `chcon` may be overwritten by relabelling; disabling MAC or granting world write is not a diagnosis.

Prepare a narrow change and verify access as the actual service identity. For recursive changes inspect scope and symlinks first. Record the previous state when rollback is needed. `chattr +i` is a filesystem attribute, not an authorization model or an appropriate default fix for managed configuration.
