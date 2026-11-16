---
name: fsharp-oracle-data-access
description: "Implement F# Oracle data access with explicit mapping, bind parameters, owned resource lifetimes, and precise failure handling."
---

# F# Oracle data access

Inspect the actual ODP.NET version, Oracle server contract and existing data-access layer. Retain EF Core, Dapper, Donald or raw ODP.NET where appropriate; select by mapping, streaming, transactions and supported async/cancellation behavior, rather than an unconditional ORM ban.

Keep nullable/CLIMutable database DTOs at the adapter boundary. Map `DBNull`, Oracle empty-string semantics, decimal precision, timestamp/time-zone rules and LOB ownership explicitly into domain values. A type provider or row mapper does not validate all domain invariants.

Bind data values and set binding-by-name deliberately when the provider requires it. SQL identifiers are not bind parameters: choose them from an allowlist and quote with the correct Oracle identifier rules. Avoid placing connection strings, bind values containing secrets, or customer rows in logs.

Own connection, transaction, command and reader across the full asynchronous enumeration. Do not return a sequence backed by a disposed reader. For large extracts measure fetch size and LOB behavior, bound downstream queues and persist restart identity.

Preserve cancellation instead of translating it to timeout. Retry only classified transient operations with a known transaction/idempotency contract. A lost commit response is ambiguous; blind retries can duplicate writes.

Test null/empty, numeric limits, timestamp round trips, disposal on failure and the real provider/server integration. Mocks do not establish provider async behavior. Reference: [ODP.NET documentation](https://docs.oracle.com/en/database/oracle/oracle-database/19/odpnt/).
