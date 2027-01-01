---
title: "Stripe — Treasury for platforms v2 payments to third parties and separately owned financial accounts"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/moving-money/out-of/outbound-payments"
raw_files:
  - "stripe-treasury-connect-moving-money-out-of-outbound-payments-2026-12-29.md"
  - "stripe-treasury-connect-moving-money-out-of-outbound-payments-2026-11-07.md"
tags: [stripe, money-management-v2]
---

## December 29, 2026 · Send money to recipients and financial accounts you don't own

Stripe’s December 29, 2026 Treasury for platforms guide adds US private-preview paper checks for both `PayoutIntent` and `OutboundPayment`. It also revises the US recipient capability table and documents how to stop and replace a mailed `OutboundPayment` check.

- For third-party payouts, onboard the recipient, verify active network capabilities and obtain the recipient, payout method and sending financial account IDs. Separately gated private-preview `PayoutIntent` supports review, scheduling and failure handling. Use an immediate, single-attempt `OutboundPayment` for separately owned financial accounts and `OutboundTransfer` for same-owner movements (L5–46, L389–459).
- Request Check Send access from Stripe and verify active `configuration.money_manager.capabilities.outbound_payments.paper_checks` on the sending financial account owner and `configuration.recipient.capabilities.paper_checks` on the recipient. Create a reusable `check_send` method with an `OutboundSetupIntent` for `payment`, a US mailing address and a payee name of up to 35 characters. Setup uses recipient context, prefixed by the connected account ID and a slash where applicable. Payment uses only the sending connected account ID in `Stripe-Context`, or omits it for a platform sender. Supply a signature of up to 30 characters and an optional memo of up to 100. PDF attachments allow 5 pages for standard shipping or 50 for priority. Upload with `purpose` set to `check_send_attachment` and use `Stripe-Account` only for a connected account sender (L148–243, L809–902).
- For `OutboundPayment` checks, standard USPS delivery takes 3–5 business days with a 10:59pm ET cutoff for shipment by the end of the next business day. Priority FedEx has a 1pm ET cutoff for same-day shipment and next-business-morning delivery, excluding P.O. boxes. Undeliverable checks fail with `check_undeliverable` once received at the return address. Checks expire after 90 days and fail with `check_expired`. After mailing and before deposit, cancel only while `processing` and `cancelable` is `true`. Confirm `canceled` before replacing the check. Stripe emits `v2.money_management.outbound_payment.canceled` and does not automatically reissue it (L934–957).

> [!warning] Contradiction
> The November 7, 2026 mixed-version guide was previously recorded as specifying `transaction_purpose` for US ACH payroll on v2 `OutboundPayment` requests in legacy v1 integrations. This v2 guide still specifies `purpose` for `OutboundPayment` and `transaction_purpose` for `PayoutIntent` (December 29, L98–124, L484). The December capture does not resolve the legacy integration’s field choice.

On November 7, 2026, the US private-preview table listed `bank_accounts.wire`, `card` and `bank_accounts.instant`, while push-to-card setup requested `cards` (L254–264, L399–413). On December 29, 2026, the table lists `bank_accounts.fedwire`, `cards` and `bank_accounts.rtp`, agreeing with card setup, and adds `paper_checks` with estimated arrival in 1–5 business days (L376–387, L522–538). Both APIs now have US check instructions (L148–273, L809–966). The v2 examples moved from `2026-10-28.preview` to `2026-12-16.preview` (November L74–77, December L69–72). Wire requests still use `delivery_options.bank_account` set to `wire`, and RTP still requires checking for `instant` in `available_payout_speeds` before requesting `instant` speed (November L386–393, L445–458, December L509–516, L568–581).

Evidence — [[raw/stripe-treasury-connect-moving-money-out-of-outbound-payments-2026-12-29|Send money to recipients and financial accounts you don't own, December 29]] · December 29, 2026, L18–46 for API choice and access, L138–273 for scheduling and PayoutIntent checks, L307–349 for recovery, L376–387 for US capabilities, L809–957 for OutboundPayment checks and stop payments.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-treasury-connect-moving-money-out-of-outbound-payments-2026-12-29|December 29, 2026 · Send money to recipients and financial accounts you don't own]]

- [[raw/stripe-treasury-connect-moving-money-out-of-outbound-payments-2026-11-07|treasury/connect/moving-money/out-of/outbound-payments · 2026-11-07]]
