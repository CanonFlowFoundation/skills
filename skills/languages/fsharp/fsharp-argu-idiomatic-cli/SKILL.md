---
name: fsharp-argu-idiomatic-cli
description: "Build or review an F# command-line interface using Argu when that parser is selected by the project."
---

# F# CLI with Argu

Use Argu when requested or already adopted; a CLI task alone does not require replacing another parser. Inspect the installed package API before writing attributes or parser options.

Separate argument syntax, input validation, application execution and process exit. Define an argument DU with accurate usage text, parse once, and convert parse results into a trusted run specification. Defaults are legitimate when the product has a meaningful default; distinguish omitted input from explicitly supplied values when behavior differs.

Keep `Environment.Exit`, console streams and cancellation wiring in the entrypoint. Return an integer exit code after resources are cleaned up. Help should exit successfully; malformed usage, rejected work and unavailable dependencies need deliberate codes and stderr behavior.

Use secret/environment/config input only when part of the interface contract. Do not log credentials or pass them in example command lines. Quote paths in documentation and cover Unicode, spaces, duplicate options and `--` handling.

Read [CLI contract cases](references/cli-contract.md) when implementing. Check actual `--help`, a valid invocation, invalid input, cancellation and output redirection against the built CLI. Test the packaged executable where packaging is in scope; parser unit tests alone do not prove process behavior.
