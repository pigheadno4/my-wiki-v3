---
title: "Adyen Platforms payout amount calculation"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/payout-amount"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/payout-amount/2026-12-27.md"
  - "adyen/docs/platforms/payout-amount/2026-09-15.md"
tags: [adyen, platforms, payouts, balance-accounts, reserve-account]
---

## Overview

The December 27, 2026 Adyen for Platforms guide explains how Adyen caps scheduled and on-demand payouts to users under managed or custom payout schedules. The platform can pay up to the maximum. One configuration applies to all its balance accounts (lines 17–43).

## Key takeaways

The default cap is the user's available balance. A negative net of future reserved and pending changes reduces settled funds by the shortfall. A zero or positive net leaves the cap unchanged. The USD 100 example with a net of USD -20 yields USD 80 despite ambiguous subtraction wording (lines 47–93).

For a current-balance cap, contact Adyen and ensure sufficient available platform reserve funds. When the platform requests the full current balance, Adyen pays it if current equals available. If current exceeds available, Adyen blocks the difference in the platform reserve before processing. Insufficient cover causes insufficientFundsToCoverPayout (lines 95–124).

Adyen releases collateral proportionally as incoming funds cover the deficit. If the user's balance remains negative for 30 days, Adyen transfers the remaining collateral to the user's balance account and sends the platform's server a webhook describing the initiated transfer (lines 157–159, 198–215).

Adyen recommends checking balances before payout via GET /balanceAccounts/{id}, Customer Area or balance webhooks (lines 226–232).

> [!warning] Contradiction
> Conflict within both captures, as assessed by the wiki. On 2026-09-15 and 2026-12-27, line 57 describes subtracting negative future changes, but lines 90–93 give USD 80 for USD 100 with a net change of USD -20. The example supports reducing the cap by USD 20. The 2026-10-18 wiki summary also overstated the consistency of the examples by presenting their subsequent balances without qualification (line 20). In both captures, the captions describe settled funds, yet the user's current, reserved and pending rows all show zero while available is USD -200, USD -100 or USD 50 (lines 165–196 and 204–213). Those rows do not reconcile with the calculation at lines 49–58. Use the examples for collateral movements, not as a complete settlement ledger. The earlier wiki's description of the 30-day trigger as specifically the available balance was also too precise. Both captures say the user's balance remains negative for 30 days (line 198), despite the example heading saying more than 30 days (line 202). On 2026-09-15, line 122 already specified payout failure for insufficient reserve cover and line 215 illustrated transferring USD 200 after 30 days. On 2026-12-27, line 122 adds insufficientFundsToCoverPayout and line 215 adds the example transfer category internal and description Automated transfer to cover overdraft position. The platform-wide caps, reserve check, proportional release and transfer direction remain unchanged (both captures, lines 38–58, 112–124, 159 and 198).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms guide, last modified 2026-05-21 and captured 2026-09-15, explains how Adyen caps the amount payable from a user's balance account before a scheduled or on-demand payout under a managed or custom payout schedule. The cap protects the platform against possible future negative user balances. It is a calculation and collateral guide, not proof that a bank payout was executed or received. [[adyen]] · [[adyen-platforms]]

### Key takeaways · 2026-09-15

- **Two platform-wide configurations:** By default, the maximum payout equals the user's **available balance**: settled funds in the current balance, reduced when net future balance changes are negative. Future changes are reflected in reserved and pending balances; when their net is positive or zero, the maximum stays at current balance. Adyen's examples give USD 100 current with zero or positive net future changes → USD 100 available, and USD 100 current with USD -20 net future changes → USD 80 available. The prose says Adyen “subtracts the future balance changes” when that sum is negative, but literal subtraction of -20 conflicts with the USD 80 example; read it as reducing the cap by the magnitude of the negative net, not as a signed-arithmetic formula guaranteed by that sentence.
- **Current-balance alternative:** After contacting Adyen and ensuring sufficient available reserve-account balance, the platform may enable a maximum equal to the user's current balance, meaning already-settled funds. Only one configuration can be active at a time and it applies to all platform balance accounts. If current and available are equal, the page says Adyen pays the current balance. If current exceeds available, Adyen checks the **platform reserve account**, blocks the difference as collateral when sufficient, and processes the payout; if reserve funds are insufficient, the payout fails. The reserve is distinct from the user's payout-source balance account.
- **Collateral lifecycle:** The blocked reserve amount is released gradually as incoming funds compensate the user's negative available balance. If that balance remains negative for 30 days, Adyen transfers the remaining collateral from the reserve account to the user's balance account and sends an internal-fund-transfer webhook. The USD 1,000 current/USD 800 available/USD 200 collateral examples illustrate balance effects and later compensation; they do not establish a particular user's eligibility, actual payout, beneficiary bank receipt, or universal release timing before the 30-day condition.
- **Operational check:** Adyen recommends checking the user's balance-account balances before a payout through Balance Platform API GET /balanceAccounts/{id}, Customer Area, or balance webhooks. That recommendation is separate from the platform-wide configuration and reserve sufficiency requirements. This page does not specify the bank transfer's routing, cutoff, approval, return, or retry status; follow the payout-operation and payout-webhook routes for those questions.

### Detail locators · 2026-09-15

- Scope, requirements, default/current choices and platform-wide exclusivity: pinned raw lines 15–45.
- Available-balance method and three numeric examples, including wording/arithmetic tension: pinned raw lines 47–93.
- Current-balance enablement, reserve sufficiency and failure path: pinned raw lines 95–124.
- USD 1,000/800/200 reserve-block example and subsequent balances: pinned raw lines 128–155.
- Gradual release and 30-day collateral transfer with webhook: pinned raw lines 157–224.
- Balance-check options and linked managed/custom payout guides: pinned raw lines 226–238.

### Related · 2026-09-15

- [[adyen-platforms]] — main Platforms payout route and reciprocal source link.
- [[source-adyen-docs-platforms-manage-reserve-account]] — reserve account purpose and collateral precondition.
- [[source-adyen-docs-platforms-payout-webhooks]] — execution and bank-tracking states.

## Raw Sources

- [[raw/adyen/docs/platforms/payout-amount/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/payout-amount/2026-09-15|Adyen Calculating the payout amount, captured 2026-09-15]]
