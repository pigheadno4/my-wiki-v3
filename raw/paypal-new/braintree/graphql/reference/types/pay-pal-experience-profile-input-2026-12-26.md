<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-experience-profile-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalExperienceProfileInput

Input · GraphQL API

Controls the experience in a PayPal approval flow.

## Fields

- `brandName` (`String`): Merchant brand name to be displayed on the PayPal approval pages.
- `collectShippingAddress` (`Boolean`) — deprecated since 2026-09-10: Indicates whether a shipping address will be collected from the customer during the agreement approval flow. If a shipping address is provided by the merchant, this field has no effect — the merchant-provided address takes precedence regardless of this setting.
- `landingPageType` (`PayPalLandingPageType`): Specifies the PayPal page to display when a user lands on the PayPal site to complete the payment.
- `locale` (`Language`): Locale of the PayPal payment approval experience.
- `shippingAddressEditable` (`Boolean`) — deprecated since 2026-09-10: Indicates whether to enable user editing of the shipping address. Only applies when shipping address is provided by merchant.
- `userAction` (`PayPalUserAction`): Presents the customer with either the Continue or Pay Now (COMMIT) checkout flow. Default is Continue flow if the field is not provided.
- `contactPreference` (`PayPalUserContactPreference`): Indicates the contact information preferred by the customers.
- `shippingPreference` (`PayPalShippingPreference`): Controls how the buyer's shipping address is handled during checkout.

## Used by

- [CreatePayPalOneTimePaymentInput](/braintree/graphql/reference/types/create-pay-pal-one-time-payment-input) — Input; paypalExperienceProfile

## GraphQL definition

```graphql
input PayPalExperienceProfileInput {
  brandName: String
  collectShippingAddress: Boolean @deprecated(reason: "Please use `shippingPreference` instead.")
  landingPageType: PayPalLandingPageType
  locale: Language
  shippingAddressEditable: Boolean @deprecated(reason: "Please use `shippingPreference` instead.")
  userAction: PayPalUserAction
  contactPreference: PayPalUserContactPreference
  shippingPreference: PayPalShippingPreference
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
