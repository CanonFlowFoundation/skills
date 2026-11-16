# Rust decisions

```rust
#[derive(Debug, PartialEq, Eq)]
pub enum QuantityError { NonPositive }
#[derive(Debug, PartialEq, Eq)]
pub struct Quantity(u32);
impl Quantity {
    pub fn new(value: u32) -> Result<Self, QuantityError> {
        if value == 0 { Err(QuantityError::NonPositive) } else { Ok(Self(value)) }
    }
    pub fn value(&self) -> u32 { self.0 }
}
```

Private fields limit safe construction across the module boundary; they do not prove every semantic business invariant. Test both branches and transitions. Use checked arithmetic for amounts/counters whose overflow is meaningful.

An iterator chain can hide allocation or repeated work. Prefer a clear loop for fallible accumulation or early termination when it makes the contract clearer. Async runtimes are dependencies: keep the existing runtime unless a demonstrated requirement changes it.

For cancellation, dropping a future does not undo committed I/O or necessarily terminate a separately spawned task. Establish how tasks are joined/aborted and how partial writes are recovered. A channel bounded in item count does not bound bytes for variable-size messages.

Primary references: [Rust book](https://doc.rust-lang.org/book/), [Rust reference](https://doc.rust-lang.org/reference/).
