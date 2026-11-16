# C# decisions

## Boundary outcome without a new dependency

This complete example uses ordinary records; the switch is not a claim of closed-union exhaustiveness.

```csharp
namespace Example;
public abstract record QuantityResult;
public sealed record Accepted(int Value) : QuantityResult;
public sealed record Rejected(string Reason) : QuantityResult;
public static class Quantities
{
    public static QuantityResult Parse(int value) => value > 0
        ? new Accepted(value) : new Rejected("quantity must be positive");
}
```

Keep construction of trusted domain values controlled when positivity is an invariant: this result representation alone does not stop callers constructing `Accepted(-1)`. Prefer a private validated value or the project's existing constrained-value implementation for that requirement.

## Native union lane

Pin the SDK and compile a minimal case declaration and exhaustive match with that SDK before authoring native syntax. Read that compiler's primary documentation: syntax and diagnostics in preview lanes can change. Add a new alternative in an isolated compile-negative fixture to check whether missing case handling is actually diagnosed. Do not claim that an analyzer prototype substitutes for the compiler.

## Framework and security boundaries

Map EF-tracked entities/HTTP DTOs to domain inputs; validate lengths, ranges, identifiers, authorization and concurrency tokens where relevant. Parameterize data values in SQL and allowlist identifiers. Treat retry of a failed write as a business/idempotency decision.

A dependency advisory remediation needs the resolved transitive graph and runtime/native asset checked, not just a direct version edit. A clean scan says only what that database and coverage observed.

Official references: [C# reference](https://learn.microsoft.com/dotnet/csharp/language-reference/), [nullable reference types](https://learn.microsoft.com/dotnet/csharp/nullable-references).
