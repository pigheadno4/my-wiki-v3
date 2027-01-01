---
title: "Adyen Issuing: Create recurring top-ups"
type: source
date_ingested: 2026-10-20
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/add-manage-funds/top-ups/create-recurring-top-ups"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/add-manage-funds/top-ups/create-recurring-top-ups/2026-12-27.md"
  - "adyen/docs/issuing/add-manage-funds/top-ups/create-recurring-top-ups/2026-09-15.md"
tags: [adyen, issuing, balance-accounts, top-ups, direct-debit]
---

## Overview

Adyen Issuing recurring top-ups draw funds from a bank account by direct debit and credit a balance account. The guide covers EUR and USD only and excludes on-demand top-ups. Embedded issuing requires API setup. Only Enterprise issuing supports the Customer Area setup flow (lines 21–23, 37–41, 233).

## Key takeaways

Ensure the source has sufficient funds, subscribe to Configuration, Transfer and Transaction webhooks and verify that the account holder’s receiveFromTransferInstrument capability is active with a valid verificationStatus before attempting a transfer (lines 33–36, 40).

API setup requires the BankAPI Advanced Webservice role and prior Terms of Service acceptance. Use POST /balanceAccounts/{balanceAccountId}/recurringTopUps. Choose either topUpAmount.fixed or topUpAmount.target in minor units. Supplying both fails. Set trigger.threshold. Omitting trigger.schedule enables continuous monitoring (lines 30, 41, 49–57, 73, 81–86, 98–102).

Enterprise Customer Area users need the Balance platform base role and Configure scheduled payouts. Select the balance account under Balances, choose Add a schedule and accept the direct debit terms before submitting (lines 31–32, 233–259).

The API says below the threshold, while the wizard includes equality. The placeholder example uses fixedAmount instead of the table’s fixed (lines 85, 102, 213–219, 249). A trigger creates a transfer record. Track status and execution history separately from settlement (lines 263–282).

> [!warning] Contradiction
> Conflict over threshold equality persists. The API says below and the Customer Area includes equality in both captures (2026-09-15 lines 99, 242 and 2026-12-27 lines 102, 249). Both also show topUpAmount.fixed in the table but topUpAmount.fixedAmount and an outer currency in the placeholder example (2026-09-15 lines 82, 210–216 and 2026-12-27 lines 85, 213–219). The 2026-09-15 guide presented API and Customer Area setup without distinguishing issuing models (lines 35–42, 228–238). The 2026-12-27 guide explicitly limits Customer Area setup to Enterprise issuing and requires Embedded issuing to use the API with prior Terms acceptance, qualifying the general choice at line 45 (lines 37–41, 233). Enterprise setup now uses Balances > Balance accounts > Add a schedule, followed by transfer type and bank account selection, replacing Accounts & balances > Balance accounts > Move funds > Recurring top-up. Schedule history moves from Finance to Balances (2026-09-15 lines 232–238, 263 and 2026-12-27 lines 237–245, 270). Wizard acceptance, currency limits, continuous monitoring and time-based cut-off guidance remain unchanged (2026-09-15 lines 35–38, 95–98, 250–252, 272–275 and 2026-12-27 lines 37–41, 98–101, 257–259, 279–282).

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Adyen Issuing guide configures recurring top-ups for a balance account. A configured schedule triggers outgoing **direct debit requests to a bank-account source** according to amount, frequency and source settings; Adyen then books top-up funds to the balance account. The guide describes configuration and tracking, not evidence that a particular debit settled or a card payment succeeded.

### Key takeaways · 2026-09-15

- Scope and prerequisites: Issuing integration; a top-up source with enough balance; an account holder whose `receiveFromTransferInstrument` capability is active with a valid `verificationStatus`; and Configuration, Transfer and Transaction webhook subscriptions. API setup requires the **BankAPI Advanced Webservice role** and prior Terms of Service acceptance. Customer Area setup lists **Balance platform base role** plus **Configure scheduled payouts**; its wizard handles Terms of Service acceptance. See raw Requirements, lines 23–38.
- The captured page says recurring top-ups support **EUR and USD only** and **do not support on-demand top-ups**. API creation uses `POST /balanceAccounts/{balanceAccountId}/recurringTopUps`; the configuration selects one of `topUpAmount.fixed` or `topUpAmount.target`, with a threshold and optional schedule. Without a schedule, the page says balance is continuously monitored. See raw lines 35–36, 40–99.
- A triggered top-up creates a transfer record. The guide points to Customer Area transfer status, balance-account schedule/history and the Balance Platform Accounting Report; it gives USD and EUR processing and cut-off examples. A created schedule or transfer record alone does not establish final bank receipt. See raw lines 254–275.
- Creation can fail for invalid or mismatched currencies, missing capability or signed Terms of Service, inactive account status, invalid/inaccessible transfer instrument, unavailable route, direct-debit threshold, or duplicate configuration. See raw error table, lines 277–304.

### Source discrepancies · 2026-09-15

> [!warning] Contradiction
> This guide's API threshold description says a top-up triggers when available balance is **below** the threshold (guide raw line 99), while its Customer Area instructions say **less than or equal to** (guide raw line 242). The 2026-11-02-captured [[source-adyen-api-explorer-balanceplatform-latest-post-balanceaccounts-balanceaccountid-recurringtopups|Balance Platform API v2 POST reference]] also says below (API raw line 40). These captured sources do not resolve whether equality triggers a top-up.
- The parameter table names `topUpAmount.fixed` (raw lines 78–83), while the optional placeholder payload uses `topUpAmount.fixedAmount` and an outer `currency` field (raw lines 203–225). Treat that payload as an example, not a resolved schema.
- The example request uses a `balanceplatform-api-beta.adyen.com` `/bcl/v2/` URL (raw line 122), while the page links the endpoint under the latest API Explorer (raw line 46). The snapshot does not establish which version or host to use now.

### Detail locators · 2026-09-15

- API field requiredness, `counterparty.transferInstrumentId` condition, fixed-versus-target selection, schedule values and threshold: [[raw/adyen/docs/issuing/add-manage-funds/top-ups/create-recurring-top-ups/2026-09-15|raw lines 44–99]].
- Example request/response, dynamic description placeholders and Customer Area wizard: [[raw/adyen/docs/issuing/add-manage-funds/top-ups/create-recurring-top-ups/2026-09-15|raw lines 103–252]].
- Tracking, timing and failure codes: [[raw/adyen/docs/issuing/add-manage-funds/top-ups/create-recurring-top-ups/2026-09-15|raw lines 254–304]].

### Related · 2026-09-15

- [[adyen-issuing]] — Issuing balance-platform model and source catalog.
- [[adyen]] — provider context.

## Raw Sources

- [[raw/adyen/docs/issuing/add-manage-funds/top-ups/create-recurring-top-ups/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/add-manage-funds/top-ups/create-recurring-top-ups/2026-09-15|Create recurring top-ups (captured 2026-09-15)]]
