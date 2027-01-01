<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/monetary-amount.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# MonetaryAmount

Object · GraphQL API

A monetary amount with currency.

## Fields

- `value` (`Amount`): The amount of money, either a whole number or a number with up to 3 decimal places.
- `currencyIsoCode` (`CurrencyCodeAlpha`) — deprecated since 2020-11-05: The ISO code for the money's currency.
- `currencyCode` (`CurrencyCodeAlpha`): The currency code for the monetary amount.

## Used by

- [AuthorizationAdjustment](/braintree/graphql/reference/types/authorization-adjustment) — Object; amount
- [AuthorizationExpiredEvent](/braintree/graphql/reference/types/authorization-expired-event) — Object; amount
- [AuthorizedEvent](/braintree/graphql/reference/types/authorized-event) — Object; amount
- [CreditCardTransactionDetails](/braintree/graphql/reference/types/credit-card-transaction-details) — Object; accountBalance
- [CreditCardVerificationDetails](/braintree/graphql/reference/types/credit-card-verification-details) — Object; amount
- [DisbursementDetails](/braintree/graphql/reference/types/disbursement-details) — Object; amount
- [Dispute](/braintree/graphql/reference/types/dispute) — Object; amountDisputed, amountWon
- [ExchangeRateQuote](/braintree/graphql/reference/types/exchange-rate-quote) — Object; baseAmount, quoteAmount
- [FailedEvent](/braintree/graphql/reference/types/failed-event) — Object; amount
- [GatewayRejectedEvent](/braintree/graphql/reference/types/gateway-rejected-event) — Object; amount
- [LocalPaymentContext](/braintree/graphql/reference/types/local-payment-context) — Object; amount
- [ParentAuthorization](/braintree/graphql/reference/types/parent-authorization) — Object; totalAmountAuthorized
- [Payment](/braintree/graphql/reference/types/payment) — Interface; amount
- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; amount
- [PayPalLocalPaymentOriginDetails](/braintree/graphql/reference/types/pay-pal-local-payment-origin-details) — Object; transactionFee
- [PayPalLocalPaymentRefundDetails](/braintree/graphql/reference/types/pay-pal-local-payment-refund-details) — Object; refundedFee
- [PayPalRefundDetails](/braintree/graphql/reference/types/pay-pal-refund-details) — Object; refundedFee
- [PayPalTransactionDetails](/braintree/graphql/reference/types/pay-pal-transaction-details) — Object; transactionFee
- [ProcessorDeclinedEvent](/braintree/graphql/reference/types/processor-declined-event) — Object; amount
- [RecurringBillingSubscriptionPlan](/braintree/graphql/reference/types/recurring-billing-subscription-plan) — Object; price
- [Refund](/braintree/graphql/reference/types/refund) — Object; amount
- [SelectedPayPalFinancingOptionDetails](/braintree/graphql/reference/types/selected-pay-pal-financing-option-details) — Object; discountAmount, monthlyPayment
- [SEPADirectDebitRefundDetails](/braintree/graphql/reference/types/sepa-direct-debit-refund-details) — Object; refundedFee
- [SEPADirectDebitTransactionDetails](/braintree/graphql/reference/types/sepa-direct-debit-transaction-details) — Object; transactionFee
- [SettledEvent](/braintree/graphql/reference/types/settled-event) — Object; amount
- [SettlementConfirmedEvent](/braintree/graphql/reference/types/settlement-confirmed-event) — Object; amount
- [SettlementDeclinedEvent](/braintree/graphql/reference/types/settlement-declined-event) — Object; amount
- [SettlementPendingEvent](/braintree/graphql/reference/types/settlement-pending-event) — Object; amount
- [SettlingEvent](/braintree/graphql/reference/types/settling-event) — Object; amount
- [SubmittedForSettlementEvent](/braintree/graphql/reference/types/submitted-for-settlement-event) — Object; amount
- [Transaction](/braintree/graphql/reference/types/transaction) — Object; amount, initialRequestedAuthorizationAmount
- [Verification](/braintree/graphql/reference/types/verification) — Object; amount
- [VoidedEvent](/braintree/graphql/reference/types/voided-event) — Object; amount

## GraphQL definition

```graphql
type MonetaryAmount {
  value: Amount
  currencyIsoCode: CurrencyCodeAlpha @deprecated(reason: "Use `currencyCode` instead.")
  currencyCode: CurrencyCodeAlpha
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
