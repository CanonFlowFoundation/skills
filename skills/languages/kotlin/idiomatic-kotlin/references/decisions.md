# Kotlin decisions

```kotlin
sealed interface QuantityResult {
    data class Accepted(val value: Int) : QuantityResult
    data class Rejected(val reason: String) : QuantityResult
}
fun quantity(value: Int): QuantityResult =
    if (value > 0) QuantityResult.Accepted(value)
    else QuantityResult.Rejected("positive integer required")
```

This models parsing results; a public Accepted constructor alone does not restrict all callers to positive values. Add a private validated domain value where that invariant must be enforced across modules.

When translating exceptions at a coroutine boundary, catch `CancellationException` and rethrow it before mapping expected transport/provider failures. A dispatcher does not bound queue depth; use a worker limit or bounded channel and define order and shutdown.

An Android permission or background-execution behavior needs device/platform evidence. A passing JVM unit test does not establish it. Preserve those gaps in an assessment.

Primary references: [Kotlin documentation](https://kotlinlang.org/docs/home.html), [coroutines guide](https://kotlinlang.org/docs/coroutines-guide.html).
