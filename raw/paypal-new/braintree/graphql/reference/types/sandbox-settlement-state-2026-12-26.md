<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/sandbox-settlement-state.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SandboxSettlementState

Enum · GraphQL API

The settlement state when forcing transaction settlement in the sandbox environment.

## Values

- `SETTLED`
- `SETTLEMENT_DECLINED`

## Used by

- [SandboxSettleTransactionInput](/braintree/graphql/reference/types/sandbox-settle-transaction-input) — Input; settlementState

## GraphQL definition

```graphql
enum SandboxSettlementState {
  SETTLED
  SETTLEMENT_DECLINED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
