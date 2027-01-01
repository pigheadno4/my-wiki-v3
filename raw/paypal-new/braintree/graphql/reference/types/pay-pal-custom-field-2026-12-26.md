<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-custom-field.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalCustomField

Object · GraphQL API

Custom field related to a PayPal payment method.

## Fields

- `name` (`String!`) — non-null: The name of this custom field (maximum 40 characters).
- `value` (`String!`) — non-null: The value for this custom field (maximum 4000 characters).

## Used by

- [PayPalBillingAgreementDetailsPayload](/braintree/graphql/reference/types/pay-pal-billing-agreement-details-payload) — Object; customFields

## GraphQL definition

```graphql
type PayPalCustomField {
  name: String!
  value: String!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
