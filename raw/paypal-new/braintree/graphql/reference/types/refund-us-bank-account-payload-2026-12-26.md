<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/refund-us-bank-account-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RefundUsBankAccountPayload

Object · GraphQL API

Top-level output field from creating a detached refund for a US Bank Account.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `refund` (`Refund`): The information about the created refund.

## Used by

- [refundUsBankAccount](/braintree/graphql/reference/mutations/refund-us-bank-account) — Mutation

## GraphQL definition

```graphql
type RefundUsBankAccountPayload {
  clientMutationId: String
  refund: Refund
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
