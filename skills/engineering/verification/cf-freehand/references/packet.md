# Packet checks

Use the helper on a stable local copy of one trusted review directory.
The preparer runs the installed helper outside the reviewer session.
It reads the packet metadata and the complete input directory locally.
Select an absolute attempt directory containing `packet.json`, `frozen.json`, `prompt.txt` and `input/`.
Use the packet digest and full Git commit from a separate trusted record.

Set `skill` to the installed skill directory. Use the [trusted checker](../scripts/check_packet.py).
Set the remaining variables to the approved directory, digest and revision.

```sh
python3 -I -B "$skill/scripts/check_packet.py" "$attempt" "$packet_sha256" "$commit"
```

Use Python 3.10 or later. Exit 0 reports matching bytes. Review remains unassessed.
Exit 2 stops reuse. Check the original files and the supplied identifiers before proceeding.
Use the project verifier for other formats or larger packets.

The helper checks the prompt and packet hashes and the declared repository identity.
It compares all regular files under `input/` with the frozen list.
It checks the author manifest file digest. It cannot authenticate the original author.
Check the actual Git tree, source membership and original receipts separately.
The helper checks one repository with 40-character Git identifiers, including the base and parent.
It rejects links and accepts up to 20,000 entries.
The size limits are 64 MiB per file and 512 MiB overall.
Use a stable directory. These checks cannot protect against concurrent file replacement.

## Supported layouts

The packet records `input_sha256`, `author_manifest_sha256` and `prompt_sha256`.
The input list maps relative file names to lowercase digests with 64 hexadecimal digits.
The frozen record binds the packet and prompt digests.
Use one subject declaration. Any embedded prompt must match the prompt file.
The subject file matches either the repository map or an object containing that map.
Include one repository with `commit`, `tree`, `parent` and `base`.
Include the subject, handoff, author manifest and nonempty source and evidence directories.

## Where to look

- **Loupe**. Check the atlas entry, render status and digest. Investigate missing or inconsistent browser evidence.
- **Sonde**. Check the invariant, window, delta and verdict. Investigate missing observations and disagreements.
- **DART**. Compare process traces for blocked and allowed paths. Check ownership, permissions and packet hashes.
- **Waymark**. Check the committed target and selected file. Keep bundle and file identities separate.
- **Assay**. Inspect the raw verdict, exit, coverage, policy and gaps. Investigate conflicting summaries.

Use local search to select lines. Preserve the complete output outside the prompt.
Use exact bytes for hashes and signatures. Inspect each failure in its original context.
A small review brief cannot replace a required check or a separate integration review.
