<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-us-bank-account-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeUsBankAccountPayload

Object · GraphQL API

Top-level fields returned from a tokenized US bank account.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): A single-use payment method.

## Used by

- [tokenizeUsBankAccount](/braintree/graphql/reference/mutations/tokenize-us-bank-account) — Mutation
- [tokenizeUsBankLogin](/braintree/graphql/reference/mutations/tokenize-us-bank-login) — Mutation

## GraphQL definition

```graphql
type TokenizeUsBankAccountPayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
