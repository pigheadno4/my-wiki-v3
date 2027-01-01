---
title: "November 2026 Connect interactive platform guide"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/interactive-platform-guide"
raw_files:
  - "stripe-connect-interactive-platform-guide-2026-12-29.md"
  - "stripe-connect-interactive-platform-guide-2026-11-07.md"
tags: [stripe, connect, preview]
---

## December 29, 2026 · Build your Connect integration

The platform selects its business model and one or more monetization strategies to get a recommended Connect funds flow, risk and compliance guidance, a connected-account experience preview and tailored implementation guidance. The capture shows the choices but omits the generated quickstart and prompt bodies.

- Direct charges are created on the connected account and are required for the Managed Risk negative-balance protection described here. Destination charges immediately transfer some or all of a platform charge to a specified account. Separate transfers can serve multiple or initially unknown recipients and require sufficient available platform funds.
- For destination charges, the same-region rule has exceptions for Connect cross-border payout eligibility or setting the connected account as settlement merchant with `on_behalf_of`. For separate charges and transfers, only the eligibility exception is stated. Disallowed cross-border transfers return an error.

On 2026-11-07, both indirect flows listed only Connect cross-border payout eligibility as an exception to the same-region rule (lines 65, 75). On 2026-12-29, destination charges also list `on_behalf_of` for the connected settlement merchant, while separate charges and transfers retain the earlier rule (lines 67, 79). Both captures pair Stripe-managed risk with either Dashboard (November line 108, December line 112). November required `2026-10-28.preview` in the SDK for account creation with Express and Stripe negative-balance responsibility, replacing the generated generally available version (lines 154–158). December omits that notice (lines 140–158), leaving the applicable version and release status unconfirmed. The revised 1% planning example and seller subscription wording introduce no documented fee requirement (November lines 19–21, 32–36, December lines 15–19, 30–34).

Evidence — [[raw/stripe-connect-interactive-platform-guide-2026-12-29|Build your Connect integration, December 29]] · 2026-12-29 lines 21–34 for model and monetization, 44–79 for charge types and regional limits, 89–112 for risk ownership, 116–158 for onboarding and Dashboard options.

Related — [[stripe]] · [[stripe-connect-accounts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect interactive platform guide

This [[stripe|Stripe]] guide uses a platform or marketplace business model and one or more monetization choices to tailor its Connect recommendations. Choices include application fees, SaaS subscriptions and markups on additional Stripe products. The guide offers a charge type, responsibilities, user-experience preview, code quickstart and prompt. The capture contains the decision interface and its guidance. It does not supply the generated artifact bodies or change platform settings.

### Charge type and risk

- Direct charges put the payment on one connected account. The guide requires direct charges for its described Managed Risk protection against connected-account negative-balance losses. The separate November [[source-stripe-connect-charges#Direct and indirect charges|Connect charge-types guide]] describes destination-charge Managed Risk as a private preview subject to availability. The captures leave overlap and coverage unresolved.
- Destination charges are created on the platform and route some or all of the funds immediately to the specified connected account. Separate charges and transfers decouple the platform charge from routing to multiple or not-yet-known recipients and require sufficient available platform funds. Both descriptions here require same-region transfers absent eligible Connect cross-border payouts and say disallowed cross-border transfers error.
- The platform-managed model assigns the platform connected-account negative-balance responsibility, risk monitoring, communications and remediation. In its Stripe-managed model, Stripe monitors credit and fraud risk, intervenes, pursues recovery and handles communications through hosted or embedded flows. The first risk-responsibility item is empty in the capture.

- [[source-stripe-connect-risk-management#November 2026 Connect risk management options]] — Connect risk and loss-management options, eligibility and responsibility.

### Dashboard and versioned preview

The guide shows Stripe-hosted onboarding with full Dashboard or Express Dashboard options. The full Dashboard section describes more reporting and developer controls. The Express section describes a lighter, platform-branded interface with configurable features. The November capture labels Express Dashboard with Stripe responsibility for negative balances a public preview using `2026-10-28.preview` in the SDK when creating accounts. It says the generator uses the generally available API version and directs readers to replace that version for this combination.

The November [[source-stripe-api-v2-core-accounts-create#Platform and token conditions|Accounts v2 Create reference]] separately lists `account_controller_express_dash_without_application_losses_or_fees`, whose condition requires both collectors to be `application` with `dashboard=express`. Keep the conditional error and this guide's preview wording scoped to their respective captures. Neither establishes a live Account Create outcome, eligibility or loss protection.

## Related Pages

- [[source-stripe-connect-charges#Direct and indirect charges]]
- [[source-stripe-connect-accounts-v2-connected-account-configuration#Dashboard and KYC]]
- [[source-stripe-api-v2-core-accounts-create#June 2026 preview Express Accounts v2 pricing and loss responsibility]]
- [[source-stripe-connect-express-dashboard#Related Pages]]

## Raw Sources

- [[raw/stripe-connect-interactive-platform-guide-2026-12-29|December 29, 2026 · Build your Connect integration]]

- [[raw/stripe-connect-interactive-platform-guide-2026-11-07|Build your Connect integration]]
