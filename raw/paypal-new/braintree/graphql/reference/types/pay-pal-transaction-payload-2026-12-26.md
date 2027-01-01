<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-transaction-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalTransactionPayload

Object · GraphQL API

Top-level output field from creating a PayPal transaction.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `transaction` (`Transaction`): The transaction representing the charge on the payment method.
- `billingAgreementWithPurchasePaymentMethod` (`PaymentMethod`): If the paymentMethodId passed to this mutation was a single-use PayPal payment method created with the [Billing Agreement with Purchase flow](https://developers.braintreepayments.com/guides/paypal/checkout-with-paypal/javascript/v3#checkout-using-paypal-billing-agreement-with-purchase-flow), then this field will be populated with a multi-use PayPal payment method created alongside the transaction. Otherwise, this will be null.

## Used by

- [authorizePayPalAccount](/braintree/graphql/reference/mutations/authorize-pay-pal-account) — Mutation
- [chargePayPalAccount](/braintree/graphql/reference/mutations/charge-pay-pal-account) — Mutation

## GraphQL definition

```graphql
type PayPalTransactionPayload {
  clientMutationId: String
  transaction: Transaction
  billingAgreementWithPurchasePaymentMethod: PaymentMethod
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
