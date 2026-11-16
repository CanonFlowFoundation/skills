# Swift decisions

```swift
enum QuantityError: Error { case nonPositive }
struct Quantity: Equatable {
    let value: Int
    init(_ value: Int) throws {
        guard value > 0 else { throw QuantityError.nonPositive }
        self.value = value
    }
}
```

The initializer checks positivity. Computations still need overflow and business-limit handling. Test zero, negatives, valid values and any configured maximum.

## Reentrancy

For an inventory actor, reading stock, awaiting payment, then subtracting the previously observed stock can oversell. Reserve inventory within actor isolation before the await; finalize or release the reservation after the response. Persist an idempotency key if a retry could double-charge. Actor isolation alone does not solve this protocol.

Keep `MainActor` for UI-owned mutations. Moving CPU work into an async function does not automatically move it off the main actor. Establish executor behavior supported by the target compiler and measure blocking work.

Primary reference: [Swift programming language](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/).
