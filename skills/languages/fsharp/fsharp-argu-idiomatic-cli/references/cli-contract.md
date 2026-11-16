# CLI contract

Define before implementation: invocation grammar, option precedence, defaults, environment/config semantics, stdout result shape, stderr diagnostics and exit mapping. Use Argu's installed documentation rather than copying an attribute from another release.

Structure F# declarations in dependency order: define `exitOf` before `main`. A later `and` binding requires a valid recursive binding group; it is not a general forward declaration.

Do not catch cancellation as a validation error. For Ctrl-C, cancel the owned operation, await cleanup and return the documented exit. Test invalid input without starting database/network work. Keep a record of the actual executable and arguments used by process tests.

Primary reference: [Argu](https://fsprojects.github.io/Argu/).
