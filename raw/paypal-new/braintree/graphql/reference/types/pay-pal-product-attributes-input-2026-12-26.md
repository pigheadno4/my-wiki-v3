<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-product-attributes-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalProductAttributesInput

Input · GraphQL API

Product attributes input for PayPal billing agreement.

## Fields

- `paypalBillingAgreementChargePattern` (`PayPalBillingAgreementChargePattern`): Expected business/pricing model for a billing agreement (Charge Patterns).

## Used by

- [CreatePayPalBillingAgreementInput](/braintree/graphql/reference/types/create-pay-pal-billing-agreement-input) — Input; paypalProductAttributes

## GraphQL definition

```graphql
input PayPalProductAttributesInput {
  paypalBillingAgreementChargePattern: PayPalBillingAgreementChargePattern
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
