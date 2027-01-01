---
title: "Top up a balance account on demand | Adyen for Platforms"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/top-up-balance-account/on-demand-top-ups"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/top-up-balance-account/on-demand-top-ups/2026-12-27.md"
  - "adyen/docs/platforms/top-up-balance-account/on-demand-top-ups/2026-09-15.md"
tags: [adyen, platforms, top-ups, checkout-api, direct-debit, balance-accounts]
---

## Overview

The platform initiates a one-off payment funded by the user to increase that user's balance account. Obtain Checkout API credentials, ask Adyen Support to enable on-demand top-ups, accept Standard webhooks and subscribe to Transfer and Transaction webhooks (2026-12-27, lines 21–35).

## Key takeaways

The user needs allowed receiveFromPlatformPayments. Verified bank funding also requires allowed receiveFromTransferInstrument, regional direct-debit compliance and paymentMethod.transferInstrumentId. The bank routes are US ach in USD, SEPA sepadirectdebit in EUR, Canadian eft_directdebit_CA in CAD and UK directdebit_GB in GBP (lines 43–54, 69–72, 93–97).

Use Checkout POST /payments. The guide prohibits initiation through /sessions. Both request tables mark splits required. Include a TopUp split with the amount and destination balance account plus one or more fee splits. Fee amounts can be omitted. Without splits, Adyen books a regular payment to the platform's liable account (lines 74–115, 666–695).

Track credit or failure through webhooks. Authorised alone does not confirm credit (lines 641–664, 1257–1281). For SEPA Direct Debit from a SEPA-zone bank account, the user must first accept a debit mandate once. Each UK BACS top-up requires user confirmations and advance email notice. The guide warns of chargeback risk if notice is not received at least 10 days before the charge and gives a due date two business days after initiation (lines 1283–1315).

> [!warning] Contradiction
> Conflict. The 2026-09-15 guide excluded verified bank accounts outside the SEPA zone, UK and US (lines 31, 41–48, 91–94). The 2026-12-27 guide adds Canada and specifies eft_directdebit_CA in CAD (lines 33, 43–50, 93–97). Both require allowed receiveFromPlatformPayments for either route and additionally allowed receiveFromTransferInstrument for verified bank funding. September expressly required valid verificationStatus for each applicable capability (lines 43–52). December says allowed without repeating the status condition (lines 45–54). This omission does not establish a waiver of verification.
>
> The wiki's 2026-10-18 summary of the September capture ambiguously placed the 10-day condition on filing a chargeback and abbreviated the required UK BACS notice contents. Both captures apply the 10 days to the user's receipt of notice before the charge. The user may file a chargeback if timely notice is missing. For each UK BACS top-up, the platform must email the total debit amount, full due date, recurringDetailReference, platform name, contact phone number and email address. The due date remains two business days after initiation (2026-09-15, lines 776–782, 2026-12-27, lines 1309–1315). The wiki therefore cautions against assuming notice at initiation suffices. Neither passage instructs the platform to make subsequent stored-method payments.
>
> December adds SDK examples for SEPA and revises the Visa SDK examples. Both captures illustrate Checkout test v72 without establishing a production upgrade requirement (2026-09-15, lines 114–153, 211–261, 667–722, 2026-12-27, lines 117–163, 583–639, 697–747, 1195–1255). The one-off payment, split fallback and webhook tracking remain unchanged (2026-09-15, lines 19, 63–76, 95–112, 192–209, 746–748, 2026-12-27, lines 21, 65–78, 98–115, 678–695, 1279–1281).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen]] for Platforms guide describes a manual, one-off **user-funded payment** intended to increase that user's balance-account balance. The funding source is the user's verified bank-account transfer instrument through a supported direct-debit route, or another payment method; a `TopUp` split identifies the balance account to credit. This is neither a platform-liable-to-user internal transfer nor a payout from the balance account to a bank, and an authorized payment response alone is not proof that the balance account was credited. [[adyen-platforms]]

