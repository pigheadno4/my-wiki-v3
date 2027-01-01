---
title: "November 2026 Connect cost passthrough"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/cost-passthrough"
raw_files:
  - "stripe-connect-smart-disputes-fee-passthrough-2026-11-07.md"
  - "stripe-connect-cost-passthrough-2026-11-07.md"
tags: [stripe, connect, pricing, fees, passthrough]
---

## November 2026 Connect cost passthrough

The November 7, 2026 [[stripe|Stripe]] guide describes cost passthrough for buy-rate Connect platforms. A supported Stripe fee must be attributable to the connected account and billed to the platform. The guide covers direct and destination charges and explicitly excludes separate charges and transfers (raw lines 9–22).

- [[source-stripe-api-v2-core-accounts#November 2026 Connect SaaS platform payment and billing paths]] — SaaS platform payment configuration, pricing, costs and billing paths.

### Network costs and other fees

Network passthrough requires IC+ pricing and account-team enablement. Configure it per connected account. Passthrough for other costs is private preview in the capture and requires both accounts to be located in Canada, the UK, the US or the eurozone. They can be in different eligible regions. The supported-cost table covers payment, dispute, money movement, Issuing, payment intelligence and Connections fees (raw lines 9–62).

The platform pricing tool can set eligible other fees at Stripe's rate or set a custom fee. The documented caps are USD 50 for fixed fees and 5% of the transaction amount for variable fees, except Smart Dispute fees at 75%. Rules can take effect immediately or later and can vary by connected-account country or account. Stripe directs the platform to notify connected accounts about the fees (raw lines 56–70).

- [[source-stripe-connect-platform-pricing-tools-pricing-schemes#November 2026 Connect platform pricing schemes]] — Connect Platform Pricing Tool scheme setup and conditions.

- [[source-stripe-connect-platform-pricing-tools-testing#November 2026 testing Connect platform pricing schemes]] — Sandbox testing of Connect dynamic pricing schemes and scoped test behavior.

### Collection, reporting and negative balances

Immediate collection is the documented default. Stripe batches by fee type and collects from the connected balance within hours after charging the platform. End-of-window collection uses bank debit or invoice. The settings apply to both payment application fees and passthrough fees. Stripe automatically applies at-cost FX when the accounts have no common supported currency, debiting in an account-supported currency and crediting in a platform-supported currency (raw lines 72–85).

For the platform, Connect Margin reports fees in `fee_monetization` regardless of collection timing. For connected accounts, the Fees API links the itemized passthrough to the originating fee. If Stripe is responsible for negative balances, the guide says passthrough can still be collected against a negative balance and payouts pause until the balance is positive. If the platform bears liability, Stripe debits its reserve and repays it as the connected balance recovers. The early access form requests access and gives no admission or observed fee-collection result (raw lines 87–121).

#### November 2026 Connect Smart Disputes fee passthrough

The November 7, 2026 Smart Disputes task describes passthrough or markup when the platform enables Smart Disputes for connected accounts, pays the Smart Disputes fee, uses direct or destination charges, and both platform and connected accounts are in a region allowing account debits. The guide excludes separate charges and transfers and does not enumerate eligible regions. For direct charges, `application_unified_accounts_beta` puts dispute fees on the connected account. This guide directs platforms to Stripe Sales about changing that payer configuration. [Smart Disputes raw lines 5–22.](../../raw/stripe-connect-smart-disputes-fee-passthrough-2026-11-07.md#L5-L22)

Set the default for eligible accounts in the Smart Disputes tab of the Platform Pricing Tool or customize an individual account in its Monetization settings. Set a sell rate, pass fees through or leave them unpassed. A percentage rate is capped at 75% of the dispute transaction amount. When a connected balance is negative, the guide says collection can continue if Stripe holds negative-balance liability. If the platform is liable, Stripe draws on the platform reserve. This is the Smart Disputes-specific fee flow. See [[source-stripe-smart-disputes#Pricing and Outcome|Smart Disputes pricing and outcomes]] for the general product scope. [Smart Disputes raw lines 24–43.](../../raw/stripe-connect-smart-disputes-fee-passthrough-2026-11-07.md#L24-L43)

The guide tests with an eligible dispute fixture, fetches and updates the dispute using `2025-11-17.preview`, and sends `intended_submission_method=smart_disputes` with `winning_evidence`. Direct charge and dispute calls carry the connected account in `Stripe-Account`. The destination fixture sets `transfer_data[destination]` on charge creation and runs the dispute calls in the platform context. In the test, the guide says the dispute changes to won and a further fetch might be needed to see the updated status. The guide describes a platform invoice within 24 hours and connected-account passthrough within an additional six hours. The capture gives no observed debit outcome or general operational SLA. [Smart Disputes raw lines 45–121.](../../raw/stripe-connect-smart-disputes-fee-passthrough-2026-11-07.md#L45-L121)

## Related Pages

- [[source-stripe-connect-charges#Direct and indirect charges]] — Charge type and platform versus connected-account fee scope.
- [[source-stripe-connect-account-balances#Platform reserves and collection]] — Connected-account deficits and platform reserve behavior.
- [[source-stripe-api-application-fees]] — Separate Application Fees operations.

## Raw Sources

- [[raw/stripe-connect-cost-passthrough-2026-11-07|Connect cost passthrough, captured 2026-11-07]]
- [[raw/stripe-connect-smart-disputes-fee-passthrough-2026-11-07|November 7, 2026 Connect Smart Disputes fee passthrough task]]
