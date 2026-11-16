---
name: linux-boot-uki-sota
description: "Diagnose or change Linux boot, Secure Boot, initramfs, or unified kernel images using the host boot chain."
---

# Linux boot and UKIs

Inventory firmware mode, bootloader, EFI System Partition, kernel/initramfs generation, disk encryption and Secure Boot state. Read existing distribution tooling and configuration. GRUB, systemd-boot and other supported paths have different contracts; a UKI is an option, not a universal replacement.

Trace the failing layer from firmware entry through loader, kernel command line, initramfs, root mount and userspace. Preserve exact error messages and the currently bootable entry before rebuilding artifacts. Do not infer a TPM/Secure Boot guarantee from the presence of a signed file alone.

For a requested change, use the distribution-supported generator and signing process. Keep keys/credentials out of logs and repository content. Validate architecture, paths, signatures and boot entries without overwriting the only recovery entry.

TPM-bound unlock must account for PCR policy, authorized updates, recovery keys and hardware changes. Measured boot and verified boot are related but distinct. A successful artifact build is not evidence that the next reboot will succeed.

Document which artifact changed, how it was generated, the fallback entry and actual boot evidence when available. Do not reboot or replace a boot chain merely to complete a documentation example. Reference: [systemd boot documentation](https://systemd.io/BOOT_LOADER_SPECIFICATION/).
