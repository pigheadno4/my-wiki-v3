---
title: "Stripe — Treasury for platforms v2 payments to third parties and separately owned financial accounts"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/moving-money/out-of/outbound-payments"
raw_files:
  - "stripe-treasury-connect-moving-money-out-of-outbound-payments-2026-11-07.md"
tags: [stripe, money-management-v2]
---

## Overview

The November 7, 2026 Treasury for platforms guide compared private-preview Payout Intents with single-attempt Outbound Payments for sending money from platform and connected account financial accounts to third parties or other owners. Its v2 examples used `2026-10-28.preview` and covered sender context, scheduling, failure recovery, regional payment networks and recipient verification (L5–L33, L65–L77, L266–L274, L615–L682).

## Key takeaways and detail locators

- The guide covered payments in either direction between a platform and its connected accounts, between different connected accounts under the same platform, and from either kind of sender to a third party. It directed same-owner movements to OutboundTransfers (L5–L16, L266–L326).
- Third-party payments required onboarding a recipient-configured connected account, obtaining its account and payout method IDs, checking active capabilities for the relevant networks and identifying the sending financial account. GBP payments to UK bank accounts required Confirmation of Payee on the payout method (L35–L45, L328–L336).
- Payout Intents required separate private-preview access and eligibility confirmation for the platform and sending connected accounts. The guide used `Stripe-Context` for connected account senders and omitted it for platform senders. The separately owned financial account examples used Outbound Payments (L22–L31, L47–L55, L67–L77, L266–L326).
- Payout Intents supported fee and FX review, manual or automatic confirmation and a choice of preferred networks from which Stripe selected a network. Requested or regulatory confirmation produced `requires_action` with `next_action.type` set to `confirm`. An expired FX lock required refreshing the quote, reviewing the revised amounts and fees, and confirming again (L24–L32, L67–L69, L153–L176).
- For scheduling, the guide required omitting `confirmation_method` and setting `schedule_options.execute_on` between tomorrow and 180 days ahead. Payouts requiring confirmation were ineligible. Scheduled intents stayed `pending` until 09:00 in the sender’s local time zone on the send date and could be updated before that date. Stripe reserved no funds. Insufficient funds on that date required adding funds and creating a new intent (L143–L151).
- Stripe did not automatically retry or reroute failed or returned payouts. The `requires_action` event distinguished confirmation from `handle_failure`. An unscheduled intent could be updated, reconfirmed for another attempt or canceled. After an update, `pending` meant a new attempt had started, while `requires_action` with `confirm` required review and confirmation. A failed scheduled payout always required a new intent (L33, L185–L215).
- Outbound Payments sent one attempt immediately upon creation and did not support scheduling. A `failed` or `returned` payment required a new OutboundPayment to retry. The guide used `transaction_purpose` for ACH payroll through Payout Intents and `purpose` for payroll through Outbound Payments (L27–L33, L103–L107, L123–L130, L361).
- The GBP table estimated immediate arrival for separately owned financial accounts and UK Faster Payments. The EUR private-preview table covered connected account senders in the 21 markets listed at L244 and estimated immediate arrival for separately owned financial accounts and SEPA Instant, or typically one business day for SEPA. Both tables estimated 1–7 days for external FX recipients, depending on country. FPS and both SEPA options listed `bank_accounts.local` (L233–L252).
- The entire US USD table was private preview. It estimated immediate arrival for separately owned financial accounts and push-to-card, typically 2–3 business days for ACH, typically one business day for wire and seconds to minutes for RTP. ACH listed `bank_accounts.local`, wire `bank_accounts.wire` and RTP `bank_accounts.instant`. Push-to-card and RTP also carried individual private-preview labels (L254–L264).
- Wire, push-to-card and RTP payments were irreversible. Stripe selected FedWire or CHIPS for wires. Push-to-card required an outbound-eligible US-issued debit card and used Visa Direct or Mastercard Send. RTP required a separate access request to `treasury-support@stripe.com`, a domestic US bank account and `instant` in the payout method’s `available_payout_speeds` before requesting `delivery_options.speed` set to `instant` (L363–L365, L393–L399, L443–L458, L479–L486).

> [!warning] Contradiction
> The US USD table listed the push-to-card recipient capability as `card`, while the setup instructions and request body used `cards`. The guide did not resolve which spelling applied (L263, L399–L413).

- Cross-border Outbound Payments to external bank accounts required contacting `treasury-support@stripe.com` for access. The guide described cross-border transfers between financial accounts as enabled by default. It linked country-specific currencies, minimum amounts and recipient payout methods separately (L488–L497).
- An OutboundPaymentQuote previewed estimated fees, the exchange rate and payout amounts. The FX quote lasted five minutes and required replacement if the payment was not created within that window. Including the quote in the payment acknowledged the fees (L497–L521, L586–L612).
- The intra-EU private preview covered the markets listed at L616. It required Verification of Payee through Recipient Verifications even for same-currency payouts. The response supplied an ID, expiration and verification details. A partial match or mismatch required acknowledgment before payment creation. The EUR-to-EUR example included both the verification ID and the quote ID. The guide linked separate testing instructions for simulating success and failure (L615–L630, L649–L682).

> [!warning] Contradiction
> For US ACH payroll, the [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments|mixed-version guide]] uses `transaction_purpose` for v2 OutboundPayments on legacy v1 integrations. The v2 guide uses `transaction_purpose` for Payout Intents and `purpose` for Outbound Payments. The November 7, 2026 captures leave the applicable OutboundPayment field unresolved.

## Related

- [[stripe]]
- [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-treasury-connect-moving-money-out-of-outbound-payments-2026-11-07|treasury/connect/moving-money/out-of/outbound-payments · 2026-11-07]]
