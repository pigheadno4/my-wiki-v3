---
title: "November 2026 Connect cost passthrough"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/cost-passthrough"
raw_files:
  - "stripe-connect-cost-passthrough-2026-11-07.md"
tags: [stripe, connect, pricing, fees, passthrough]
---

## November 2026 Connect cost passthrough

The November 7, 2026 [[stripe|Stripe]] guide describes cost passthrough for buy-rate Connect platforms. A supported Stripe fee must be attributable to the connected account and billed to the platform. The guide covers direct and destination charges and explicitly excludes separate charges and transfers (raw lines 9–22).

### Network costs and other fees

Network passthrough requires IC+ pricing and account-team enablement. Configure it per connected account. Passthrough for other costs is private preview in the capture and requires both accounts to be located in Canada, the UK, the US or the eurozone. They can be in different eligible regions. The supported-cost table covers payment, dispute, money movement, Issuing, payment intelligence and Connections fees (raw lines 9–62).

The platform pricing tool can set eligible other fees at Stripe's rate or set a custom fee. The documented caps are USD 50 for fixed fees and 5% of the transaction amount for variable fees, except Smart Dispute fees at 75%. Rules can take effect immediately or later and can vary by connected-account country or account. Stripe directs the platform to notify connected accounts about the fees (raw lines 56–70).

### Collection, reporting and negative balances

Immediate collection is the documented default. Stripe batches by fee type and collects from the connected balance within hours after charging the platform. End-of-window collection uses bank debit or invoice. The settings apply to both payment application fees and passthrough fees. Stripe automatically applies at-cost FX when the accounts have no common supported currency, debiting in an account-supported currency and crediting in a platform-supported currency (raw lines 72–85).

For the platform, Connect Margin reports fees in `fee_monetization` regardless of collection timing. For connected accounts, the Fees API links the itemized passthrough to the originating fee. If Stripe is responsible for negative balances, the guide says passthrough can still be collected against a negative balance and payouts pause until the balance is positive. If the platform bears liability, Stripe debits its reserve and repays it as the connected balance recovers. The early access form requests access and gives no admission or observed fee-collection result (raw lines 87–121).

## Related Pages

- [[source-stripe-connect-charges#Direct and indirect charges]] — Charge type and platform versus connected-account fee scope.
- [[source-stripe-connect-account-balances#Platform reserves and collection]] — Connected-account deficits and platform reserve behavior.
- [[source-stripe-api-application-fees]] — Separate Application Fees operations.

## Raw Sources

- [[raw/stripe-connect-cost-passthrough-2026-11-07|Connect cost passthrough, captured 2026-11-07]]
