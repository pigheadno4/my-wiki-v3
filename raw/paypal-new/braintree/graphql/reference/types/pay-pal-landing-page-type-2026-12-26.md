<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-landing-page-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalLandingPageType

Enum · GraphQL API

The type of landing page to display on the PayPal site for user checkout.

## Values

- `BILLING`
- `DEFAULT`
- `LOGIN`

## Used by

- [PayPalBillingAgreementExperienceProfileInput](/braintree/graphql/reference/types/pay-pal-billing-agreement-experience-profile-input) — Input; landingPageType
- [PayPalExperienceProfileInput](/braintree/graphql/reference/types/pay-pal-experience-profile-input) — Input; landingPageType

## GraphQL definition

```graphql
enum PayPalLandingPageType {
  BILLING
  DEFAULT
  LOGIN
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
