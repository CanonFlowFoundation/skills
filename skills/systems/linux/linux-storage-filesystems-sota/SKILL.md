---
name: linux-storage-filesystems-sota
description: "Diagnose or plan Linux mounts, filesystem capacity, snapshots, encryption, and recovery for an actual workload."
---

# Linux storage

Inventory block devices, filesystem, mount topology, encryption, RAID/LVM layers and backup/restore state before proposing changes. Identify the exact path and device; a mountpoint inside a container can hide the host topology.

Keep a supported ext4/XFS/LVM deployment when it fits the workload. Btrfs/ZFS offer useful copy-on-write features but introduce their own operational requirements. Do not recommend a filesystem migration solely as modernization.

Distinguish free bytes, inodes, quotas, thin provisioning, reserved space, snapshots and open-deleted files. Snapshots consume shared storage and are not independent backups. RAID availability is not protection against accidental deletion or ransomware.

For mount changes use stable identifiers and the distribution's configuration mechanism. Validate fstab syntax/targets before application; `mount -a` mutates mounts and is not a harmless syntax check. Review boot-critical ordering and recovery before changing root or encrypted volumes.

For destructive provisioning or migration, confirm exact source/destination and authorization from the actual task. Verify backups through a restore exercise where that guarantee is required. Document durability assumptions: atomic rename, fsync, replication and backup solve different failures.
