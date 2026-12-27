---
title: "Stripe — Received debits for Treasury for platforms v2"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/moving-money/received-debits"
raw_files:
  - "stripe-treasury-connect-moving-money-received-debits-2026-11-07.md"
tags: [stripe, money-management-v2]
---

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

- [[raw/stripe-treasury-connect-moving-money-received-debits-2026-11-07|treasury/connect/moving-money/received-debits · 2026-11-07]]
