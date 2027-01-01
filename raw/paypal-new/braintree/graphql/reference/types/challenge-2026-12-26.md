<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/challenge.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# Challenge

Enum · GraphQL API

A list of challenges that are required by the current merchant to process a given credit card.

## Values

- `CVV`
- `POSTAL_CODE`

## Used by

- [ClientConfiguration](/braintree/graphql/reference/types/client-configuration) — Object; challenges
- [CreditCardConfiguration](/braintree/graphql/reference/types/credit-card-configuration) — Object; challenges

## GraphQL definition

```graphql
enum Challenge {
  CVV
  POSTAL_CODE
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
