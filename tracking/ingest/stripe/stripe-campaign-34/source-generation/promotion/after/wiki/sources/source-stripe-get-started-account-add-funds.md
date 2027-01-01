---
title: "Stripe Add Funds to Your Balance"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/add-funds"
raw_files:
  - "stripe-get-started-account-add-funds-2026-11-07.md"
tags: [stripe, balance, refunds, disputes]
---

## November 2026 adding funds to a Stripe balance

This Dashboard guide covers merchant funding for a negative balance or anticipated refunds and disputes. The capture lists local bank credit transfers to a Stripe virtual bank account for the US, UK, EUR currency markets and Japan. It lists wire-only coverage without a Stripe virtual bank account in Canada, BG, CZ, HU, LI, GI, RO, AU, NZ, SG, HK, IN, TH, MY, BR and MX. Funding a Connect platform balance for connected accounts is a separate workflow.

### Choose the destination

- **Payments balance.** Direct additions are documented in the UK and Japan. For automatic payouts, funds above the configured minimum go out in the next payout.
- **Future refunds or disputes balance.** This separate balance appears as `refund_and_dispute_prefunding`. It is excluded from automatic payouts and supports manual payout. Stripe first draws refunds and disputes from available Payments funds, then from this reserve. Payments might go negative if both are insufficient. Balance transactions funded from this reserve are excluded from automatic payout reconciliation reports.
- **Financial account.** The Dashboard lists this funding destination in the US and UK.

### Send and check funds

On **Balances**, choose **Add funds**, the destination and the funding method. For a manual bank transfer, copy the displayed destination details and initiate the transfer from your bank. For a linked bank account, select or add the account, enter the amount and review the transfer. Sandboxes simulate the manual funding amount. The Dashboard can prompt for a screenshot or PDF confirming that the bank sent the funds.

When Stripe receives funds, the guide says it shows the addition on **Balances** and sends a `balance.available` event. The example snapshot includes available and pending prefunding balances.

### Read timing estimates in their stated scopes

For US external-bank funding of a Financial Account, the guide estimates about three days for ACH and within the day for wire, with additional wire charges. Its separate general settlement table lists US ACH credit at 0–2 business days, ACH debit at five days and wire at 1–5 days. The table lists SEPA credit at 1–2 days, UK FPS and CHAPS at one hour, Bacs at 2–3 days and other-currency wire at 1–7 days with correct wire information. Funding methods depend on account configuration and early top-ups may take longer.

## Related Pages

- [[stripe]]
- [[source-stripe-api-balance-balance-object#Other balance fields]]
- [[source-stripe-payouts-minimum-balance#Summary]]
- [[source-stripe-payouts-reconciliation#Key Rules]]
- [[source-stripe-connect-top-ups#November 2026 Connect balance top-ups]]

## Raw Sources

- [[raw/stripe-get-started-account-add-funds-2026-11-07|November 2026 capture]]
