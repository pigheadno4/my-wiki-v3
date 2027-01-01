<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/emv-card-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# EmvCardInput

Input · GraphQL API

Input fields for an EMV card.

## Fields

- `emvData` (`String`): EMV data.

## Used by

- [TokenizeEmvCardInput](/braintree/graphql/reference/types/tokenize-emv-card-input) — Input; emvCard

## GraphQL definition

```graphql
input EmvCardInput {
  emvData: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
