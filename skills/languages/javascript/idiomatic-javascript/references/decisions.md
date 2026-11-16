# JavaScript decisions

```javascript
// @ts-check
/** @param {unknown} input */
export function quantity(input) {
  if (typeof input !== "number" || !Number.isSafeInteger(input) || input <= 0) {
    return { kind: "rejected", reason: "positive safe integer required" };
  }
  return { kind: "accepted", value: input };
}
```

Use `Object.hasOwn` only if supported by the target. Checking a property's existence does not check its type. Prototype pollution defenses belong at data merge boundaries: avoid copying attacker-controlled keys into privileged configuration objects.

An AbortController sends a cancellation request to participating APIs; it is not a guarantee every side effect stopped. Test cancellation during a request and after a partial write. Distinguish a network failure from a business rejection and preserve already-committed effects.

For a stream, use the runtime's supported pipeline/disposal contract and observe failure on both producer and consumer. A successful HTTP status can still carry application-level failures.

Primary references: [Node.js documentation](https://nodejs.org/api/), [ECMAScript specification](https://tc39.es/ecma262/).
