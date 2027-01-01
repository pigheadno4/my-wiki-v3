---
title: "Connect SaaS Application Fees"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/saas/tasks/app-fees"
raw_files:
  - "stripe-connect-saas-tasks-app-fees-2026-12-29.md"
  - "stripe-connect-saas-tasks-app-fees-2026-11-07.md"
tags: [stripe, connect, application-fees, gross-settlement, private-preview]
---

## December 29, 2026 · Collect application fees

Stripe deducts a SaaS platform’s application fees before funds settle in the connected account by default. The gross settlement private preview lets the platform configure individual connected accounts to receive the full transaction amount, with fees collected later at the risk of nonpayment.

- Only platforms responsible for paying Stripe fees can use the Dashboard Platform Pricing Tool. A fee set on a `PaymentIntent` overrides its rules. Set `application_fee_amount` above zero and below the charge amount. Stripe caps collection at the captured amount. Platforms outside Brazil cannot collect application fees through Stripe from Brazilian connected accounts.
- Gross settlement requires both parties to be in the US or Canada, an Accounts v2 connected account with merchant and customer configurations, and at least one of application fees, network cost passthrough fees or Stripe passthrough fees. Stripe aggregates fees by UTC calendar month and sends an invoice if no bank account is available or a debit fails.

On November 7, 2026, the FeeConfigScheme links had no version query and the Accounts v2 example used `2026-10-28.preview` (lines 67, 82, 104). On December 29, 2026, both links specify `api-version=preview` and the example uses `2026-12-16.preview` (lines 67, 82, 104). The example account and payment method identifiers also changed (both captures, lines 91, 109). Neither the revised pricing wording nor the example edits change the documented fee limits, gross settlement eligibility or start-time rules (both captures, lines 11–22, 45–51, 78–86).

Evidence — [[raw/stripe-connect-saas-tasks-app-fees-2026-12-29|Collect application fees, December 29]] · December 29, 2026, lines 9–31 for pricing and direct-charge reporting, 33–55 for settlement and eligibility, 65–118 for setup and timing, and 124–136 for billing and reconciliation.

Related — [[stripe]] · [[stripe-connect-payments]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect SaaS application fees

The November 7, 2026 [[stripe|Stripe]] SaaS task describes per-transaction application fees. It scopes the Dashboard Platform Pricing Tool to platforms responsible for paying Stripe fees and says an application fee set directly on a PaymentIntent overrides that tool’s pricing logic. `application_fee_amount` must be positive and below the charge amount. The fee collected is capped at the captured amount. Stripe charges no additional fee on the application fee itself. A platform outside Brazil cannot use Stripe to collect application fees from Brazilian connected accounts. [Raw lines 5–23.](../../raw/stripe-connect-saas-tasks-app-fees-2026-11-07.md#L5-L23)

### Direct-charge timing and reporting

The charge’s BalanceTransaction breaks out Stripe and application fees, and `ApplicationFee.amount` is available for reporting. For direct charges, the ApplicationFee object is created asynchronously by default. Expanding `application_fee` on charge creation creates it synchronously and adds request latency. Listen for `application_fee.created` for asynchronously created objects. [Raw lines 25–31.](../../raw/stripe-connect-saas-tasks-app-fees-2026-11-07.md#L25-L31)

### Net settlement and gross settlement preview

Net settlement is the default and deducts application fees before the proceeds settle in the connected balance. In the per-connected-account gross-settlement private preview, Stripe settles the full transaction to the connected account and records platform fees as they accrue for later invoicing or external-account debit. That creates a risk of nonpayment. Both platform and connected account must be in the US or Canada. The platform must charge at least one of application fees, network cost passthrough fees or Stripe passthrough fees. The connected account needs Accounts v2 with both Merchant and Customer configurations. A preview access request does not establish admission. [Raw lines 33–63.](../../raw/stripe-connect-saas-tasks-app-fees-2026-11-07.md#L33-L63)

- **Dashboard.** Set fee collection to End of billing window, choose bank debit or invoice and schedule the change at least one day ahead. The change takes effect at midnight UTC on the selected date. If no bank account is available or the debit fails, Stripe sends an invoice to the billing email. A successful debit instead triggers a receipt after settlement. [Raw lines 65–78.](../../raw/stripe-connect-saas-tasks-app-fees-2026-11-07.md#L65-L78)
- **API.** Create a FeeConfigScheme with `collection_timing=end_of_billing_window`. `starts_at` must be exactly midnight UTC on a future date, except when first enabling end-of-window collection for an account without network cost passthrough enabled. For automatic debit, use a US ACH or Canadian ACSS PaymentMethod in `configuration.merchant.gross_settlement.payment_method`. The Account request illustrates `2026-10-28.preview`. The aggregation window follows UTC calendar months regardless of start date. [Raw lines 80–118.](../../raw/stripe-connect-saas-tasks-app-fees-2026-11-07.md#L80-L118)

### Gross-settlement reconciliation

Stripe automatically creates a month-end invoice to charge the connected account’s payment method for accrued platform fees. The guide routes cross-model platform fee reporting to the Connect margin report and platform balance activity to the itemized balance-change report. Gross-settled Application Fees become visible when ledgered and gain the invoice ID when the invoice is generated at the end of the billing window. The capture does not show a completed settlement, collection or reconciliation. [Raw lines 124–136.](../../raw/stripe-connect-saas-tasks-app-fees-2026-11-07.md#L124-L136)

## Related Pages

- [[source-stripe-connect-accounts-v2-connected-account-configuration#Fees and losses|Accounts v2 fee responsibility and losses]]
- [[source-stripe-connect-network-cost-passthrough-platforms#Report and reconcile network costs|Network cost passthrough reporting and reconciliation]]
- [[source-stripe-connect-saas-tasks-accept-payment#November 2026 acceptance of direct charges in Connect SaaS|Direct shopper Checkout for SaaS]]

## Raw Sources

- [[raw/stripe-connect-saas-tasks-app-fees-2026-12-29|December 29, 2026 · Collect application fees]]

- [[raw/stripe-connect-saas-tasks-app-fees-2026-11-07|November 7, 2026 Connect SaaS application fees and gross settlement capture]]
