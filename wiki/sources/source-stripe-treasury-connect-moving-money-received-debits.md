---
title: "Stripe — Received debits for Treasury for platforms v2"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/moving-money/received-debits"
raw_files:
  - "stripe-treasury-connect-moving-money-received-debits-2026-12-29.md"
  - "stripe-treasury-connect-moving-money-received-debits-2026-11-07.md"
tags: [stripe, money-management-v2]
---

## December 29, 2026 · Received debits

Platforms can control external ACH pulls from US storage financial accounts, manage spending mandates and monitor third-party debits on connected accounts. Stripe’s December 29, 2026 guide uses `2026-12-16.preview` examples and distinguishes ACH, Bacs and SEPA authorization, cancellation and dispute rules.

- Request `money_manager.capabilities.received_debits.bank_accounts` when creating or updating the connected account and complete Stripe’s requirements. Request US ACH access separately and contact support for UK Bacs or Eurozone-only SEPA access (L14–L27).
- US ACH settings are in public preview on `storage` accounts and appear only when the account has requested USD. After eligibility checks, disabling ACH blocks even mandated debits. ACH defaults to enabled with optional mandates. Before requiring mandates, create one per expected originator using its exact 10-character alphanumeric Company ID, including leading zeros, and the financial address. Only one active mandate per pair is allowed. A matching mandate’s configured limit overrides the account limit in either direction. Otherwise the account limit applies, then the 50,000 USD default. Configured limits accept integer cents up to 500,000 USD per debit (L29–L92).
- Only ACH mandates can be created or updated through the API. Canceling one takes effect immediately but leaves optional unmatched pulls possible. In private preview Stripe creates Bacs mandates on UK authorization and SEPA mandates on first collection. Cancellation blocks future pulls and rejects only still-cancelable associated debits. Individual scheduled pulls cannot be canceled separately. Wait for `spending_mandate.canceled` after Bacs scheme confirmation or Stripe’s SEPA completion. Canceled mandates cannot be reactivated. For Bacs, loss or removal of a required capability triggers automatic cancellation only if still inactive after 30 days, or five minutes in a sandbox (L86–L92, L119–L156, L171–L189, L371).

On November 7, 2026, `2026-10-28.preview` examples used `ReceivedDebitMandate` and `Stripe-Account` for GB mandates. The guide described one day before scheduling, cancellation while scheduled and a `DebitDispute` window in `dispute_details.dispute_window_closes_at` (L26–L43, L67–L84, L194–L210). On December 29, 2026, `2026-12-16.preview` examples use `SpendingMandate` and `Stripe-Context`. The guide adds US ACH controls and SEPA, limits rejection to still-cancelable Bacs or SEPA debits without repeating the one-day assurance, and gives network-specific `Dispute` rules. Bacs GBP initiation still requires support, with legacy `DebitDispute` tracking now explicit (L14–L33, L86–L100, L146–L166, L171–L189, L279–L329).

Evidence — [[raw/stripe-treasury-connect-moving-money-received-debits-2026-12-29|Received debits, December 29]] · December 29, 2026 L55–L84 for ACH precedence and failure reasons, L121–L156 for mandate updates and scheme creation, L204–L270 for bank credentials and `spending_mandate` filtering, L279–L359 for dispute deadlines and credits, L361–L401 for sandbox simulations and L403–L429 for signature verification and event outcomes.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Treasury for platforms v2 guide described how platforms could manage third-party debit authorizations for connected accounts, monitor funds pulled from financial accounts, dispute received debits and simulate them in a sandbox. Its API examples used `2026-10-28.preview` (L7–L24, L26–L43, L130–L142, L194–L210, L235–L256).

## Key takeaways and detail locators

- The guide covered Issuing card spending, ACH and direct debit pulls into external accounts, and top-ups from a platform’s financial account into its own Stripe payments balance. ACH was US-only with access by request. UK direct debit access required contacting support (L9–L20).
- For ACH or Bacs direct debits, platforms had to request `money_manager.capabilities.received_debits.bank_accounts` when creating or updating the connected account and complete any requirements Stripe returned (L22–L24).
- Mandate management was scoped to GB. After a third party established authorization, Stripe created a `ReceivedDebitMandate` and sent a creation event. Platforms could use the event’s mandate ID to review the originator. Mandate calls on behalf of a connected account required its ID in `Stripe-Account` (L26–L43, L77–L97).
- The guide allowed one day after the third party initiated a debit to cancel the mandate before scheduling. It also said the owner could end authorization at any time and that cancellation while a debit was still `scheduled` prevented completion. A scheduled debit could not be canceled or declined individually. Further debits required new authorization. Cancellation moved through `pending_cancellation` to `canceled`, confirmed by webhook (L43, L67–L84).
- Subsequent authorized debits automatically entered `scheduled`. `settles_at` indicated expected arrival, after which the debit could succeed or fail. The webhook table also described returns after success and scoped `received_debit.pending` and `received_debit.canceled` to Issuing card spending (L67, L268–L285).
- Monitoring covered GB and the US. Platforms could retrieve debits by ID and filter lists by creation date. UK users could also filter by `received_debit_mandate`. Debit, dispute and sandbox helper examples used `Stripe-Context` (L130–L142, L183–L191, L200–L232, L243–L247).
- To initiate an eligible dispute, the guide directed platforms to create a `DebitDispute` within the window given by `dispute_details.dispute_window_closes_at`. Bacs GBP direct debit disputes required contacting support because the Debit Disputes API did not support them (L194–L210).
- Third parties initiated real direct debits against financial addresses, so platforms could not create them through the API in live mode. The sandbox helper’s `accepted` response confirmed simulation acceptance. Insufficient funds could trigger a test failure. For simulated Bacs GBP debits, the helper also created a mandate and the guide described approximately five minutes in `scheduled` before success (L235–L265).

## Related

- [[stripe]]
- [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-treasury-connect-moving-money-received-debits-2026-12-29|December 29, 2026 · Received debits]]

- [[raw/stripe-treasury-connect-moving-money-received-debits-2026-11-07|treasury/connect/moving-money/received-debits · 2026-11-07]]
