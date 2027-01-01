---
title: "Adyen Payout Service recurring balance-account top-ups"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/payouts/payout-service/top-up-balance-accounts/create-recurring-top-ups"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payouts/payout-service/top-up-balance-accounts/create-recurring-top-ups/2026-12-27.md"
  - "adyen/docs/payouts/payout-service/top-up-balance-accounts/create-recurring-top-ups/2026-09-15.md"
tags: [adyen, payouts, payout-service, top-ups, direct-debit, balance-accounts]
---

## Overview

The 2026-12-27 Adyen enterprise payouts guide covers recurring EUR or USD bank direct debits to fund a balance account. It excludes on-demand top-ups. A trigger creates a transfer record. Neither that record nor an active schedule proves that Adyen credited the account (lines 21–23, 29, 37–38, 157–180, 258–272).

## Key takeaways

The Configuration API credential needs the BankAPI Advanced Webservice role. Accept the Terms of Service before API setup. Customer Area users need Balance platform base and Configure scheduled payouts roles and accept the agreement before submitting. Subscribe to Configuration, Transfer and Transaction webhooks. Ensure sufficient source funds and verify the account holder’s active receiveFromTransferInstrument capability and valid verificationStatus before transfer (lines 29–40, 254–256).

POST /balanceAccounts/{balanceAccountId}/recurringTopUps requires counterparty, description, topUpAmount and trigger. Supply counterparty.transferInstrumentId for a transfer instrument. Choose one fixed addition or target balance in minor units. The table uses topUpAmount.fixed but the placeholder example uses topUpAmount.fixedAmount (lines 48–58, 72, 80–85, 214–219).

The API specifies available balance below trigger.threshold. Customer Area includes equality. Continuous monitoring is the API default. Timed checks default to 07:00 account time, with settlement dependent on currency cutoffs (lines 97–101, 246–250, 276–279). See lines 287–308 for currency matching, configured debit limits and other errors.

> [!warning] Contradiction
> Conflict persists over equality at the balance threshold and the fixed amount field. Both captures say below in the API table and at or below in Customer Area, and both use topUpAmount.fixed in the table but topUpAmount.fixedAmount in the placeholder example (2026-09-15 lines 82, 99, 212–216, 242 and 2026-12-27 lines 84, 101, 214–218, 246). The documented Customer Area creation path changed from Accounts & balances > Balance accounts > Move funds > Recurring top-up to Balances > Balance accounts > Add a schedule, followed by method selection and bank selection under Receive funds. Scheduled transfers moved in the instructions from Finance to Balances (2026-09-15 lines 232–238, 263 and 2026-12-27 lines 234–242, 267). December omits the wizard explanation from Requirements but still requires agreement acceptance before submission (2026-09-15 lines 38, 250–252 and 2026-12-27 lines 40, 254–256). The 2026-10-21 summary overstated the tracking evidence by referring to a Transaction view and booked transactions. Both captures describe transfer status, schedule history and report identifiers without specifying a final credit status (2026-09-15 lines 254–268 and 2026-12-27 lines 258–272).

## Related

- [[adyen]] · [[adyen-payouts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2020-modified, 2026-09-15-captured [[adyen]] **enterprise-payouts** guide configures recurring **bank direct-debit pulls from a funding transfer instrument into the business's balance account**. A configured schedule can trigger a direct-debit request when balance conditions are met; Adyen describes later booking to the balance account. Schedule creation, an active status or a trigger record is not proof that a debit succeeded, funds settled, or the balance was credited. [[adyen-payouts]]

### Key takeaways · 2026-09-15

- The API route requires a Configuration API credential with **BankAPI Advanced Webservice role**; Customer Area setup requires **Balance platform base** and **Configure scheduled payouts** roles. The account holder must have active **receiveFromTransferInstrument** capability with valid `verificationStatus`; the source instrument needs sufficient funds. The page supports **EUR and USD only** and explicitly excludes on-demand top-ups. For API setup, Terms of Service must be accepted first; Customer Area handles the direct-debit agreement in its wizard. Configuration, Transfer and Transaction webhooks are listed for monitoring. See raw lines 23–38 and 248–252.
- The Configuration API uses `POST /balanceAccounts/{balanceAccountId}/recurringTopUps` with source `counterparty`, description, `topUpAmount` and `trigger`; a transfer-instrument source requires `counterparty.transferInstrumentId`. Select **exactly one** of fixed top-up or target-balance amount, in currency minor units; specifying both fails. The threshold is required; schedule checks can be weekdays, weekly, monthly or continuously monitored by default. An optional `status` defaults to active. See raw lines 40–99.
- **Threshold boundary conflict:** the API table says a top-up triggers when available balance is **below** the threshold, while Customer Area says **less than or equal to**. At an exact threshold, this page does not establish which trigger rule wins; verify the selected channel's behavior before relying on it. See raw lines 95–99 and 240–246.
- **Field-name conflict:** the API table calls the fixed-amount branch `topUpAmount.fixed`, but the later placeholder example uses `topUpAmount.fixedAmount`. Do not copy that example as an authoritative schema for fixed top-ups without checking the API reference. See raw lines 76–83 and 203–225.
- The example's USD 500 available balance is **above** its USD 250 weekly trigger, so the shown `active` response is schedule creation, not a direct-debit or credit event. When a top-up does trigger, a transfer record appears; Transfer/Transaction views and the Balance Platform Accounting Report distinguish its status and booked transactions (`topUp`/`bankDirectDebit`). See raw lines 103–178 and 254–268.
- For timed schedules the guide states a 07:00 trigger in the **account's timezone** and gives USD T+2 and EUR next-business-day settlement examples tied to **ET/CET cutoff times**. These are dated timing descriptions, not a universal credit guarantee across account timezones or failed funding/route conditions. Creation can fail for invalid currency, inactive direct-debit configuration/capability, unsigned terms, unavailable route, insufficient access to instrument or duplicate sweep. See raw lines 270–304.

### Detail locators · 2026-09-15

- **Direction, roles, capability, currency and agreement gates:** raw lines 19–38.
- **API create fields, amount exclusivity and threshold schedule:** raw lines 40–99.
- **Weekly USD example and active response:** raw lines 103–178.
- **Dynamic descriptions and fixed-field mismatch:** raw lines 182–225.
- **Customer Area wizard and threshold disagreement:** raw lines 228–252.
- **Tracking, dated cutoffs and creation errors:** raw lines 254–304.

### Related · 2026-09-15

- [[adyen-payouts]]
- [Manage recurring top-ups](https://docs.adyen.com/payouts/payout-service/top-up-balance-accounts/manage-recurring-top-ups)
- [Top-up webhooks](https://docs.adyen.com/payouts/payout-service/top-up-balance-accounts/top-up-webhooks)

## Raw Sources

- [[raw/adyen/docs/payouts/payout-service/top-up-balance-accounts/create-recurring-top-ups/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payouts/payout-service/top-up-balance-accounts/create-recurring-top-ups/2026-09-15|Adyen recurring top-ups — collected 2026-09-15]]
