---
title: "Stripe — Using v2 OutboundPayments with legacy Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1/outbound-payments"
raw_files:
  - "stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described how existing Treasury for platforms v1 integrations could use v2 OutboundPayments to send funds from financial accounts to third parties. It warned against building new v1 integrations and showed requests using `2026-10-28.preview` (L5–L15, L147–L165).

## Key takeaways and detail locators

- The guide directed platforms to obtain the funding FinancialAccount ID through v1 and verify that the recipient’s desired payout capability was `active` through Accounts v2. The optional payout method lookup used `Stripe-Context` with the connected account ID followed by `/` and the recipient ID. The recipient owned the payout methods (L21–L28, L121–L129).
- The general creation request supplied the source financial account and currency, recipient ID, amount in minor units and payout currency. Omitting `to.payout_method` selected the recipient’s default method for that currency (L134–L165).
- For payments over the `stripe` network between financial accounts, the accounts had to belong to the same platform and different connected accounts. The guide directed transfers within one connected account to `OutboundTransfer` (L13, L539–L541).

> [!warning] Contradiction
> The financial-account instructions named `destination_payment_method_data`, but the preview curl example sent JSON with `from.financial_account` and `to.recipient`. The next passage required form encoding and illustrated a different structure with a top-level `financial_account` and `destination_payment_method_data` (L541–L579). Only the commented example specified collecting the creator’s IP for risk and compliance, passing the user’s IP with `end_user_details.present=true` when acting for a user, setting `present=false` when acting for oneself, and setting metadata only at creation (L587–L601). The guide did not reconcile these request formats.

- During `processing`, funds remained in `outbound_pending`. Cancellation depended on `cancelable` being true. Network submission made it false and subsequent cancellation attempts returned an error. Failure or cancellation voided the pending transaction and restored the funds (L186–L188, L604–L615).
- `posted` meant funds had left the financial account without guaranteeing receipt. A `returned` payout credited funds back in a separate transaction. Returns typically took 2–3 business days and could take longer depending on the recipient country (L189–L194).
- The introduction estimated 1–2 business days for ACH (L15). The timing table separately estimated 2–3 business days for US standard payouts, one business day for US wires, immediate delivery for US instant card payouts and typically 1–7 days for standard payouts in eligible countries outside the US (L523–L529). Wire routing numbers could differ from ACH. RTP used ACH routing numbers but depended on bank support (L531–L537).
- For US ACH payroll, the guide required the originator to identify payroll explicitly by selecting `ach` in `preferred_networks` and setting `preferred_network_options.ach.transaction_purpose` to `payroll` under `to.payout_method_options.bank_account` (L517–L519).
- Payouts had to satisfy both sending and receiving limits. US USD limits started at 0.01 and topped out at 10 million for wires, 1 million for standard payouts and private-preview checks, and 9,999 for instant cards. UK standard limits were 0.01–1 million in GBP, EUR or USD, with GBP instant cards limited to 0.01–9,999 (L365–L391). Receiving maxima and minima appear at L393–L414 and L416–L515. Unlisted receiving currencies had no receiving maximum, though sending limits still applied (L397).
- US paper checks were in private preview. The guide required a `check_send` payout method created in the recipient’s context, a US mailing address, a payee name of at most 35 characters and a sender signature of at most 30 characters. For a recipient belonging to a connected account, the context included both IDs (L210–L222, L246–L252). PDF attachments were limited to 5 pages for standard shipping or 50 for priority. Uploads required `purpose=check_send_attachment` and `Stripe-Account` set to the connected account that owned the financial account (L282–L296).
- The check timing table listed shipping options of 1–2 or 3–5 business days, a 90-calendar-day deposit window and movement of funds about two hours after deposit. Delivery tracking appeared under `tracking_details.check_send` (L196–L208, L528).
- Sandbox testing required enabling Issuing and Treasury for platforms, creating a connected account, enabling OutboundPayments and funding the sandbox financial account. Sandbox keys operated only on that sandbox’s objects. The guide said full-access live secret keys did not work with `/v2/money_management/` in live mode. Live requests required a restricted key with Money Management Financial Accounts read access and Payout Methods and Outbound Payments write access (L641–L666).
- Country-specific bank credentials simulated outcomes in the sandbox only (L666–L679, L680–L1779). US examples distinguished success, return, failure, a blocked method and unsupported instant delivery (L1747–L1757). The three permitted sandbox check signatures simulated success, expiry or undeliverability. Other signatures produced an error (L1781–L1789). These examples established neither live eligibility nor successful live execution.

> [!warning] Contradiction
> The general status table identified `processing` as the starting state and omitted `pending` (L180–L190). The US sandbox example for account `000666666662` said OutboundPayments and OutboundTransfers remained in `pending`, while PayoutIntents remained in `processing` (L1756). The guide did not explain the difference.

> [!warning] Contradiction
> For US ACH payroll, the mixed-version guide uses `transaction_purpose` for v2 OutboundPayments on legacy v1 integrations. The [[source-stripe-treasury-connect-moving-money-out-of-outbound-payments|v2 guide]] uses `transaction_purpose` for Payout Intents and `purpose` for Outbound Payments. The November 7, 2026 captures leave the applicable OutboundPayment field unresolved.

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments-2026-11-07|treasury/connect/legacy/v1/using-v2-with-v1/outbound-payments · 2026-11-07]]
