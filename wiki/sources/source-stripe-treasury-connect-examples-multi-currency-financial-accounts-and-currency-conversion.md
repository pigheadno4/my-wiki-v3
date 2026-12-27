---
title: "Stripe — Create a multi-currency Financial Account"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/examples/multi-currency-financial-accounts-and-currency-conversion"
raw_files:
  - "stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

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

- [[raw/stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion-2026-11-07|treasury/connect/examples/multi-currency-financial-accounts-and-currency-conversion · 2026-11-07]]
