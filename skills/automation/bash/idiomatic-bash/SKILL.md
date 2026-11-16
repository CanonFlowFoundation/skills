---
name: idiomatic-bash
description: "Write or review Bash scripts with correct quoting, status handling, cleanup, and safe process arguments."
---

# Bash automation

Identify Bash versus POSIX sh and the supported version. Use arrays for argument vectors and quote expansions. Shell source and data are different: JSON encoding is not shell escaping. Avoid `eval` and building commands in strings.

Choose failure handling deliberately. `set -euo pipefail` can help, but errexit has conditional/function/substitution exceptions, expected nonzero results need explicit handling, and pipefail can surface an expected SIGPIPE. Do not claim the header stops every failed command. Do not globally change IFS without a specific parsing need.

Use `mktemp` for temporary resources and one cleanup owner. Preserve the original exit status, handle signals deliberately, and do not use a cleanup trap that suppresses termination. Prefer `printf` to ambiguous echo escapes.

Read filenames through arrays/globs or NUL-delimited streams, never `for x in $(ls ...)`. Use `--` where the called command supports it. Process substitution can hide a producer's failure; capture and check it when its completeness matters.

Keep structured JSON as data and validate it with the selected parser. A long script is not automatically wrong; move to another language when parsing, state or concurrency makes that implementation clearer and the user permits the change.

Run `bash -n`, ShellCheck/shfmt if available, and behavior cases with spaces, leading dashes, newlines, empty input, command failure and cancellation as relevant. Read [the cleanup example](references/cleanup.md) for a tested signal/exit pattern.
