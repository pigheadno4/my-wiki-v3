<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-user-contact-preference.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalUserContactPreference

Enum · GraphQL API

PayPal User Contact Preference types.

## Values

- `NO_CONTACT_INFO`: Default Option. No contact information provided by the customer.
- `RETAIN_CONTACT_INFO`: Merchant has pre-filled contact information (email/phone) that cannot be modified by the customer.
- `UPDATE_CONTACT_INFO`: Merchant allows the customer to provide or update contact information (email/phone).

## Used by

- [PayPalExperienceProfileInput](/braintree/graphql/reference/types/pay-pal-experience-profile-input) — Input; contactPreference

## GraphQL definition

```graphql
enum PayPalUserContactPreference {
  NO_CONTACT_INFO
  RETAIN_CONTACT_INFO
  UPDATE_CONTACT_INFO
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
