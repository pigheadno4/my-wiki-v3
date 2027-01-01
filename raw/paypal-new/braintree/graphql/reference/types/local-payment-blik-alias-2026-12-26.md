<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/local-payment-blik-alias.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# LocalPaymentBlikAlias

Object · GraphQL API

BLIK alias for BLIK OneClick Local Payment transaction details.

## Fields

- `key` (`String`): BLIK OneClick alias key.
- `label` (`String`): BLIK OneClick alias label.

## Used by

- [PayPalLocalPaymentOriginDetails](/braintree/graphql/reference/types/pay-pal-local-payment-origin-details) — Object; blikAliases

## GraphQL definition

```graphql
type LocalPaymentBlikAlias {
  key: String
  label: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
