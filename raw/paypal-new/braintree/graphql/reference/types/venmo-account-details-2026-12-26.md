<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-account-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoAccountDetails

Object · GraphQL API

Details about a Venmo Account.

## Fields

- `username` (`String`): The Venmo username, as chosen by the user.
- `venmoUserId` (`String`): The Venmo user ID.

## Used by

- [MerchantAccount](/braintree/graphql/reference/types/merchant-account) — Object; venmoAccount
- [PaymentMethodDetails](/braintree/graphql/reference/types/payment-method-details) — Union; Union member
- [PaymentMethodSnapshot](/braintree/graphql/reference/types/payment-method-snapshot) — Union; Union member

## GraphQL definition

```graphql
type VenmoAccountDetails {
  username: String
  venmoUserId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
