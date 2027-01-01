---
title: "November 2026 Connect interactive platform guide"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/interactive-platform-guide"
raw_files:
  - "stripe-connect-interactive-platform-guide-2026-11-07.md"
tags: [stripe, connect, preview]
---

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

- [[raw/stripe-connect-interactive-platform-guide-2026-11-07|Build your Connect integration]]
