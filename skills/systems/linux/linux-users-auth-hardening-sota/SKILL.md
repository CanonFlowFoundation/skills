---
name: linux-users-auth-hardening-sota
description: "Configure Linux service identities, privilege delegation, and SSH/PAM access for a specific host policy."
---

# Users, authentication and privilege

Inspect local/directory identity sources, SSH configuration layering, PAM stack and available privilege tools. Keep service identities separate from interactive users where the deployment requires it. Do not replace sudo with run0/polkit solely because a newer tool exists.

Grant a narrowly defined operation through the host's supported policy. Validate sudoers changes with `visudo`; avoid wildcard command rules that permit arbitrary argument or file substitution. Group membership and service credentials are privileges too.

For SSH changes inspect effective configuration, validate syntax and preserve an authenticated recovery path before altering the active remote access method. Key-only access or certificates are deployment decisions; do not disable the only working authentication mechanism before its replacement is verified.

Account for key rotation, revocation, service ownership, expiry and audit needs. Keep private keys/passwords out of command lines and logs. PAM changes can affect every login and need a concrete recovery plan, not a generic copied hardening block.

Test the intended allowed and denied access as the actual identity. A syntax-valid configuration is not proof that login or delegation works. Apply already-authorized changes without inventing repeated approval gates. Reference: [OpenSSH manuals](https://www.openssh.com/manual.html).
