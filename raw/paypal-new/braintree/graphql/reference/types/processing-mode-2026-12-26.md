<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/processing-mode.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ProcessingMode

Enum · GraphQL API

A value identifying whether the authorization for a transaction was requested online or as a deferred authorization.

## Values

- `DEFERRED`
- `ONLINE`

## Used by

- [SearchProcessingModeInput](/braintree/graphql/reference/types/search-processing-mode-input) — Input; in, is
- [Transaction](/braintree/graphql/reference/types/transaction) — Object; processingMode

## GraphQL definition

```graphql
enum ProcessingMode {
  DEFERRED
  ONLINE
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
