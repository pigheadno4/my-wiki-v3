---
title: "Stripe — Create a multi-currency Financial Account"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/examples/multi-currency-financial-accounts-and-currency-conversion"
raw_files:
  - "stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion-2026-12-29.md"
  - "stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## December 29, 2026 · Create a multi-currency Financial Account

Stripe’s Treasury for platforms sandbox example shows how a Connect platform creates a multi-currency storage account for a US wholesaler, simulates GBP funding and converts GBP to EUR for a supplier payment. The December guide distinguishes when Stripe receives the funds from when the funds become available in the financial account.

- Use a Treasury-enabled sandbox and its test keys with `2026-06-24.preview`. Create the wholesaler’s connected account with `merchant` and `money_manager` configurations, request their associated capabilities and confirm `money_manager` capability activation after onboarding. The connected account can hold only currencies the platform also holds.
- The v1 FX quote with `lock_duration=none` is indicative. The v2 conversion calculates its own rate at execution. Check available EUR before following the separate supplier payout guide. Stripe charges the platform’s financial account for FX fees, which the platform can recover through an `OutboundPayment` from the wholesaler to the platform’s financial account.

On 2026-11-07, the table listed Australia, the UK and the US, and `v2.money_management.received_credit.created` signaled that money movement had started (L11–19, L253). On 2026-12-29, the table added Eurozone countries for EUR, GBP and USD. The guide directed platforms to `v2.money_management.received_credit.succeeded` to learn when Stripe received the funds and `v2.money_management.received_credit.available` to learn when the funds became available in the financial account (L11–20, L254). Both captures described an indicative quote and a potentially different execution-time rate. December explicitly says the conversion does not reference the quote (2026-11-07 L257–266, 2026-12-29 L258–267).

Evidence — [[raw/stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion-2026-12-29|Create a multi-currency Financial Account, December 29]] · 2026-12-29 L11–43, L125–153, L205–216, L236–267, L296–316, L342–368, L414–424

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Treasury for platforms sandbox example showed how a Connect platform could set up a US wholesaler’s multi-currency financial account, simulate GBP funding, convert GBP to EUR and prepare a cross-border supplier payment (L5–L9, L21–L31, L235–L253, L295–L315, L413–L423).

## Key takeaways and detail locators

- The guide listed AUD, EUR, GBP and USD for Australia, and EUR, GBP and USD for both the United Kingdom and the United States. Connected accounts could hold only currencies their platform also held (L11–L19, L37).
- The example required a sandbox with Treasury for platforms access and its test API keys. Requests used `Stripe-Version: 2026-06-24.preview`. The guide did not specify private preview enrollment conditions (L11–L19, L29–L42).
- The platform created a v2 connected account with `merchant` and `money_manager` configurations. Requested storage capabilities initially appeared as `restricted`. After API or Stripe-hosted onboarding, the platform checked the money manager capability status webhook to confirm activation (L33–L42, L65–L106, L120–L148).
- The platform identified the wholesaler through `Stripe-Context` and created a v2 `storage` financial account for GBP, EUR and USD. It created a GBP financial address and simulated a credit with the sandbox test helper. Live funding used an external bank account. The `received_credit.created` event indicated that movement had started (L150–L169, L204–L216, L235–L253).
- The v1 FX quote used `Stripe-Account` and `lock_duration=none`. Its indicative rate could not be locked for conversion. The v2 conversion calculated its own rate at execution, which could differ. The platform converted GBP to EUR on the wholesaler’s behalf and checked the available EUR balance (L255–L266, L295–L315, L341–L367).
- The guide referred readers to the [cross-border payouts example](https://docs.stripe.com/treasury/connect/examples/cross-border-and-automatic-transfer-rules.md) for creating and onboarding a supplier recipient account under the wholesaler, adding a payout method, obtaining an outbound payment quote and creating the payment. It did not demonstrate a completed payout (L413–L421).
- Stripe charged all FX fees to the platform’s financial account. The platform could recover the fee through an `OutboundPayment` from the wholesaler to the platform’s own financial account (L297, L423).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion-2026-12-29|December 29, 2026 · Create a multi-currency Financial Account]]

- [[raw/stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion-2026-11-07|treasury/connect/examples/multi-currency-financial-accounts-and-currency-conversion · 2026-11-07]]
