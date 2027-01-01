<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/tokenize-credit-card-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TokenizeCreditCardOptionsInput

Input · GraphQL API

Credit card tokenization options.

## Fields

- `validate` (`Boolean`): Whether to run validations on credit card fields. Validations default to true when supported by the authentication method; otherwise they default to false and cannot be enabled.

## Used by

- [TokenizeCreditCardInput](/braintree/graphql/reference/types/tokenize-credit-card-input) — Input; options

## GraphQL definition

```graphql
input TokenizeCreditCardOptionsInput {
  validate: Boolean
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
