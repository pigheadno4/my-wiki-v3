<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/masterpass-origin-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MasterpassOriginDetails

Object · GraphQL API

Additional information about the payment method specific to Masterpass.

## Fields

- `bin` (`String`): The first 6 digits of the credit card, known as the Bank Identification Number. This BIN may differ from the BIN of the customer's actual card.

## Used by

- [PaymentMethodOriginDetails](/braintree/graphql/reference/types/payment-method-origin-details) — Union; Union member

## GraphQL definition

```graphql
type MasterpassOriginDetails {
  bin: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
