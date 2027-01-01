<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-cvv-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeCvvPayload

Object · GraphQL API

Top-level fields returned from a tokenized CVV.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `tokenizedCvv` (`TokenizedCvv`): A single-use tokenized CVV.
- `singleUseToken` (`PaymentMethod`) — deprecated since 2020-08-24: A single-use payment method representing just a CVV.

## Used by

- [tokenizeCvv](/braintree/graphql/reference/mutations/tokenize-cvv) — Mutation

## GraphQL definition

```graphql
type TokenizeCvvPayload {
  clientMutationId: String
  tokenizedCvv: TokenizedCvv
  singleUseToken: PaymentMethod @deprecated(reason: "This mutation does not create a full PaymentMethod. Use `tokenizedCvv` instead.")
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
