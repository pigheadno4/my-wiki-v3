---
title: "November 2026 Connect multi-currency settlement"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/multi-currency-settlement"
raw_files:
  - "stripe-connect-multi-currency-settlement-2026-12-29.md"
  - "stripe-connect-multi-currency-settlement-2026-11-07.md"
tags: [stripe, connect, payouts, currencies]
---

## December 29, 2026 · Enable multi-currency settlement

Stripe Connect platforms can enable eligible connected accounts to settle in supported currencies and withdraw funds in the settlement currency or convert them on the platform through the preview instant currency conversion API. The platform and connected account must be in the same region.

- Enable multi-currency settlement in Connect payout settings. Full Dashboard accounts have independent access. Express Dashboard and embedded Balances users can select **Manage currencies** after the platform obtains access. Disabling the setting leaves previously enabled currencies usable.
- Adding a currency leaves the default unchanged. Inspect `payments.default_settlement_currency` in Balance Settings. Platforms can update `default_currency` through the Accounts API for accounts without a Stripe-hosted Dashboard. Express and full Dashboard users can change it themselves. Non-primary settlement incurs a fee. Buy-rate platforms should use either private-preview cost passthrough or an application fee to avoid charging twice.

On November 7, 2026, the guide specified up to 18 currencies, grouped Express and full Dashboard users under **Add settlement currency**, and described embedded management as a private preview (lines 11, 23, 87–100). On December 29, 2026, it omits the numeric ceiling, distinguishes **Manage currencies** from the full Dashboard route, adds default-currency instructions and specifies alternatives for cross-region payouts (lines 11–15, 27–28, 41–47). The same-region requirement remains, with an explicit European grouping replacing the earlier EEA and Australia examples (November 7, lines 117–119, December 29, lines 114–118).

Evidence — [[raw/stripe-connect-multi-currency-settlement-2026-12-29|Enable multi-currency settlement, December 29]] · Lines 11–15, 19–47, 51–60, 81–85, 100–118

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect multi-currency settlement

This [[stripe|Stripe]] Connect guide describes receiving and paying out funds in up to 18 currencies without automatically converting them to the connected account’s default. The dated availability header lists EU, GB, CH, NO, LI, SG, HK, AU and US. The regional rules require the platform and connected account to be in the same region. The examples pair Australia with Australia and allow an EEA platform and account to be in different EEA countries. The EU header and EEA example are the capture's own labels.

### Enable and manage currencies

Enable the setting in Connect payouts settings. Full Dashboard accounts have automatic, independent access and manage their own currencies outside the platform setting. Full or Express Dashboard accounts can add a settlement currency from Balances. The guide also describes adding external accounts in onboarding, payout settings or the Account Management component.

For accounts without a Stripe-hosted Dashboard, the platform can add a non-primary external account from the API or Dashboard. The guide links the `2026-10-28.preview` Balance Settings Update and object references to add or remove settlement currencies and inspect `payments.settlement_currencies`. The embedded currency-management feature for Express Dashboard and the Balances component is a separate private preview. Turning off the platform setting prevents adding new currencies while previously enabled currencies remain usable.

### Settlement fees and platform pricing

Stripe charges a multi-currency settlement fee when funds settle in a non-primary currency. When the platform pays Stripe fees, Stripe deducts the fee from the platform balance in that currency when possible, otherwise converting it to the platform default currency. When the connected account pays its own fees, the debit comes from its balance.

Under buy-rate pricing, choose either private-preview cost passthrough, optionally with a markup, or include the amount in the payment application fee. Using both for the same cost can double-charge the account. For the API path, use stored account settings or retrieve `payments.settlement_currencies` and `payments.default_settlement_currency` when authorized. Include the cost only for a payment currency that is enabled and non-default. Send one combined `application_fee_amount` in the payment currency's minor unit. This overrides the platform pricing tool's application-fee rule. The direct-charge amount and markup are sample values.

The guide distinguishes avoiding payment currency conversion from the non-primary settlement fee. It does not establish preview access, a charged fee or payout for a particular account.

## Related Pages

- [[stripe-payouts#Settlement and Currencies]]
- [[source-stripe-payouts-multicurrency#Related Pages]]
- [[source-stripe-connect-manage-connected-account-payouts#November 2026 managing connected-account payouts]]

## Raw Sources

- [[raw/stripe-connect-multi-currency-settlement-2026-12-29|December 29, 2026 · Enable multi-currency settlement]]

- [[raw/stripe-connect-multi-currency-settlement-2026-11-07|Enable multi-currency settlement for connected accounts]]
