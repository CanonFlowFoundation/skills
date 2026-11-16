# Cleanup and exit semantics

```bash
#!/usr/bin/env bash
set -u
tmpdir=$(mktemp -d) || exit 1
cleanup() {
  local status=$?
  trap - EXIT
  rm -rf -- "$tmpdir"
  exit "$status"
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
if ! printf '%s\n' 'ready' > "$tmpdir/result"; then
  exit 1
fi
cat -- "$tmpdir/result"
```

This example explicitly checks the write and lets the last command determine success. It does not claim to handle SIGKILL, a hostile filesystem, or every possible descendant process. For a real parallel script define process-group ownership and wait for all children.

`if ! command; then status=$?` captures the negation's status, not the original command's status. Use `if command; then ...; else status=$?; ...; fi` when the original code matters.

Primary reference: [Bash manual](https://www.gnu.org/software/bash/manual/bash.html).
