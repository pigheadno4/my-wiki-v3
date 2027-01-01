---
title: "Connect Managed Risk"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/risk-management/managed-risk"
raw_files:
  - "stripe-connect-risk-management-managed-risk-2026-11-07.md"
tags: [stripe, connect, managed-risk, negative-balances, preview]
---

## November 2026 Connect Managed Risk

In this November 7, 2026 [[stripe|Stripe]] capture, Stripe manages screening, monitoring, interventions and liability for unrecoverable negative balances on connected accounts that meet the Managed Risk requirements. The platform remains responsible for its own balances. Stripe implements Managed Risk automatically per compatible account, including on platforms with a mix of compatible and incompatible accounts. [Raw lines 5–27.](../../raw/stripe-connect-risk-management-managed-risk-2026-11-07.md#L5-L27)

### Eligibility and integration

Assign losses to Stripe using Accounts v2 `defaults.responsibilities.losses_collector=stripe` or v1 `controller.losses.payments=stripe`, request `card_payments` and enable Radar. Direct charges work with Managed Risk. Destination charges with `on_behalf_of` require private-preview access. The guide excludes other indirect charges. It supports hosted or embedded onboarding and allows prefill via the Accounts API. API-based onboarding is a separate private-preview route requiring the full Stripe Service Agreement. Treasury for platforms requires Prebuilt embedded finance, separately labeled private preview. A Stripe-hosted Dashboard must retain dispute management. [Raw lines 29–55.](../../raw/stripe-connect-risk-management-managed-risk-2026-11-07.md#L29-L55)

### Intervention interfaces

The product guide’s custom embedded interface lists Notification Banner, Account Management, and components that let accounts add funds and respond to disputes. The separate Embedded Managed Risk guide requires a dispute-response route and describes the add-funds path as recommended. Keep those statements within their respective guides. The product guide gives the API private-preview interface its own requirement to inform accounts of interventions and let them respond. [Product raw lines 37–45](../../raw/stripe-connect-risk-management-managed-risk-2026-11-07.md#L37-L45) and [Embedded Managed Risk raw lines 11–28.](../../raw/stripe-connect-embedded-risk-2026-11-07.md#L11-L28)

| Account interface | Documented notification and response |
| --- | --- |
| Full Stripe Dashboard | Stripe email and Dashboard notice. Accounts can respond by email or in the Dashboard. |
| Express Dashboard | Stripe email and Express notice. Accounts can respond by email or in Express. Express with Stripe responsible for losses is public preview and uses `2026-10-28.preview` in the SDK when creating connected accounts. |
| Embedded components only | Stripe sends a co-branded email and shows a Notification Banner alert. Accounts can track and respond in the banner. |
| API-based Managed Risk private preview | The platform owns communications. Stripe exposes interventions as Account requirements via `account.updated` or `v2.core.account[requirements].updated`. The platform monitors them and alerts the connected account. |

Stripe may lift, revise or continue an intervention after reviewing the response. Example measures include slowing or pausing payouts, pausing charges, holding reserves and, in extreme cases, deactivating the account. The capture does not show an observed account outcome. [Raw lines 57–93.](../../raw/stripe-connect-risk-management-managed-risk-2026-11-07.md#L57-L93)

### Pricing boundaries

The guide includes Managed Risk at no additional cost in the payments-processing or Treasury revenue-share model, including Standard accounts. The buy-rate model includes it at no extra cost when both payments processing and Connect fees use listed pricing. Negotiated pricing on either payments processing or Connect fees incurs additional Managed Risk charges. The capture does not quote those rates. [Raw lines 95–102.](../../raw/stripe-connect-risk-management-managed-risk-2026-11-07.md#L95-L102)

## Related Pages

- [[source-stripe-connect-embedded-risk#Intervention and notification states|Embedded Managed Risk intervention states]]
- [[source-stripe-connect-risk-management-api-managed-risk#November 2026 API integration for Connect Managed Risk|API-based Managed Risk preview responsibilities]]
- [[source-stripe-connect-charges#Direct and indirect charges|Direct and indirect charge types]]
- [[source-stripe-connect-accounts-v2-connected-account-configuration#Fees and losses|Connected-account fees and losses]]

## Raw Sources

- [[raw/stripe-connect-risk-management-managed-risk-2026-11-07|November 7, 2026 Connect Managed Risk product guide]]
