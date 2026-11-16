# Java decisions

```java
package example;
public record Quantity(int value) {
    public Quantity {
        if (value <= 0) throw new IllegalArgumentException("positive quantity required");
    }
}
```

Store as `example/Quantity.java`. This contract uses an exception for invalid construction. An input-facing parser can instead return the project's explicit validation outcome without throwing for ordinary rejection.

For `record Order(List<Line> lines)`, a compact constructor can assign `lines = List.copyOf(lines)` if rejecting null elements and taking a shallow immutable copy fits the contract. Mutable Line objects still need their own ownership policy.

For parallel blocking work, cap in-flight requests and connection acquisition. Interruption must propagate or restore interrupt status as appropriate; swallowing it creates shutdown bugs. A timeout waiting on a Future does not automatically cancel the underlying external operation.

Primary reference: [Java specifications](https://docs.oracle.com/javase/specs/).
