<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-payment-sepa-direct-debit-details-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchPaymentSEPADirectDebitDetailsInput

Input · GraphQL API

Input field for searching for payments by payment method snapshot SEPA Direct Debit details criteria.

## Fields

- `paymentId` (`SearchValueInput`): PayPal V2 OrderId.

## Used by

- [SearchPaymentPaymentMethodSnapshotInput](/braintree/graphql/reference/types/search-payment-payment-method-snapshot-input) — Input; sepaDirectDebitDetails

## GraphQL definition

```graphql
input SearchPaymentSEPADirectDebitDetailsInput {
  paymentId: SearchValueInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
