---
title: "November 2026 Connect Instant Payouts"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/instant-payouts"
raw_files:
  - "stripe-connect-supported-embedded-components-instant-payouts-promotion-2026-12-29.md"
  - "stripe-connect-instant-payouts-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-instant-payouts-promotion-2026-11-07.md"
  - "stripe-connect-instant-payouts-2026-11-07.md"
tags: [stripe, connect, payouts]
---

## December 29, 2026 · Instant Payouts promotion

The Stripe Connect Instant Payouts promotion shows connected accounts their eligible amount and lets them initiate an Instant Payout. Platforms enable `instant_payouts_promotion` with the `instant_payouts` feature in Account Sessions v1 or the `create_instant_payouts` scope in private-preview v2.

- With `defaults.responsibilities.losses_collector=stripe`, Stripe must determine that the connected account has eligible funds. With `losses_collector=application`, the platform and connected account must meet supported-country and eligibility requirements, the platform must configure separate pricing rules for each Instant Payout currency in the platform pricing tool, and the account must have available funds. The platform manages risk and eligibility and bears uncovered negative balances from refunds or disputes in this branch. Both branches require `enabled=true`. Unmet display conditions produce no UI.
- After creating the session and initializing ConnectJS, render `instant-payouts-promotion`. Optional callbacks report whether the promotion appeared and the payout ID when the account initiates a payout. The ID does not confirm settlement.
- The demo differs from live use. The guide gives Custom accounts without Stripe Dashboard access as a production example requiring no user authentication.

On November 7, 2026, the guide showed only `/v1/account_sessions` with the required `instant_payouts` feature (lines 45–55). On December 29, 2026, it labels that setup v1 and adds private-preview `/v2/core/account_sessions`, which requires the top-level `create_instant_payouts` scope set to `enabled` (lines 45–82). The v2 creation link references `2026-11-18.preview` and the request example uses `2026-12-16.preview` (lines 63–70). The edit documents an additional setup path without establishing general availability or mandatory migration. Display conditions and callback behavior remain unchanged (November 7 lines 9–43 and 59–97, December 29 lines 9–43 and 86–124).

Evidence — [[raw/stripe-connect-supported-embedded-components-instant-payouts-promotion-2026-12-29|Instant Payouts promotion, December 29]] · December 29, 2026 lines 9–17 for the action and demo, 19–43 for display conditions and liability, 45–82 for Account Sessions v1 and private-preview v2, and 84–124 for ConnectJS rendering and callbacks.

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## December 29, 2026 · Instant Payouts for Connect

Connect platforms and marketplaces can initiate authorized Instant Payouts for eligible connected accounts or enable self-service. Card funds qualify when the charge completes and bank debit funds only after settlement. Requests can be made around the clock, with settlement typically within 30 minutes subject to bank delays.

- The platform needs an active daily volume limit shared across connected accounts. Reaching it blocks further connected-account requests until midnight US Central Time. Both parties must be in supported countries, even across regions. Connected accounts need full terms of service, local payout currency and an eligible destination with `instant` in `available_payout_methods`. US prepaid debit cards are excluded. Ineligible destinations fail.
- For Application Fees, use the chosen destination’s expanded `instant_available.net_available` entry on the connected account’s Balance. Using the gross amount can cause failure. For separate account debits, use `instant_available.amount` and collect the fee afterward with legally binding consent in the same region. Creating a negative balance requires reserves and a bank account in the debit currency. Disclose platform fees clearly. Loss-liable platforms bear uncovered refund and dispute balances. Dashboard risk controls are in private preview.

On November 7, 2026, the guide described eligible external accounts without a version-specific API recommendation and quoted a 1% Stripe fee for platforms and marketplaces (lines 48–52, 266–268). On December 29, 2026, it recommends the External Bank Accounts and External Account Cards APIs for Accounts v1 and v2, expressly allows existing v1 `external_account` integrations to continue, and links to pricing without specifying a percentage (lines 48–54, 268–270). The fee still applies regardless of monetization. The currency bounds and risk review for increases are unchanged (November lines 270–290, December lines 272–292).

Evidence — [[raw/stripe-connect-instant-payouts-2026-12-29|Instant Payouts for Connect, December 29]] · December 29, 2026 lines 11–70, 112–144, 148–156, 203–220, 229–258 and 262–292.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect Instant Payouts

This [[stripe|Stripe]] guide covers Instant Payouts for Connect platforms and their connected accounts. Completed card charges can fund an Instant Payout immediately. Bank debits such as ACH must settle first. Requests are available 24/7. The guide estimates typical settlement within 30 minutes and allows for bank delays.

### Account and destination eligibility

The platform needs an active daily-volume limit. This is shared across all connected accounts and resets at midnight US Central Time. Connected accounts need full terms of service and local payout currency. Even when the platform and account are in different regions, both must be in supported locations.

Check that a connected account has an eligible bank account or debit card. The separate external-account table lists supported destination types by location. It includes debit-card-only rows and a supported-bank-account-only row for HK. US prepaid debit cards are excluded. If the platform is responsible for connected accounts that might not cover negative balances, the guide directs it to enable debit card collection in Stripe-hosted interfaces. List external accounts and look for `instant` in each destination's `available_payout_methods`. Paginate past the default ten when needed. A request to an ineligible destination fails.

