<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/local-payment-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# LocalPaymentDetails

Object · GraphQL API

Local payment specific details on a transaction.

## Fields

- `origin` (`PaymentMethodOrigin`): Additional information about the local payment method provided from a third-party origin, such as PayPal or another regional payment method provider.
- `type` (`LocalPaymentMethodType`): Regional payment method selected by the customer.
- `displayName` (`String`): Description of the payment method that can be displayed to customers.
- `implicitlyVaultedPaymentMethodId` (`String`): Payment method identifier for recurrent local payment.

## Used by

- [PaymentMethodSnapshot](/braintree/graphql/reference/types/payment-method-snapshot) — Union; Union member

## GraphQL definition

```graphql
type LocalPaymentDetails {
  origin: PaymentMethodOrigin
  type: LocalPaymentMethodType
  displayName: String
  implicitlyVaultedPaymentMethodId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
