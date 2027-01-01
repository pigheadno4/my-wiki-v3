---
title: "Scheduled balance-account top-ups | Adyen for Platforms"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/top-up-balance-account/scheduled-top-ups"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/top-up-balance-account/scheduled-top-ups/2026-12-27.md"
  - "adyen/docs/platforms/top-up-balance-account/scheduled-top-ups/2026-09-15.md"
tags: [adyen, platforms, top-ups, sweeps, direct-debit, balance-accounts]
---

## Overview

Adyen for Platforms lets a platform configure a pull sweep on a user's balance account. When the configured conditions are met, Adyen initiates a direct-debit top-up request from the user's verified transfer instrument. The guide discusses fixed schedules and available-balance thresholds. Its worked example uses a threshold (2026-12-27, lines 19–26, 43–61, 78–109).

## Key takeaways

The platform needs Support enablement, Configuration API credentials and subscriptions to Configuration, Transfer and Transaction webhooks. The user needs receiveFromTransferInstrument. Support is limited to account holders with verified bank accounts in the EU, Canada, UK or US, using SEPA, EFT direct debit, BACS or ACH respectively (2026-12-27, lines 32–39).

POST /balanceAccounts/{balanceAccountId}/sweeps identifies the destination. The threshold procedure requires counterparty.transferInstrumentId linked to the account holder's legal entity, counterparty.merchantAccount, a currency matching a balance, schedule.type set to balance, type set to pull, triggerAmount and sweepAmount. The test example configures a EUR 1,000 request if the available balance drops below EUR 5,000 (2026-12-27, lines 65–109).

Record the returned sweep ID. Sweeps default to active. PATCH /balanceAccounts/{balanceAccountId}/sweeps/{sweepId} changes status. The balancePlatform.balanceAccountSweep.created webhook confirms creation only. Transfer and Transaction webhooks track subsequent funding or failure. The platform can also view the resulting transfer in the Customer Area (2026-12-27, lines 57–61, 505–542).

> [!warning] Contradiction
> Conflict in documented geographic eligibility. The 2026-09-15 guide limited scheduled top-ups to account holders with verified bank accounts in the EU, UK and US over SEPA, BACS and ACH (line 36). The 2026-12-27 guide adds Canada and EFT direct debit (line 38). The earlier three-market restriction is historical. The captures establish neither the effective date of Canadian support nor individual eligibility. Platform enablement, Configuration API credentials, webhook subscriptions and the user's capability remain required (2026-09-15, lines 30–37 and 2026-12-27, lines 32–39).
>
> The 2026-10-18 wiki summary overstated the September instruction by saying a sweep draws funds when its condition is evaluated. Both guides distinguish evaluation from meeting the condition. In the example, the available balance must drop below EUR 5,000 before Adyen initiates a EUR 1,000 request from the verified transfer instrument. The transfer can fail, so maintaining a minimum balance is not guaranteed (2026-09-15, lines 41–59, 70–107, 498 and 2026-12-27, lines 43–61, 72–109, 540).
>
> The threshold POST, default active status, PATCH route and distinction between sweep creation and subsequent funding remain unchanged (2026-09-15, lines 63–107, 463–500 and 2026-12-27, lines 65–109, 505–542). December replaces single-version SDK labels with newer versions marked “to latest” and changes example service names. The wiki identifies apparent syntax problems in several December examples, including parentheses in the Java service name and Python accessor (2026-09-15, lines 112, 148–149, 351, 381 and 2026-12-27, lines 114, 157–158, 388, 418). These examples establish neither tested SDK compatibility nor a change to the HTTP operation.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] for Platforms guide describes a **pull sweep** configured on a user's balance account to trigger an incoming top-up request from a verified transfer instrument when sweep conditions are met. Its worked Configuration API example uses a **balance threshold**, although the introduction also mentions fixed timing as a possible condition. Sweep creation is a configuration event; later Transfer and Transaction webhooks track whether a triggered request adds funds. It is distinct from an on-demand Checkout top-up or an internal balance-account transfer. [[adyen-platforms]]

### Key takeaways · 2026-09-15

- **Eligibility and setup.** The guide requires Adyen for Platforms, Configuration API credentials, Configuration/Transfer/Transaction webhook subscriptions, and the user's `receiveFromTransferInstrument` capability. It says scheduled top-ups are supported only for account holders with **verified bank accounts in the EU, UK or US**, over corresponding **SEPA, BACS or ACH** standard debit rails. Support must enable scheduled top-ups for the platform. These snapshot requirements do not prove a specific account, bank, region, rail, currency or mandate is currently eligible; this page does not detail direct-debit mandates or return rights. [Raw: Requirements, lines 26–37]
- **Pull sweep identity and conditions.** A sweep is a configuration on the **user's balance account**. For a scheduled top-up, `type: pull` draws from the specified source transfer instrument into that balance account when its condition is evaluated. The page describes pre-defined timing and/or available-balance thresholds conceptually; the worked request sets `schedule.type: balance` and a `triggerAmount`, not a cron schedule. Its EUR 5,000 threshold and EUR 1,000 sweep amount are illustrative. A trigger starts an incoming transfer request; it is not itself booked credit. [Raw: Sweeps and How it works, lines 39–59; Create a pull sweep, lines 63–107]
- **Configuration request.** POST `/balanceAccounts/{balanceAccountId}/sweeps` names the destination balance account in the path. The field table marks source `counterparty.transferInstrumentId`, `counterparty.merchantAccount`, currency, `schedule.type`, `type`, `triggerAmount` and `sweepAmount` required for this illustrated route. The transfer instrument must link to the account holder's legal entity. The table describes the merchant account as another source-of-funds identifier; do not infer exact external debit mechanics from those two field labels alone. The test snippets use versioned client libraries and are example payloads, not a validated live operation. [Raw: lines 61–74, 76–461]
- **Creation versus transfer.** The response returns a sweep ID and says new sweeps default to **active**; status can be updated with PATCH `/balanceAccounts/{balanceAccountId}/sweeps/{sweepId}`. The `balancePlatform.balanceAccountSweep.created` webhook reports successful sweep creation. Only when conditions are later met does Adyen initiate an incoming top-up transfer; the linked top-up-webhook route tracks received, authorized, funds-added and failure states. Neither an active sweep nor a creation webhook establishes a successful direct debit, booked user balance, payout or bank receipt. [Raw: lines 463–500]

### Detail locators · 2026-09-15

- Raw `Requirements` (lines 26–37): API, webhook, capability, verified-bank geography/rails and Support-enable gates.
- Raw `Sweeps` and `How it works` (lines 39–59): pull direction, timing/amount concepts and distinction between configuration and triggered transfer.
- Raw `Create a pull sweep` (lines 61–461): required fields and threshold-based test request; library versions are pinned in examples.
- Raw response and webhook route (lines 463–505): default active status, PATCH status, creation webhook and later top-up event navigation.

### Related · 2026-09-15

- [[adyen-platforms]] — platform/user balance-account context
- [[source-adyen-docs-platforms-top-up-balance-account-top-up-webhooks]] — later scheduled top-up transfer and transaction states
- [[source-adyen-docs-platforms-top-up-balance-account-on-demand-top-ups]] — separate one-off Checkout funding route

## Raw Sources

- [[raw/adyen/docs/platforms/top-up-balance-account/scheduled-top-ups/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/top-up-balance-account/scheduled-top-ups/2026-09-15|Adyen Platforms scheduled top-ups — collected 2026-09-15]]
