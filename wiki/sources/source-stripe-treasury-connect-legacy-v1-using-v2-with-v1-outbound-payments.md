---
title: "Stripe — Using v2 OutboundPayments with legacy Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1/outbound-payments"
raw_files:
  - "stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments-2026-12-29.md"
  - "stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## December 29, 2026 · Moving money using OutboundPayment v2 objects

Existing Stripe Treasury for platforms v1 integrations can use v2 `OutboundPayment` objects to send money from financial accounts to third parties. The December 29, 2026 guide uses `2026-12-16.preview` examples and warns against building new v1 integrations (L5–15, L149–168).

- Obtain the funding FinancialAccount ID through v1 and verify the recipient’s desired payout capability through Accounts v2. Supply both currencies, the recipient and the amount in minor units. Omitting `to.payout_method` selects the recipient’s default for that currency. Both sending and receiving limits apply (L21–30, L136–147, L416–474). Domestic US RTP requires `rtp` in `to.payout_method_options.bank_account.preferred_networks`, active recipient `bank_accounts.rtp` and bank support that cannot be checked in advance. The US sending range is 0.01–1,000,000 USD. The guide suggests ACH or wire after an RTP creation error (L170–202, L426–434, L605–607).
- For private-preview US paper checks, request capabilities on the funding account’s money manager and the recipient before creating a reusable `check_send` method with `usage_intent=payment`. Address each account’s requirements and confirm both capabilities are `active` before sending. For connected-account payments, use connected-account/recipient context for setup, connected-account context alone for payment and the owning connected account’s `Stripe-Account` for PDF upload. For platform payments, use the recipient ID alone for setup and omit the respective payment and upload headers (L242–301, L332–346).

Cancellation requires `cancelable=true`. Network submission closes that option. Failure or cancellation restores pending funds, `posted` confirms departure without guaranteeing receipt, and `returned` credits funds separately (L216–226, L674–685). Full-access live keys do not work with `/v2/money_management/`. The guide specifies Financial Accounts read access and Payout Methods and Outbound Payments write access. Test credentials are sandbox-only (L721–736).

> [!warning] Contradiction
> For financial accounts on the same platform under different connected accounts, the guide names `destination_payment_method_data` and requires form encoding, but its preview request sends JSON with `from.financial_account` and `to.recipient`. The commented structure alone describes creator IP collection, user-presence handling and creation-only metadata. The request formats remain unresolved. Use `OutboundTransfer` within the same connected account (L609–671).

> [!warning] Contradiction
> The November 7 wiki comparison recorded `purpose` for Outbound Payments in the separate v2 guide. This mixed-version guide still specifies `to.payout_method_options.bank_account.preferred_network_options.ach.transaction_purpose=payroll` with `ach` selected for US ACH payroll. The December capture does not resolve the cross-guide difference (November 7 L517–519, December 29 L587–589).

November 7, 2026 used `2026-10-28.preview`, described RTP routing and fallback, and began private-preview check setup by saving the destination (L147–165, L210–252, L535–537). December 29, 2026 uses `2026-12-16.preview`, adds domestic US RTP submission and limits, and requires requesting both check capabilities before setup and verifying activation before sending. It distinguishes platform and connected-account headers, including when to omit `Stripe-Account` for attachments (L149–202, L242–301, L334–346, L432, L605–607). Receiving tables add country rows and wire-specific minima for Chile, Ghana and Laos. Madagascar’s minimum remains 132,300 MGA, but the displayed API value changes from `13230000` to `132300` (November L393–515, December L445–585). The US sandbox example `000666666662` changes from `pending` to `processing` for OutboundPayments and OutboundTransfers, resolving the OutboundPayment discrepancy with the unchanged starting state. PayoutIntents remain `processing` (November L186, L1756, December L222, L1969).

Evidence — [[raw/stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments-2026-12-29|Moving money using OutboundPayment v2 objects, December 29]] · L170–202 for RTP submission, L242–301 and L332–346 for check capabilities and account headers, L416–585 for amount limits, L609–671 for financial-account request formats and L1960–1970 for US sandbox outcomes.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments-2026-12-29|December 29, 2026 · Moving money using OutboundPayment v2 objects]]

- [[raw/stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments-2026-11-07|treasury/connect/legacy/v1/using-v2-with-v1/outbound-payments · 2026-11-07]]
