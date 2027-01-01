<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/pay-pal-account-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# PayPalAccountDetails

Object · GraphQL API

Details about a PayPal account.

## Fields

- `billingAgreementId` (`String`): The ID of the billing agreement for this PayPal account.
- `billingAddress` (`Address`): The billing address associated with the PayPal account.
- `shippingAddress` (`Address`): The shipping address associated with the PayPal account.
- `email` (`String`): The email address associated with the PayPal account.
- `phone` (`String`): The primary phone number associated with the PayPal account.
- `payerId` (`String`): The PayPal ID of the PayPal account.
- `firstName` (`String`): The first name on the PayPal account.
- `lastName` (`String`): The last name on the PayPal account.
- `cobrandedCardLabel` (`String`): The label of the co-branded card used as a funding source.
- `origin` (`PaymentMethodOrigin`): Additional information if the PayPal account was provided from a third-party origin, such as Apple Pay, Google Pay, or another digital wallet.
- `limitedUseOrderId` (`String`): Limited use PayPal provided Order ID (starts with O-).
- `selectedFinancingOption` (`SelectedPayPalFinancingOptionDetails`): Payer's selected financing option at the time of creating a transaction.
- `fundingSourceDescription` (`String`): Customer's Funding Instrument information.
- `vaultedBillingAgreementId` (`String`): The ID which can be used for editing the funding instrument for this PayPal account.

## Used by

- [MerchantAccount](/braintree/graphql/reference/types/merchant-account) — Object; paypalAccount
- [PaymentMethodDetails](/braintree/graphql/reference/types/payment-method-details) — Union; Union member
- [PayPalTransactionDetails](/braintree/graphql/reference/types/pay-pal-transaction-details) — Object; payee, payer

## GraphQL definition

```graphql
type PayPalAccountDetails {
  billingAgreementId: String
  billingAddress: Address
  shippingAddress: Address
  email: String
  phone: String
  payerId: String
  firstName: String
  lastName: String
  cobrandedCardLabel: String
  origin: PaymentMethodOrigin
  limitedUseOrderId: String
  selectedFinancingOption: SelectedPayPalFinancingOptionDetails
  fundingSourceDescription: String
  vaultedBillingAgreementId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
