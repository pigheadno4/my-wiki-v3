<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/refund-payment-method-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RefundPaymentMethodDetails

Union · GraphQL API

A union of all possible payment method refund details.

## Possible types

- `PayPalRefundDetails`
- `PayPalLocalPaymentRefundDetails`
- `SEPADirectDebitRefundDetails`

## Used by

- [Refund](/braintree/graphql/reference/types/refund) — Object; details

## GraphQL definition

```graphql
union RefundPaymentMethodDetails = PayPalRefundDetails | PayPalLocalPaymentRefundDetails | SEPADirectDebitRefundDetails
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
