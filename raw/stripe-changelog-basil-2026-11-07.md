<!-- Source URL: https://docs.stripe.com/changelog/basil -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Basil

**Basil** is the second release in our [new API versioning model](https://stripe.com/blog/introducing-stripes-new-api-release-process). As the first version in the Basil release, `2025-03-31.basil` introduces both breaking changes and new features—subsequent Basil versions will include only additive changes. (Our last release was [**Acacia**](https://docs.stripe.com/changelog/acacia.md): every time we introduce a breaking change version, we move to the next release.)

#### August 27, 2025

The August release of Basil introduces these features to our GA channel:

- **Payouts to Financial Accounts v2**: You can now [create a payout](https://docs.stripe.com/changelog/basil/2025-08-27/add-payout-method-to-payouts.md) to any v2 Financial Account by specifying its ID.
- **Third-party tax apps**: When using subscriptions in flexible billing mode, you can now [use any third-party tax app](https://docs.stripe.com/changelog/basil/2025-08-27/3p-tax.md).

Our public preview channel also includes several updates:

- **Flexible billing mode is now the default**: When you create Subscriptions with [this public preview version](https://docs.stripe.com/changelog/basil/2025-08-27/billing-mode-default-flexible.md), the subscriptions  default to [flexible billing mode](https://docs.stripe.com/billing/subscriptions/billing-mode.md). Flexible billing mode changes how those Subscriptions behave at different points in their lifecycle, such as calculating prorations, handling trials, and managing usage-based billing.
- **Accounts v2 improvements**: You can now [deactivate configurations for v2 Accounts](https://docs.stripe.com/changelog/basil/2025-08-27/v2_accounts_configuration_deactivation.md), changing how your user is represented in Stripe. You can apply and remove configurations as you go.
- **Overcapture with payment line items**: You can now include [payment line items](https://docs.stripe.com/payments/payment-line-items.md), which help facilitate reconciliation and improve authorization rates for payment methods such as Klarna and PayPal, if your integration uses [overcapture](https://docs.stripe.com/payments/overcapture.md).

#### July 30, 2025

The July release of Basil introduces these features to our GA channel:

- **Personalized invoices**: You can now personalize the appearance of your [post-payment invoices](https://docs.stripe.com/receipts.md#paid-invoice-receipts) with [Invoice Rendering Templates](https://docs.stripe.com/changelog/basil/2025-07-30/checkout-payment-link-invoice-rendering-templates.md), for different customers, a useful feature for Checkout and Payment Links.
- **Ad hoc pricing for Payment Links**: You can now specify a Price while creating a Payment Link in just one API request.
- **Billing improvements**: Subscription schedules can now have [phases with mixed durations](https://docs.stripe.com/changelog/basil/2025-07-30/add-schedule-phase-duration.md). Subscriptions that use the [flexible billing mode](https://docs.stripe.com/billing/subscriptions/billing-mode.md) now support [thresholds](https://docs.stripe.com/changelog/basil/2025-07-30/billing-thresholds.md) for usage-based billing and [mixed intervals](https://docs.stripe.com/changelog/basil/2025-07-30/support-mixed-intervals.md) with different recurring prices.

Our public preview channel also includes several updates:

- **Faster onboarding for Accounts v2**: When using [Accounts v2](https://docs.stripe.com/connect/accounts-v2.md), you can now onboard users with the new [Account Links v2](https://docs.stripe.com/changelog/basil/2025-07-30/enable-v2-account-links-api-for-connect.md) API, which forwards the user to a Stripe-hosted onboarding experience.
- **New Connect embedded component**: The [Instant Payouts promotion](https://docs.stripe.com/changelog/basil/2025-07-30/instant-payouts-promotion-embedded-component.md) shows your connected accounts the available funds to pay out and a call-to-action to initiate a payout.
- **Smart Disputes**: The Disputes API now shows when [Smart Disputes](https://docs.stripe.com/changelog/basil/2025-07-30/adds-smart-disputes.md) can automatically manage disputes for you.
- **Payment line items support**: You can now add payment line items for any payment for [multicapture](https://docs.stripe.com/changelog/basil/2025-07-30/payment-line-items-multicapture.md) and [incremental authorization](https://docs.stripe.com/changelog/basil/2025-07-30/payment-line-items-increment-authorization.md).

#### June 30, 2025

This month’s release brings these new additions to our GA channel:

- **Support for crypto payments**: You can now [use crypto with the Payment Methods API](https://docs.stripe.com/changelog/basil/2025-06-30/crypto-payment-method.md), and customers who pay with crypto can [settle as fiat in your Stripe balance](https://docs.stripe.com/payments/stablecoin-payments.md).
- **New billing mode for subscriptions**: Opt in to a broad set of [more flexible subscription behaviors](https://docs.stripe.com/changelog/basil/2025-06-30/billing-mode.md), such as better proration calculation, metered pricing improvements, and improved trial support.
- **Flexible payout schedules**: You can now [customize payout schedules](https://docs.stripe.com/changelog/basil/2025-06-30/flexible-schedules-payouts.md) for Accounts to select multiple days in a week or month.

Our public preview channel also includes these new additions:

- **Saving Klarna payment methods**: By [saving these payment methods](https://docs.stripe.com/changelog/basil/2025-06-30/klarna-saved-payment-methods.md), you can charge your customer at a later date (either off-session or on-session).
- **Accounts v2 proof-of-address and capabilities**: You can now provide [proof-of-address documents](https://docs.stripe.com/changelog/basil/2025-06-30/accounts-proof-of-address.md) and better responses for [unsupported capabilities](https://docs.stripe.com/changelog/basil/2025-06-30/adds-unsupported-capability-status.md).

#### May 28, 2025

New features in our GA channel include:

- **Expanded payment method support**: We’ve added [new capabilities](https://docs.stripe.com/changelog/basil.md#2025-05-28-payment-method-enhancements) for Pix, Satispay, Naver Pay, WeChat Pay, and PayPal, and South Korean payment methods across several APIs.
- **Simulated S700 reader support**: You can now use the [Reader API](https://docs.stripe.com/api/terminal/readers.md?api-version=preview) with a [simulated S700 terminal](https://docs.stripe.com/changelog/basil/2025-05-28/simulated-s700-device-type.md).
- **New balance types**: [Balance Transactions](https://docs.stripe.com/api/balance_transactions.md) now [specify a balance type](https://docs.stripe.com/changelog/basil/2025-05-28/add-balance-type-to-balance-transactions.md) and provide balances for refund and dispute prefunding.
- **Partial payments on invoices**: You can now attach multiple Payment Intents to one Invoice, allowing for [partial and multiple payments](https://docs.stripe.com/changelog/basil/2025-05-28/partial-payments.md).

Our public preview channel includes several updates:

- **Flexible billing mode for Subscriptions**: You can migrate individual subscriptions to a [flexible mode](https://docs.stripe.com/changelog/basil/2025-05-28/migrate-subscription.md), which provides fine-tuned calculation and orchestration

#### April 30, 2025

We’ve introduced a number of new features in this latest version, as well as a new public preview channel with early access to new capabilities and upcoming features.

Key updates from our GA channel include:

- **Broader tax registration support**: Twelve new countries are now supported by the [Tax Registration API](https://docs.stripe.com/api/tax/registrations.md), enabling businesses to automatically collect tax in those regions.
- **Expanded payment method support**: We’ve added new capabilities for [Affirm](https://docs.stripe.com/payments/affirm.md), [Pix](https://docs.stripe.com/payments/pix.md), and [Billie](https://docs.stripe.com/payments/billie.md) across several APIs.
- **Test your event destinations**: We’ve introduced a new event type so you can [ping](https://docs.stripe.com/api/v2/core/events/ping.md) a webhook endpoint (or other destination type) to test whether it’s ready to receive events from Stripe.

We also have some exciting developments in our public preview channel:

- **Global Payouts is now available**: Users in the US and UK can send money directly to third parties with a new set of [money management APIs](https://docs.stripe.com/changelog/basil/2025-04-30/adds-support-for-global-payouts.md).
- **Third-party tax provider support**: We now support automatic tax calculation with several providers after you install a [third-party tax app](https://docs.stripe.com/tax/third-party-apps.md).
- **Retrieve and manage FX rates**: The new [FX Quote API](https://docs.stripe.com/changelog/basil/2025-04-30/fx-quote-api.md) retrieves our current FX rate and lets you extend that rate for up to a day.
- **Scripts support custom business logic**: You can [now provide scripts](https://docs.stripe.com/billing/scripts.md) to define your own logic for specific API objects and extend Stripe’s behavior.

#### March 31, 2025

This version introduces a significant number of breaking changes. Make sure to review the complete changelog below. Most notably:

- **Billing changes:** We removed or reorganized a number of capabilities, including legacy usage-based billing and a migration from the Upcoming Invoice API to the Create Preview API. Many of these breaking changes are preparing our APIs for future updates later this year in the Basil release.
- **Total counts no longer supported on lists:** You can [no longer expand](https://docs.stripe.com/changelog/basil/2025-03-31/deprecate-total-count-expansion.md) the `total_count` property on lists, because this is no longer a recommended integration pattern.
- **Checkout Session changes:** Checkout Sessions for subscriptions [now postpone creation of subscriptions](https://docs.stripe.com/changelog/basil/2025-03-31/checkout-legacy-subscription-upgrade.md) until after the user completes payment—this both improves latency on all Checkout Session API calls and fixes a common bug where customers couldn’t modify billing details after the first payment attempt.

We’ve also included some new features:

- **Payment method improvements**: Klarna can now be used on hosted invoice pages, and we’ve introduced support for Naver Pay, Billie, Satispay, and New Zealand’s BECS Direct Debit.
- **Build custom UIs for Checkout Sessions**: You can now specify a `ui_mode` of `custom` to [use Elements and Checkout Sessions](https://docs.stripe.com/payments/quickstart.md) to design your own checkout page.
- **Billing meter improvements**: We’ve introduced new webhook events for [billing meters](https://docs.stripe.com/changelog/basil/2025-03-31/billing-meter-webhooks.md) and [credits](https://docs.stripe.com/changelog/basil/2025-03-31/billing-credit-webhooks.md), and new aggregation formula (`last`) to use the final meter event in a time range as the total value for a bill.

To get started with these updates, review the changelog and [upgrade your API version](https://docs.stripe.com/upgrades.md).

# Basil
[Learn what's changing in Basil](https://docs.stripe.com/changelog/basil.md)
## 2025-08-27.basil

### Billing enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds a name field to the customer portal configuration object](https://docs.stripe.com/changelog/basil/2025-08-27/customer-portal-config-name.md) | Billing | Non-breaking | api |
| [Adds support for invoice items metadata and period in subscriptions and schedules](https://docs.stripe.com/changelog/basil/2025-08-27/add_invoice_items_metadata_and_period.md) | Billing | Non-breaking | api |
| [Adds support for third-party tax on flexible billing mode subscriptions](https://docs.stripe.com/changelog/basil/2025-08-27/3p-tax.md) | Billing | Non-breaking | api |

### Connect and payout enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds Payout Details embedded component to the Account Session API](https://docs.stripe.com/changelog/basil/2025-08-27/embedded-payout-details.md) | Connect | Non-breaking | api |
| [Public preview for Payout Details embedded component](https://docs.stripe.com/changelog/basil/2025-08-27/embedded-payout-details-public-preview.md) | Connect | Non-breaking | api |
| [Adds support for paying out to Financial Accounts v2](https://docs.stripe.com/changelog/basil/2025-08-27/add-payout-method-to-payouts.md) | Payouts | Non-breaking | api |

### Payment method enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds PayPay settings to the Account object](https://docs.stripe.com/changelog/basil/2025-08-27/add_paypay_payments_settings.md) | Connect, Payments | Non-breaking | api |
| [Adds a Charge transaction ID for several payment methods](https://docs.stripe.com/changelog/basil/2025-08-27/transaction-id.md) | Payments | Non-breaking | api |
| [Adds the number of installments for Alma payments to Charge objects](https://docs.stripe.com/changelog/basil/2025-08-27/alma-installments.md) | Payments | Non-breaking | api |
| [Adds support to include the IOF tax in the amount for Pix payments](https://docs.stripe.com/changelog/basil/2025-08-27/pix-payments-iof-tax.md) | Checkout, Payments | Non-breaking | api |
| [Adds excluded payment method types to the Payment Intents API](https://docs.stripe.com/changelog/basil/2025-08-27/cs_add_excluded_payment_method_types_pi.md) | Payments | Non-breaking | api |

### Terminal enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds support for simulating card payments on Terminal readers](https://docs.stripe.com/changelog/basil/2025-08-27/card-present-payment-method.md) | Terminal | Non-breaking | api |
| [Adds support for PayNow on Terminal](https://docs.stripe.com/changelog/basil/2025-08-27/terminal-paynow-api.md) | Terminal | Non-breaking | api |
| [Adds support for MXN currency in Terminal tipping configuration](https://docs.stripe.com/changelog/basil/2025-08-27/terminal-tipping-configuration-mxn.md) | Terminal | Non-breaking | api |
| [Makes CVC optional when presenting a payment method on a simulated reader](https://docs.stripe.com/changelog/basil/2025-08-27/make-cvc-optional.md) | Terminal | Non-breaking | api |

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds Android APK for Terminal to purpose of file uploads](https://docs.stripe.com/changelog/basil/2025-08-27/terminal-android-apk-file-purpose.md) | All products | Non-breaking | api |
| [Adds support for Dispute Preventions](https://docs.stripe.com/changelog/basil/2025-08-27/add-preventions-to-dispute.md) | Payments | Non-breaking | api |
| [Adds support for custom expiration dates to Issuing virtual cards](https://docs.stripe.com/changelog/basil/2025-08-27/issuing-custom-expiration-dates.md) | Issuing | Non-breaking | api |

## 2025-08-27.preview

### Billing enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Makes flexible billing mode the default for new subscriptions](https://docs.stripe.com/changelog/basil/2025-08-27/billing-mode-default-flexible.md) | Billing, Checkout | Breaking | api |
| [Removes iterations parameter for subscription schedules](https://docs.stripe.com/changelog/basil/2025-08-27/remove_schedule_phase_iterations.md) | Billing | Breaking | api |

### Connect enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Nests the Balance Settings request object under a new Payments parameter](https://docs.stripe.com/changelog/basil/2025-08-27/balance-settings-nested-in-payments-field.md) | Connect, Payouts | Breaking | api |
| [Adds support for deactivating configurations in Accounts v2](https://docs.stripe.com/changelog/basil/2025-08-27/v2_accounts_configuration_deactivation.md) | Connect | Non-breaking | api |

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds support for payment line items with overcapture](https://docs.stripe.com/changelog/basil/2025-08-27/payment-line-items-overcapture.md) | Payments | Non-breaking | api |
| [Adds a display name to the FinancialAccount object](https://docs.stripe.com/changelog/basil/2025-08-27/financial-account-display-name.md) | Treasury | Non-breaking | api |
| [Adds support for listing a payment method’s mandates](https://docs.stripe.com/changelog/basil/2025-08-27/mandates_listing_support.md) | Payments | Non-breaking | api |
| [Additional properties on PaymentRecord and PaymentAttemptRecord](https://docs.stripe.com/changelog/basil/2025-08-27/payment-records.md) | Payments | Non-breaking | api |
| [Adds support for admin menu passcodes on the Terminal Configuration object](https://docs.stripe.com/changelog/basil/2025-08-27/terminal-configurable-admin-menu-passcode.md) | Terminal | Non-breaking | api |
| [Add the payout_method field as a property on the Payout object](https://docs.stripe.com/changelog/basil/2025-08-27/payout-payout-method.md) | Payouts | Non-breaking | api |
| [Additional ID number types in Accounts v2](https://docs.stripe.com/changelog/basil/2025-08-27/accounts-v2-support-more-id-types.md) | Connect | Non-breaking | api |

## 2025-07-30.basil

### Billing enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds a duration parameter for schedule phases](https://docs.stripe.com/changelog/basil/2025-07-30/add-schedule-phase-duration.md) | Billing | Non-breaking | api |
| [Adds support for quantity adjustment to the Customer Portal Configuration API](https://docs.stripe.com/changelog/basil/2025-07-30/customer-portal-subscription-update-quantity-limits.md) | Billing | Non-breaking | api |
| [Adds helpers to cancel subscriptions for billing periods with mixed intervals](https://docs.stripe.com/changelog/basil/2025-07-30/cancel-at-enums.md) | Billing | Non-breaking | api |
| [Adds support for billing thresholds on flexible billing mode Subscriptions](https://docs.stripe.com/changelog/basil/2025-07-30/billing-thresholds.md) | Billing | Non-breaking | api |
| [Adds support for mixed intervals on the same subscription](https://docs.stripe.com/changelog/basil/2025-07-30/support-mixed-intervals.md) | Billing | Non-breaking | api |

### Checkout enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Enhances Checkout for app-to-web purchases](https://docs.stripe.com/changelog/basil/2025-07-30/checkout-origin-context.md) | Checkout | Non-breaking | api |
| [Adds support for disabling future usage of Pix in Checkout Sessions](https://docs.stripe.com/changelog/basil/2025-07-30/disable-future-usage-of-pix-in-checkout-sessions.md) | Checkout | Non-breaking | api |
| [Adds support for Invoice Rendering Templates on Checkout and Payment Links](https://docs.stripe.com/changelog/basil/2025-07-30/checkout-payment-link-invoice-rendering-templates.md) | Checkout, Paymentlinks | Non-breaking | api |
| [Adds support for the NZ BECS Direct Debit local payment method in Checkout and Payment Links](https://docs.stripe.com/changelog/basil/2025-07-30/nz-bank-account-checkout-payment-links.md) | Checkout, Paymentlinks, Payments | Non-breaking | api |

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds transaction ID to Charges for Cash App](https://docs.stripe.com/changelog/basil/2025-07-30/add-cashapp-transaction-id-to-charges.md) | Payments | Non-breaking | api |
| [Adds support for the America/Coyhaique time zone](https://docs.stripe.com/changelog/basil/2025-07-30/america_coyhaique_timezone.md) | All products | Non-breaking | api |
| [Adds a new value to payment review closed reasons](https://docs.stripe.com/changelog/basil/2025-07-30/add-new-enum-to-payment-review-close-reason.md) | Radar | Non-breaking | api |
| [Adds support for ad-hoc products and prices when creating Payment Links](https://docs.stripe.com/changelog/basil/2025-07-30/ad-hoc-prices-for-payment-links.md) | Paymentlinks | Non-breaking | api |
| [Adds support for new tipping currencies to the Terminal Configuration object](https://docs.stripe.com/changelog/basil/2025-07-30/add_terminal_tipping_currency_aed_bgn_huf_chf_ron.md) | Terminal | Non-breaking | api |
| [Adds Connect embedded component for Instant Payouts promotion](https://docs.stripe.com/changelog/basil/2025-07-30/instant-payouts-promotion-embedded-component-ga.md) | Connect | Non-breaking | api |

## 2025-07-30.preview

### Connect enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds Account Links v2 API support for connected accounts created using the Accounts v2 API](https://docs.stripe.com/changelog/basil/2025-07-30/enable-v2-account-links-api-for-connect.md) | Connect | Breaking | api |
| [Renames the parameter for custom settlement timing on the Balance Settings API](https://docs.stripe.com/changelog/basil/2025-07-30/balance-settings-delay-days-rename.md) | Connect, Payouts | Breaking | api |
| [Updates schedule customization for weekly and monthly payouts](https://docs.stripe.com/changelog/basil/2025-07-30/payout_schedule_customization_on_balance_settings.md) | Connect, Payouts | Breaking | api |
| [Adds Connect embedded component for Instant Payouts promotion](https://docs.stripe.com/changelog/basil/2025-07-30/instant-payouts-promotion-embedded-component.md) | Connect | Non-breaking | api |

### Enhanced support for payment line items

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds support for payment line items to incremental authorization](https://docs.stripe.com/changelog/basil/2025-07-30/payment-line-items-increment-authorization.md) | Payments | Non-breaking | api |
| [Adds support for payment line items to multicapture](https://docs.stripe.com/changelog/basil/2025-07-30/payment-line-items-multicapture.md) | Payments | Non-breaking | api |
| [Increases payment line items limit to 200](https://docs.stripe.com/changelog/basil/2025-07-30/increase-payment-line-items-limit-to-200.md) | Payments | Non-breaking | api |

### Enhancements for Radar and disputes

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds a new value to payment review closed reasons](https://docs.stripe.com/changelog/basil/2025-07-30/add-new-enum-value-to-review-close-reasons.md) | Radar | Breaking | api |
| [Adds Smart Disputes to the Disputes API](https://docs.stripe.com/changelog/basil/2025-07-30/adds-smart-disputes.md) | Payments | Non-breaking | api |

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds a new event type for Payout Method updates](https://docs.stripe.com/changelog/basil/2025-07-30/payout-method-updated-webhook-event.md) | Payouts | Non-breaking | api |
| [Adds validation for active financial addresses to Outbound Payments and Transfers](https://docs.stripe.com/changelog/basil/2025-07-30/add-financial-address-requirement.md) | Treasury | Non-breaking | api |
| [Adds support for accepting Apple’s Tap to Pay on iPhone Terms and Conditions on the web](https://docs.stripe.com/changelog/basil/2025-07-30/terminal-onboarding-links.md) | Terminal | Non-breaking | api |
| [Adds UPI support to the Subscriptions and Invoices APIs](https://docs.stripe.com/changelog/basil/2025-07-30/cs-upi-pmo-subscription-support.md) | Billing, Invoicing | Non-breaking | api |

## 2025-06-30.basil

### Connect enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Verification Sessions can now collect verification information for a related Person](https://docs.stripe.com/changelog/basil/2025-06-30/identity-related-person.md) | Connect, Identity | Non-breaking | api |
| [Adds the ability to provide proof-of-address documents for connected accounts](https://docs.stripe.com/changelog/basil/2025-06-30/accounts-proof-of-address.md) | Connect, Issuing, Treasury | Non-breaking | api |
| [Adds more flexible schedules for monthly and weekly payouts](https://docs.stripe.com/changelog/basil/2025-06-30/flexible-schedules-payouts.md) | Connect, Payouts | Non-breaking | api |

### Payment method enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds new plan types for Japan installments](https://docs.stripe.com/changelog/basil/2025-06-30/add_jp_installments_plan_types.md) | Payments | Non-breaking | api |
| [Adds support for saving Klarna payment methods](https://docs.stripe.com/changelog/basil/2025-06-30/klarna-saved-payment-methods.md) | Billing, Payments | Non-breaking | api |
| [Adds BUUT as a supported bank when using iDEAL](https://docs.stripe.com/changelog/basil/2025-06-30/ideal-buut-support.md) | Payments | Non-breaking | api |
| [Adds support for crypto payment method](https://docs.stripe.com/changelog/basil/2025-06-30/crypto-payment-method.md) | Crypto | Non-breaking | api |

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds optional filter by status when listing Financial Accounts](https://docs.stripe.com/changelog/basil/2025-06-30/financial-accounts-status-filter.md) | Treasury | Non-breaking | api |
| [Adds support for collecting card details and confirming Payment Intents to server-driven Terminal integrations](https://docs.stripe.com/changelog/basil/2025-06-30/terminal-server-support-cards-payments.md) | Terminal | Non-breaking | api |
| [Adds Visa compliance disputes](https://docs.stripe.com/changelog/basil/2025-06-30/visa-compliance-disputes.md) | Payments | Non-breaking | api |
| [Adds billing mode for more flexible subscriptions behavior](https://docs.stripe.com/changelog/basil/2025-06-30/billing-mode.md) | Billing | Non-breaking | api |

## 2025-06-30.preview

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Consolidates billing mode configuration across Billing products](https://docs.stripe.com/changelog/basil/2025-06-30/billing-mode-hash.md) | Billing | Breaking | api |
| [Adds submission method to dispute evidence details](https://docs.stripe.com/changelog/basil/2025-06-30/add-submission-method-to-disputes-evidence-details.md) | Payments | Non-breaking | api |
| [Adds support for saving Klarna payment methods](https://docs.stripe.com/changelog/basil/2025-06-30/klarna_saved_payment_methods_preview.md) | Billing, Payments | Non-breaking | api |
| [Adds the ability to provide proof-of-address documents for connected accounts in v2 APIs](https://docs.stripe.com/changelog/basil/2025-06-30/accounts-api-v2-proof-of-address.md) | Connect, Issuing, Treasury | Non-breaking | api |
| [Adds error types for unsupported countries or entities when requesting capabilities for Accounts v2](https://docs.stripe.com/changelog/basil/2025-06-30/adds-unsupported-capability-status.md) | Connect | Non-breaking | api |
| [Adds new status and consolidates error codes for money management APIs](https://docs.stripe.com/changelog/basil/2025-06-30/enhance-money-management-apis.md) | Payouts | Non-breaking | api |

## 2025-05-28.basil

### Enhancements for Balances and Balance Transactions

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds balance types to the Balance Transactions API](https://docs.stripe.com/changelog/basil/2025-05-28/add-balance-type-to-balance-transactions.md) | Issuing, Payments, Payouts, Treasury | Non-breaking | api |
| [Adds refund and dispute prefunding balances to the Balance API](https://docs.stripe.com/changelog/basil/2025-05-28/add-refund-and-dispute-prefunding-to-balances.md) | Payments | Non-breaking | api |

### Payment method enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds South Korean payment methods to the Payment Method Configurations API](https://docs.stripe.com/changelog/basil/2025-05-28/korea-payment-method-configuration.md) | Connect | Non-breaking | api |
| [Adds account capability for the Pix payment method for US-based sellers](https://docs.stripe.com/changelog/basil/2025-05-28/adds-pix-capability-for-us-sellers.md) | Payments | Non-breaking | api |
| [Adds option to Checkout Sessions to let customers remove saved payment methods](https://docs.stripe.com/changelog/basil/2025-05-28/checkout-payment-method-remove.md) | Checkout | Non-breaking | api |
| [Adds capture method option to Satispay payments](https://docs.stripe.com/changelog/basil/2025-05-28/satispay-capture-method-option.md) | Payments | Non-breaking | api |
| [Adds support for setting up future usage of Naver Pay in Checkout Sessions](https://docs.stripe.com/changelog/basil/2025-05-28/naver-pay-update.md) | Payments | Non-breaking | api |
| [Adds support for WeChat Pay for Setup Intents](https://docs.stripe.com/changelog/basil/2025-05-28/setup-intents-wechat-pay.md) | Payments | Non-breaking | api |
| [Adds network decline codes for PayPal refunds](https://docs.stripe.com/changelog/basil/2025-05-28/paypal_refund_network_decline_code.md) | Payments | Non-breaking | api |

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds simulated S700 device type to Reader API](https://docs.stripe.com/changelog/basil/2025-05-28/simulated-s700-device-type.md) | Terminal | Non-breaking | api |
| [Reintroduces billing thresholds](https://docs.stripe.com/changelog/basil/2025-05-28/reintroduce-billing-thresholds.md) | Billing, Invoicing | Non-breaking | api |
| [Extracts sex and place of birth from government-issued ID documents](https://docs.stripe.com/changelog/basil/2025-05-28/extract-sex-and-place-of-birth.md) | Identity | Non-breaking | api |
| [Adds metadata field on Tax Calculation line items](https://docs.stripe.com/changelog/basil/2025-05-28/add-metadata-on-tax-calculation-line-item.md) | Tax | Non-breaking | api |
| [Adds two new Connect embedded components for Disputes](https://docs.stripe.com/changelog/basil/2025-05-28/disputes-embedded-components.md) | Connect | Non-breaking | api |
| [Adds forms to Terminal readers to collect user information](https://docs.stripe.com/changelog/basil/2025-05-28/collect-inputs.md) | Terminal | Non-breaking | api |
| [Adds support for partial payments on invoices](https://docs.stripe.com/changelog/basil/2025-05-28/partial-payments.md) | Billing, Invoicing | Non-breaking | api |

## 2025-05-28.preview

### Billing enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds more flexibility for how you manage subscription end-of-period cancellations](https://docs.stripe.com/changelog/basil/2025-05-28/cancel-at-enums.md) | Billing | Non-breaking | api |
| [Adds the ability to migrate subscriptions to flexible billing mode](https://docs.stripe.com/changelog/basil/2025-05-28/migrate-subscription.md) | Billing | Non-breaking | api |

### Payments enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Replaces tax association status fields](https://docs.stripe.com/changelog/basil/2025-05-28/flatten-tax-association.md) | Payments, Tax | Breaking | api |
| [Renames Payment Intent field for linking tax calculation](https://docs.stripe.com/changelog/basil/2025-05-28/rename-async-workflows.md) | Payments, Tax | Breaking | api |

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds support for WeChat Pay and Affirm on Terminal](https://docs.stripe.com/changelog/basil/2025-05-28/terminal-wechat-pay-and-affirm.md) | Terminal | Non-breaking | api |
| [Updated validation errors for redaction jobs to specify affected objects](https://docs.stripe.com/changelog/basil/2025-05-28/redaction-jobs-validation-error-erroring-object.md) | All products | Non-breaking | api |

## 2025-04-30.basil

### Events enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds context field to event payload](https://docs.stripe.com/changelog/basil/2025-04-30/additional-context-organization-events.md) | All products | Non-breaking | api |
| [Adds a new ping event type for testing an event destination](https://docs.stripe.com/changelog/basil/2025-04-30/cs_document_event_destination_ping_event.md) | All products | Non-breaking | api |

### New country support for Tax Registration

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds support for tax ID types in ten new countries](https://docs.stripe.com/changelog/basil/2025-04-30/add-tax-ids.md) | Tax | Non-breaking | api |
| [Tax Registration API now supports twelve new countries](https://docs.stripe.com/changelog/basil/2025-04-30/additional-tax-registration-countries.md) | Tax | Non-breaking | api |

### Payment method enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds Affirm as a supported payment method for one-time invoices and subscriptions](https://docs.stripe.com/changelog/basil/2025-04-30/affirm-send-invoice.md) | Billing | Non-breaking | api |
| [Adds tax ID to Payment Method billing details](https://docs.stripe.com/changelog/basil/2025-04-30/add-tax-id-to-billing-details.md) | Payments | Non-breaking | api |
| [Adds Pix to payment method configurations](https://docs.stripe.com/changelog/basil/2025-04-30/add_pix_to_payment_method_configuration.md) | Payments | Non-breaking | api |
| [Adds capture method option to Billie payments](https://docs.stripe.com/changelog/basil/2025-04-30/billie-capture-method-option.md) | Payments | Non-breaking | api |

### Regulatory enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds a demographic information hash to the Persons API](https://docs.stripe.com/changelog/basil/2025-04-30/add-us-cfpb-data-to-person.md) | Connect, Issuing | Non-breaking | api |
| [Adds a minority-owned business designation field to the business profile hash](https://docs.stripe.com/changelog/basil/2025-04-30/add-minority-owned-business-designation-to-business-profile.md) | Connect, Issuing | Non-breaking | api |

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds a field explaining why refunds are pending](https://docs.stripe.com/changelog/basil/2025-04-30/refund-pending-reason.md) | Payments | Non-breaking | api |
| [Adds registration date to the Accounts API](https://docs.stripe.com/changelog/basil/2025-04-30/us_cfpb.md) | Capital, Issuing | Non-breaking | api |
| [Adds wallet options to Checkout Sessions](https://docs.stripe.com/changelog/basil/2025-04-30/checkout-link-wallet-options.md) | Checkout | Non-breaking | api |
| [Adds support for card installments on Confirmation Token](https://docs.stripe.com/changelog/basil/2025-04-30/ct-pmo-card-installments.md) | Elements, Payments | Non-breaking | api |

## 2025-04-30.preview

### Updates to Accounts v2

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Payouts are now a capability](https://docs.stripe.com/changelog/basil/2025-04-30/payouts-are-now-a-capability.md) | Connect, Tax | Breaking | api |
| [Adds support for third-party tax providers in Accounts v2](https://docs.stripe.com/changelog/basil/2025-04-30/accounts-v2-3p-api-ref.md) | All products | Non-breaking | api |
| [Adds new event types for Accounts v2](https://docs.stripe.com/changelog/basil/2025-04-30/new-accounts-v2-events.md) | Connect, Payouts | Non-breaking | api |
| [Updated address validations for Tax](https://docs.stripe.com/changelog/basil/2025-04-30/updated-address-validations-for-tax.md) | Connect, Tax | Non-breaking | api |

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds provider to automatic tax](https://docs.stripe.com/changelog/basil/2025-04-30/taxprovider.md) | Billing, Checkout | Non-breaking | api |
| [Adds the FX Quote API to provide extended exchange rate quotes](https://docs.stripe.com/changelog/basil/2025-04-30/fx-quote-api.md) | Payments | Non-breaking | api |
| [Adds support for script coupons](https://docs.stripe.com/changelog/basil/2025-04-30/script-coupons.md) | Billing | Non-breaking | api |
| [Adds support for Global Payouts](https://docs.stripe.com/changelog/basil/2025-04-30/adds-support-for-global-payouts.md) | Payouts | Non-breaking | api |
| [Adds support for US sellers to accept cross-border Pix payments](https://docs.stripe.com/changelog/basil/2025-04-30/pix_cross_border_in_public_preview.md) | Payments | Non-breaking | api |
| [Adds support for payment line items](https://docs.stripe.com/changelog/basil/2025-04-30/payment-line-items.md) | Payments | Non-breaking | api |
| [Adds billing mode to control how prorations and invoices for subscriptions are calculated and orchestrated](https://docs.stripe.com/changelog/basil/2025-04-30/subscriptions-billing-mode.md) | Billing, Invoicing | Non-breaking | api |

## 2025-03-31.basil

### Billing enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds subscription item-level billing periods and removes subscription-level periods](https://docs.stripe.com/changelog/basil/2025-03-31/deprecate-subscription-current-period-start-and-end.md) | Billing | Breaking | api |
| [Invoicing resources now specify how they were generated](https://docs.stripe.com/changelog/basil/2025-03-31/adds-new-parent-field-to-invoicing-objects.md) | Billing, Invoicing | Breaking | api |
| [Adds support for last aggregation formula on meters](https://docs.stripe.com/changelog/basil/2025-03-31/meters-last-agg-formula.md) | Billing | Non-breaking | api |
| [Adds new webhook event types for Billing Meters](https://docs.stripe.com/changelog/basil/2025-03-31/billing-meter-webhooks.md) | Billing | Non-breaking | api |
| [Adds new webhook event types for billing credits](https://docs.stripe.com/changelog/basil/2025-03-31/billing-credit-webhooks.md) | Billing | Non-breaking | api |

### Checkout enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Checkout Session removes shipping details](https://docs.stripe.com/changelog/basil/2025-03-31/checkout-session-remove-shipping-details.md) | Checkout | Breaking | api |
| [Checkout Sessions have lower latency and new update semantics](https://docs.stripe.com/changelog/basil/2025-03-31/checkout-legacy-subscription-upgrade.md) | Checkout | Breaking | api |
| [Checkout Session allows shipping option updates](https://docs.stripe.com/changelog/basil/2025-03-31/checkout-session-shipping-options-update-param.md) | Checkout | Non-breaking | api |
| [Adds permissions parameter to Checkout Sessions](https://docs.stripe.com/changelog/basil/2025-03-31/cs_add_checkout_session_permissions.md) | Checkout | Non-breaking | api |
| [Adds optional items to Checkout Sessions and Payment Links](https://docs.stripe.com/changelog/basil/2025-03-31/checkout_optional_items.md) | Checkout, Paymentlinks | Non-breaking | api |

### Coupons enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Removes support for discount coupons that don’t have a specified end time](https://docs.stripe.com/changelog/basil/2025-03-31/restrict-coupon-duration.md) | Billing | Breaking | api |
| [Removes coupon and promotion code parameters with stackable discounts](https://docs.stripe.com/changelog/basil/2025-03-31/deprecate-singular-coupon-promotion-code.md) | Billing | Breaking | api |

### Deprecations to billing features

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Replaces Upcoming Invoice API methods with the Create Preview Invoice API](https://docs.stripe.com/changelog/basil/2025-03-31/invoice-preview-api-deprecations.md) | Billing, Invoicing | Breaking | api |
| [Removes legacy usage-based billing](https://docs.stripe.com/changelog/basil/2025-03-31/deprecate-legacy-usage-based-billing.md) | Billing, Invoicing | Breaking | api |

### Elements with Checkout Session

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds custom UI mode to Checkout Sessions](https://docs.stripe.com/changelog/basil/2025-03-31/add-checkout-session-custom-ui-mode.md) | Checkout | Non-breaking | api |
| [Adds the initCheckout method](https://docs.stripe.com/changelog/basil/2025-03-31/add-init-checkout.md) | Checkout, Elements | Non-breaking | stripejs |

### Increase Invoice flexibility

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Replaces top-level price fields with improved price modeling on Invoice Items and Invoice Line Items](https://docs.stripe.com/changelog/basil/2025-03-31/invoice-pricing-configurations.md) | Billing, Invoicing | Breaking | api |
| [Replaces top-level tax-related properties with improved tax modeling on Invoices, Invoice Line Items, and Credit Note Line Items](https://docs.stripe.com/changelog/basil/2025-03-31/invoice-tax-configurations.md) | Billing, Invoicing | Breaking | api |
| [Adds support for multiple (partial) payments on invoices](https://docs.stripe.com/changelog/basil/2025-03-31/add-support-for-multiple-partial-payments-on-invoices.md) | Billing, Invoicing, Payments | Breaking | api |
| [Adds jurisdiction level and taxability reason to manual tax amounts on invoices](https://docs.stripe.com/changelog/basil/2025-03-31/invoice-manual-tax-amount-fields.md) | Invoicing | Non-breaking | api |

### Issuing enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Adds reason code for Issuing authorizations created while Stripe is unavailable](https://docs.stripe.com/changelog/basil/2025-03-31/new-network-fallback-issuing-authorization-reason-code.md) | Issuing | Breaking | api |
| [HTTP Accept headers for webhooks now specify JSON during Issuing authorizations](https://docs.stripe.com/changelog/basil/2025-03-31/issuing-json-webhook.md) | Issuing | Breaking | api |
| [Adds expired status for Issuing Authorizations](https://docs.stripe.com/changelog/basil/2025-03-31/issuing-authorizations-expired.md) | Issuing | Breaking | api |

### Payment enhancements

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Updates the Vault and Forward API to return a 402 status code for upstream request timeouts](https://docs.stripe.com/changelog/basil/2025-03-31/vault-forward-api-returns-402.md) | Payments | Breaking | api |
| [Removes manual capture method for Interac cards](https://docs.stripe.com/changelog/basil/2025-03-31/deprecate-interac-present-manual-capture-method.md) | Payments, Terminal | Breaking | api |
| [Payment Methods won’t allow modifying fields for Naver Pay after the object is first created](https://docs.stripe.com/changelog/basil/2025-03-31/naver-pay-payment-method.md) | Payments | Breaking | api |
| [Partially capturing or canceling payments no longer creates a Refund](https://docs.stripe.com/changelog/basil/2025-03-31/remove-refund-from-partial-capture-and-payment-cancellation-flow.md) | Payments | Breaking | api |
| [Adds support for Klarna in the hosted invoice page](https://docs.stripe.com/changelog/basil/2025-03-31/klarna-send-invoice.md) | Billing | Non-breaking | api |
| [Adds ability to configure saved payment methods for one-time payments on the hosted invoice page](https://docs.stripe.com/changelog/basil/2025-03-31/hosted-payment-method-save.md) | Connect, Invoicing | Non-breaking | api |
| [Adds support for saving and reusing Naver Pay payment methods](https://docs.stripe.com/changelog/basil/2025-03-31/naver-pay-recurring.md) | Billing, Checkout, Elements, Paymentlinks, Payments | Non-breaking | api |
| [Adds support for the Billie local payment method](https://docs.stripe.com/changelog/basil/2025-03-31/add-billie.md) | Checkout, Connect, Elements, Paymentlinks, Payments, Sigma | Non-breaking | api |
| [Adds support for the Satispay local payment method](https://docs.stripe.com/changelog/basil/2025-03-31/satispay-lpm.md) | Checkout, Connect, Elements, Paymentlinks, Payments, Sigma | Non-breaking | api |
| [Makes the client parameter optional for WeChat Pay until confirmation](https://docs.stripe.com/changelog/basil/2025-03-31/lient-param-optional-wechatpay-before-confirmation.md) | Invoicing | Non-breaking | api |
| [Adds support for the New Zealand BECS Direct Debit local payment method](https://docs.stripe.com/changelog/basil/2025-03-31/nz-bank-account.md) | Billing, Checkout, Connect, Elements, Invoicing, Paymentlinks, Payments | Non-breaking | api |

### Additional updates

| Title | Affected Products | Breaking change? | Category |
| --- | --- | --- | --- |
| [Removes total count expansion for list API methods](https://docs.stripe.com/changelog/basil/2025-03-31/deprecate-total-count-expansion.md) | All products | Breaking | api |
| [Adds new error codes for required verifications](https://docs.stripe.com/changelog/basil/2025-03-31/adds-requirement-error-codes.md) | Connect | Breaking | api |
| [Updates the default layout for Payment Element](https://docs.stripe.com/changelog/basil/2025-03-31/default-layout-of-payment-element.md) | Elements | Breaking | stripejs |
| [Changes the political exposure property of the Person object from a string to an enum](https://docs.stripe.com/changelog/basil/2025-03-31/political-exposure-persons-api.md) | Connect | Breaking | api |
| [Adds default value to custom fields on Payment Links](https://docs.stripe.com/changelog/basil/2025-03-31/default-value-payment-links-custom-fields.md) | Paymentlinks | Non-breaking | api |
| [Expanded availability of Account KYC data](https://docs.stripe.com/changelog/basil/2025-03-31/availability_of_additional_kyc_data.md) | Connect | Non-breaking | api |
| [Adds new error code for failures with the Setup Intents API using mobile wallets](https://docs.stripe.com/changelog/basil/2025-03-31/terminal-mobile-wallets-setup-intents-error-code.md) | Payments, Terminal | Non-breaking | api |
| [Adds presentment details for Adaptive Pricing](https://docs.stripe.com/changelog/basil/2025-03-31/add_presentment_details.md) | Checkout | Non-breaking | api |
| [Adds BalanceTransaction types related to pay with Stripe balance](https://docs.stripe.com/changelog/basil/2025-03-31/add_pay_with_stripe_balance_bt_types.md) | Connect, Payments | Non-breaking | api |
| [Introduces new customer balance transaction types](https://docs.stripe.com/changelog/basil/2025-03-31/new-customer-transaction-types.md) | Billing | Non-breaking | api |
| [Removes support for the page parameter](https://docs.stripe.com/changelog/basil/2025-03-31/remove-page-event-destinations.md) | All products | Non-breaking | api |
| [Adds ability to configure WiFi for Terminal readers](https://docs.stripe.com/changelog/basil/2025-03-31/terminal-wifi-configuration.md) | Terminal | Non-breaking | api |
