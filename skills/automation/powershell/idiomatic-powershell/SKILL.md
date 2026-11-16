---
name: idiomatic-powershell
description: "Write or review PowerShell automation using object pipelines, explicit native exit handling, and scoped side effects."
---

# PowerShell automation

Inspect PowerShell edition/version and operating system. Use objects in the pipeline and format only at presentation. A function unintentionally emits every uncaptured success-stream value, not just its explicit return; suppress or assign incidental output.

Use advanced functions, approved Verb-Noun names and parameter validation when building reusable commands. Choose `SupportsShouldProcess` for commands whose destructive operation benefits from WhatIf/Confirm semantics; honor existing task authorization rather than inventing a separate approval workflow.

Distinguish terminating errors, non-terminating errors and native executable exit codes. Use `-ErrorAction Stop` where catch must handle a cmdlet failure. Capture `$LASTEXITCODE` immediately after the native command; `$?` and `$ErrorActionPreference` are not universal substitutes across PowerShell versions.

Pass native arguments as separate values and account for the target version's argument handling. Do not concatenate executable source or use Invoke-Expression for untrusted input. JSON serialization depth and text encoding must match the interface contract.

Own temporary files, sessions and disposable resources with try/finally. SecureString is not a cross-platform encryption guarantee. Avoid secrets in process arguments, history and logs.

Test object shape, empty/multiple inputs, expected failure, a real native nonzero exit, paths with spaces and relevant platform differences. Report unavailable PowerShell/platform lanes explicitly. Reference: [PowerShell documentation](https://learn.microsoft.com/powershell/).
