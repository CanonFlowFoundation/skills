# One change, two readers

## Decision

An example domain project may have no project references.
The owner applies that decision to Debug and Release.
A build file introduces a conditional reference. The application still passes its behavior tests.

## Reviewer brief

The project file shows no change. The effective Debug graph now includes a second component.
Release has no such reference. The owner must decide whether to revise the boundary.
Keep the existing rule and its original tests until that decision changes.

## Agent brief

Use an isolated fixture. Keep the domain code and policy fixed.
Compare a control, a direct reference and a shared import.
For a trusted project, inspect the evaluated items in each required configuration.

```text
dotnet msbuild Domain.csproj -nologo -p:Configuration=Debug -getItem:ProjectReference
dotnet msbuild Domain.csproj -nologo -p:Configuration=Release -getItem:ProjectReference
```

Adapt the path and framework to the project. Build evaluation can load project code.
Capture the defining file and resolved target. Compare those with the assembly references.
An unused dependency can vanish from the assembly. A missing evaluation leaves the graph unknown.
Retain compiler, application test, verifier and independent comparison results separately.

## Transfer the method to data

Use a frozen reservation trace with a request key and integer cents.
Compare the recorded reply, ledger, outbox, event and index for the same observation window.
A one-cent index difference is an observed mismatch. A missing event outside the window remains unobserved.
Distinguish both from an explicit mapping rejection. Report only the first supported disagreement.
Use approved fixtures. A live investigation needs separate authorization and current read-only proof for every source.
