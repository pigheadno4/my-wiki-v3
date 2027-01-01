<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-context-error.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreContextError

Object · GraphQL API

An in-store context error object.

## Fields

- `message` (`String`): The text explanation of the in-store context error.
- `errorCode` (`String`): A unique code identifying the error, which can be used to look up a [detailed description](https://braintree.gitbook.io/in-person/guides/graphql-error-handling#table-1-error-code-explanations).

## Used by

- [RequestAuthorizeInStoreContext](/braintree/graphql/reference/types/request-authorize-in-store-context) — Object; errors
- [RequestChargeInStoreContext](/braintree/graphql/reference/types/request-charge-in-store-context) — Object; errors
- [RequestPrintInStoreContext](/braintree/graphql/reference/types/request-print-in-store-context) — Object; errors

## GraphQL definition

```graphql
type InStoreContextError {
  message: String
  errorCode: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
