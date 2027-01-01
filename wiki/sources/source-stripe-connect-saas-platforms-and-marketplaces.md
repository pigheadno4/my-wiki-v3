---
title: "Connect SaaS Platforms and Marketplaces"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/saas-platforms-and-marketplaces"
raw_files:
  - "stripe-connect-saas-platforms-and-marketplaces-2026-12-29.md"
  - "stripe-connect-saas-platforms-and-marketplaces-2026-11-07.md"
tags: [stripe, connect, saas, marketplaces, merchant-of-record]
---

## December 29, 2026 · Introduction to SaaS platforms and marketplaces with Connect

Use the Connect business model comparison to plan payment flows and loss responsibility. The connected account is usually the merchant of record for SaaS and the platform usually holds that role for a marketplace, but charge type does not determine the merchant of record.

- SaaS connected accounts can collect customer payments directly. The platform pays no Connect-related fees when Stripe sets payment pricing and charges connected accounts directly. The platform can cover negative balances or choose Stripe Managed Risk.
- Marketplace platforms receive customer payments and can split funds among connected accounts. They must cover connected accounts’ negative balances. Stripe recommends that they pay Stripe’s fees.

On November 7, 2026, the SaaS description assigned the merchant-of-record role to connected accounts and the table listed both roles without qualification, although the marketplace prose already said “usually” (lines 17, 46, 75–80). On December 29, 2026, the SaaS prose and table qualify the roles as typical and the guide explicitly separates merchant-of-record configuration from charge type (lines 17, 46, 71–76). Payment flows, fee conditions and loss responsibilities stayed the same (November lines 84–92, 103–105 and December lines 78–84, 95–97). The Rocket Rides demo was removed from the guide (November lines 69–73 and December lines 67–71).

Evidence — [[raw/stripe-connect-saas-platforms-and-marketplaces-2026-12-29|Introduction to SaaS platforms and marketplaces with Connect, December 29]] · SaaS platforms, lines 15–20. Marketplaces, lines 44–50. Key business model differences and Integration options, lines 69–97.

Related — [[stripe]] · [[stripe-connect-accounts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect SaaS platform and marketplace models

The November 7, 2026 [[stripe|Stripe]] guide contrasts two basic Connect models for offering payment processing and other services to connected accounts. It compares who sells to the customer, who receives and distributes the payment, how the platform earns revenue and who bears connected-account losses. The examples illustrate funds flows and provide no observed transaction or live eligibility result. [Raw lines 5–11](../../raw/stripe-connect-saas-platforms-and-marketplaces-2026-11-07.md#L5-L11) and [73–88.](../../raw/stripe-connect-saas-platforms-and-marketplaces-2026-11-07.md#L73-L88)

### SaaS platform

The connected account is merchant of record in this model, provides goods or services to the customer and receives direct payments. The platform can charge application fees per payment and separate subscription fees. Stripe recommends having Stripe set payment pricing and collect fees directly from connected accounts, which can make the platform eligible for revenue sharing. The guide says there are no platform Connect-related fees when both conditions hold. Alternatively, Stripe bills the platform, which determines and collects fees from connected accounts. The platform can assume connected-account losses or use Stripe Managed Risk, which the guide recommends. [Raw lines 13–36](../../raw/stripe-connect-saas-platforms-and-marketplaces-2026-11-07.md#L13-L36) and [83–98.](../../raw/stripe-connect-saas-platforms-and-marketplaces-2026-11-07.md#L83-L98)

### Marketplace

The platform is usually merchant of record. The customer pays the platform, which controls distribution and can split one payment among connected accounts. The destination and separate-charge illustration shows the platform paying Stripe’s fees and passing payment proceeds minus fees to the connected account. The guide lists per-payment application fees as platform revenue and lists processing, monthly connected-account and payout fees that the platform pays Stripe in this model. Marketplace platform responsibility for connected-account negative balances is required in the guide’s integration options. Having the platform pay Stripe’s fees is a recommendation. [Raw lines 42–67](../../raw/stripe-connect-saas-platforms-and-marketplaces-2026-11-07.md#L42-L67) and [90–105.](../../raw/stripe-connect-saas-platforms-and-marketplaces-2026-11-07.md#L90-L105)

### Integration options

The guide lists full Stripe Dashboard, Express Dashboard and custom interfaces using embedded components or the API. It separately describes Stripe or platform collection of ongoing requirements and hosted or customized onboarding. Its model and fee examples do not give transaction-specific merchant-of-record, pricing or revenue-share determinations. [Raw lines 90–111.](../../raw/stripe-connect-saas-platforms-and-marketplaces-2026-11-07.md#L90-L111)

## Related Pages

- [[source-stripe-connect-merchant-of-record#Identify the merchant for each transaction|Transaction-level merchant-of-record lookup]]
- [[source-stripe-connect-integration-recommendations#Direct and indirect charge tradeoffs|Direct and indirect charge tradeoffs]]
- [[source-stripe-api-v2-core-accounts#November 2026 Connect SaaS platform payment and billing paths|Accounts v2 SaaS pricing and billing paths]]
- [[source-stripe-connect-risk-management#November 2026 Connect risk management options|Connect liability choices]]

## Raw Sources

- [[raw/stripe-connect-saas-platforms-and-marketplaces-2026-12-29|December 29, 2026 · Introduction to SaaS platforms and marketplaces with Connect]]

- [[raw/stripe-connect-saas-platforms-and-marketplaces-2026-11-07|November 7, 2026 introduction to SaaS platforms and marketplaces with Connect]]
