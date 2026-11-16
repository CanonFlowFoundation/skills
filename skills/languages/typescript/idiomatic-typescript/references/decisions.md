# TypeScript decisions

```typescript
export type Quantity = { kind: "accepted"; value: number }
  | { kind: "rejected"; reason: string };
export function quantity(input: unknown): Quantity {
  return typeof input === "number" && Number.isSafeInteger(input) && input > 0
    ? { kind: "accepted", value: input }
    : { kind: "rejected", reason: "positive safe integer required" };
}
export function render(q: Quantity): string {
  switch (q.kind) {
    case "accepted": return String(q.value);
    case "rejected": return q.reason;
    default: { const impossible: never = q; return impossible; }
  }
}
```

A structural type is not a sealed runtime capability. If consumers can construct the accepted shape, enforce stronger construction at a trusted module boundary where needed. Test `NaN`, infinity, fractional/unsafe integers, strings and valid values.

`ReadonlyArray<T>` permits mutation through another alias to the underlying array. Object spread is shallow. `satisfies` checks compatibility without coercing the expression; it is not runtime validation.

For asynchronous work record max concurrent items/bytes, AbortSignal propagation and partial-result semantics. A rejected Promise can leave already-started work running.

Official reference: [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html).