- [[source-stripe-connect-payouts-bank-accounts#November 2026 connected-account payout destinations]] — Connected-account bank destinations, ownership, default currency and payout eligibility.

- [[source-stripe-connect-instant-payouts#November 2026 Connect embedded Instant Payouts promotion]] — Separate eligibility checks for rendering the embedded Instant Payouts promotion.

### Select the amount and collect fees

- With Application Fees, Stripe collects the application fee and initiates the payout synchronously. Retrieve the connected account’s Balance with `instant_available.net_available` expanded. Use the amount on the entry for the chosen destination as the maximum net of platform fees. Only eligible destinations appear, and the guide says expansion on the platform’s own balance errors. Using the gross amount instead can cause an Application Fee payout to fail.
- The alternate account-debit path uses the gross `instant_available.amount` for the payout and separately collects the fee through a subsequent Charge API debit. The guide lists same-region and consent conditions, additional cost, and reserves and currency requirements for creating a negative balance. Fee collection can be delayed after a full payout and separately reconciled.
- Create the payout with `method=instant` and the chosen external account as `destination`. The sample's 2% USD platform pricing and gross-to-net change are illustrative. The dated pricing section separately states Stripe charges the platform 1% and lists currency-dependent per-transaction minimum and maximum amounts. These bounds, the external destination table and account availability list answer different questions. Disclose platform-imposed fees to connected accounts.

- [[source-stripe-connect-platform-pricing-tools#November 2026 Connect Platform Pricing Tool]] — Connect Platform Pricing Tool scope, liability and pricing prerequisites.

### Initiate and manage risk

A platform can initiate manually from the connected account's Dashboard page when an Instant Available balance exists, following the connected account’s instructions and authorization. Use the API or the instant-payouts-promotion, balances or payouts embedded component with the Account Session `instant_payouts` feature for self-service. The capture distinguishes the demo from live use and limits its no-user-authentication production example to Custom accounts without Dashboard access.

Loss-liable platforms bear uncovered negative balances from refunds or disputes on instantly paid funds. The Dashboard eligibility controls are described as private preview. The guide supplies no account-specific limit or observed payout.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded balances]] — Connect embedded balances and role-scoped payout controls.

## November 2026 Connect embedded Instant Payouts promotion

The component shows a connected account its eligible amount and an action to initiate an Instant Payout. The heading, subheading and action text can vary by account and over time. The guide distinguishes the demo from production and gives Custom accounts without Stripe Dashboard access as a production example that needs no user authentication. [Promotion behavior and demo scope](../../raw/stripe-connect-supported-embedded-components-instant-payouts-promotion-2026-11-07.md#L5-L17)

- With Accounts v2 `defaults.responsibilities.losses_collector=stripe`, the component needs funds Stripe determines are eligible for Instant Payouts and `enabled=true`. [Stripe-liable rendering](../../raw/stripe-connect-supported-embedded-components-instant-payouts-promotion-2026-11-07.md#L19-L29)
- With `losses_collector=application`, the component guide requires the platform and account to be in supported countries and meet eligibility criteria. The platform must configure pricing rules for each payout currency, the account must have available funds, and the component must be enabled. The platform bears uncovered negative balances caused by refunds or disputes. [Platform-liable rendering and risk](../../raw/stripe-connect-supported-embedded-components-instant-payouts-promotion-2026-11-07.md#L31-L43)

In either branch unmet conditions produce no UI. The separate Platform pricing tool guide addresses when Stripe applies a pricing scheme to an Instant Payout. It puts the per-currency rules under Stripe liability and says platform-liable accounts must be in the platform's country. The captures leave the overlap between rendering and scheme eligibility unresolved, including cross-country pricing. See [[#Account and destination eligibility]] for broader eligibility. [Pricing-scheme conditions](../../raw/stripe-connect-platform-pricing-tools-2026-11-07.md#L53-L62)

In [[source-stripe-api-account-sessions#Session lifecycle|Account Session setup]], enable `instant_payouts_promotion` and its required `instant_payouts` feature. After ConnectJS initialization, JavaScript renders `instant-payouts-promotion`. The optional load callback receives `promotionShown: boolean`, and the creation callback receives `payoutId: string` when the account initiates a payout through the component. The callback table specifies a void return, and the sample observes whether the promotion showed. The created ID is evidence of initiation in the component. Settlement is outside this callback contract. [Session setup](../../raw/stripe-connect-supported-embedded-components-instant-payouts-promotion-2026-11-07.md#L45-L59) · [Callback code and JavaScript and React contracts](../../raw/stripe-connect-supported-embedded-components-instant-payouts-promotion-2026-11-07.md#L61-L97)

## Related Pages

- [[stripe-payouts#Instant Payouts]]
- [[source-stripe-payouts-instant#Related Pages]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-instant-payouts-promotion-2026-12-29|December 29, 2026 · Instant Payouts promotion]]

- [[raw/stripe-connect-instant-payouts-2026-12-29|December 29, 2026 · Instant Payouts for Connect]]

- [[raw/stripe-connect-instant-payouts-2026-11-07|Instant Payouts for Connect]]
- [[raw/stripe-connect-supported-embedded-components-instant-payouts-promotion-2026-11-07|Connect embedded Instant Payouts promotion]]
