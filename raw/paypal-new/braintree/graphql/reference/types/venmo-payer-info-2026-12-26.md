<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-payer-info.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoPayerInfo

Object · GraphQL API

Information about a payer's Venmo account.

## Fields

- `firstName` (`String`): The payer's first name.
- `lastName` (`String`): The payer's last name.
- `phoneNumber` (`String`): The payer's phone number.
- `email` (`EmailAddress`): The payer's email address.
- `externalId` (`String`): The external ID of the payer's Venmo account.
- `userName` (`String`): The username of the payer's Venmo account.
- `billingAddress` (`Address`): The payer's billing address.
- `shippingAddress` (`Address`): The payer's shipping address.

## Used by

- [VenmoPaymentContext](/braintree/graphql/reference/types/venmo-payment-context) — Object; payerInfo

## GraphQL definition

```graphql
type VenmoPayerInfo {
  firstName: String
  lastName: String
  phoneNumber: String
  email: EmailAddress
  externalId: String
  userName: String
  billingAddress: Address
  shippingAddress: Address
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