### Eligibility and request route · 2026-09-15

- The page calls for an Adyen for Platforms integration, Checkout API credentials, a server able to accept Standard webhooks plus Transfer and Transaction webhooks, and Support enablement of on-demand top-ups for the platform. For a verified bank transfer instrument, the user's `receiveFromPlatformPayments` and `receiveFromTransferInstrument` capabilities must be **allowed** with **valid** verification status; bank accounts are limited to the SEPA zone, UK or US. For another payment method, the user's `receiveFromPlatformPayments` capability must be allowed and verification-valid. These are route conditions, not evidence that any particular account or payment method is enabled. See raw lines 21–52.
- The one-off top-up uses Checkout POST `/payments`; the page expressly excludes `/sessions` for initiation. For verified bank funding, the method values listed are US `ach` in USD, SEPA `sepadirectdebit` in EUR and UK `directdebit_GB` in GBP, with the user's verified `transferInstrumentId`. The request tables list merchant account, unique reference, return URL, payment method and amount value, with `amount.currency` marked conditionally required for currency conversion. The examples use Checkout test v72 and versioned client libraries; they are request shapes, not current provider acceptance or live booking. See raw lines 63–96 and 114–722.
- To identify the payment as a top-up and direct booking, the `splits` array carries a `TopUp` item with the top-up amount and target balance-account ID, plus fee-type item(s) for transaction fees; fee amounts need not be specified at payment time because they are then unknown. The tables mark `splits` required in the illustrated top-up route, yet also state that **without** `splits` the funds book to the platform liable account and are classified as a regular payment. Do not read the table as saying an omitted array still tops up the user. Defining top-ups separately supports report reconciliation and, for US users as the page states, excludes top-ups from 1099-K revenue filings. See raw lines 54–61, 95–112 and 180–209.

### Outcome and direct-debit warnings · 2026-09-15

- The illustrated `/payments` responses return `resultCode: Authorised`, but the guide directs readers to top-up webhooks for the incoming request's progression from received and authorized to funds added to the balance account, including failure. A request/authorization is not a booked credit; the page provides no proof of a particular live credit, payout or external bank receipt. See raw lines 155–178, 724–748.
- Funding from the user's verified bank account requires regional direct-debit compliance. For SEPA, the user must first accept a debit mandate; the page says acceptance is needed once and offers recommended text. For each UK BACS top-up, the user must confirm that they authorize debiting their bank account to cover negative balances on their balance account, that the bank account is in their name, and that they are the only signatory required to authorize direct debit; an advance email notice must also give the amount, due date, recurring detail reference and platform contact details. The page says users may charge back without notice at least **10 days before a charge**, while it also describes a due date **2 business days after initiation**; these lines must be reconciled in the actual notice/initiation plan, not treated as permission to notify only when initiating. It does not state an equivalent US mandate procedure here. See raw lines 750–795.

### Detail locators · 2026-09-15

- **User-funded purpose, credentials, webhooks, capabilities, geography and Support enablement:** raw lines 15–52.
- **Top-up classification and US reporting statement:** raw lines 54–70.
- **`/payments` versus `/sessions`, bank method/transfer-instrument fields and no-splits liable fallback:** raw lines 72–112.
- **SEPA direct-debit test request/authorization sample:** raw lines 114–178.
- **Other-method fields, split rules and versioned test examples:** raw lines 180–722.
- **Authorized response, top-up status-webhook route and SEPA/UK mandates and notice:** raw lines 724–795.

### Related · 2026-09-15

- [[adyen-platforms]]
- [[adyen-platform-internal-transfers]] — separate balance-account-to-balance-account route

## Raw Sources

- [[raw/adyen/docs/platforms/top-up-balance-account/on-demand-top-ups/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/top-up-balance-account/on-demand-top-ups/2026-09-15|Adyen Platforms on-demand top-up guide — collected 2026-09-15]]
