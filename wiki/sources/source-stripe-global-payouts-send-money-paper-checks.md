---
title: "November 2026 Global Payouts paper checks"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/send-money/paper-checks"
raw_files:
  - "stripe-global-payouts-send-money-paper-checks-2026-12-29.md"
  - "stripe-global-payouts-send-money-paper-checks-2026-11-07.md"
tags: [stripe, global-payouts, paper-checks, files-api]
---

## December 29, 2026 · Send payouts by paper check

The December 29, 2026 guide describes sending a USD paper check from a financial account through the `Payout Intents API` or `Outbound Payments API`. Request private preview access from Stripe and confirm that both the money manager’s and recipient’s paper check capabilities are `active` before sending.

- Live requests require a restricted API key with the required permissions. Creating a `PayoutIntent` requires `Money Management Payout Intents: Write` (lines 13–15). Before saving the destination, request paper check capabilities on both accounts through `Update Account`. Submit each account’s requirements separately from the printed payee name and US mailing address. Create an `OutboundSetupIntent` with `check_send` and `usage_intent=payment`. Its `succeeded` status establishes successful setup. Reuse the returned `payout_method.id` (lines 19–61).
- For setup, use the recipient ID in `Stripe-Context`, prefixed by the connected account ID and `/` for a connected account’s recipient. For payment, use the connected account ID alone or omit the header for the platform. For a Files upload, use the sending financial account’s connected owner ID in `Stripe-Account` or omit it for the platform (lines 36, 74, 144–156).

November 7, 2026 documented only `OutboundPayment` and required the connected owner’s `Stripe-Account` on uploads without explaining platform uploads (lines 7–17, 85–97). December 29, 2026 adds the `PayoutIntent` route, private preview access, capability requests and activation checks, explicit platform header omissions, tracking and sandbox outcomes (lines 7–30, 65–109, 146–156, 222–244). Both retain USD checks, reusable US destinations, a 35-character payee limit, a 30-character signature limit and PDF limits of 5 standard or 50 priority pages (November lines 9–23, 47–53, 85, December lines 9–13, 34–36, 61–72, 144). The v2 examples move from `2026-10-28.preview` to `2026-12-16.preview` (November lines 28, 58, 102, December lines 41, 83, 116, 163, 195).

Evidence — [[raw/stripe-global-payouts-send-money-paper-checks-2026-12-29|Send payouts by paper check, December 29]] · Lines 7–15 cover preview access and API key permissions, 19–30 cover account capabilities, 32–74 cover setup and sending context, 76–140 show both payment routes, 142–220 cover attachments, 222–234 cover tracking and 236–244 list sandbox signatures.

Related — [[stripe]] · [[stripe-global-payouts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Global Payouts paper checks

The November 7, 2026 guide sends a USD paper check from a financial account through the v2 Outbound Payments API. It calls for a restricted API key with the required permissions for live requests. Its OutboundSetupIntent and OutboundPayment samples use `Stripe-Version: 2026-10-28.preview` (raw lines 5–13, 25–29, 55–58 and 99–102).

### Save and use a check destination

- Create an OutboundSetupIntent with `payout_method_data.type=check_send`. Use the recipient Account ID as `Stripe-Context`, or the connected Account ID followed by `/` and the recipient Account ID when the recipient belongs to a connected account. Provide a US mailing address with `line1`, `city`, `state`, `postal_code` and `country=US`. The printed `payee_name` is required and limited to 35 characters. Save the returned `payout_method.id` for reuse. A recipient can have more than one check destination (raw lines 15–47).
- Create an OutboundPayment with the saved `chksend_…` as `to.payout_method`. Set `to.payout_method_options.check_send.signature` to a signature of at most 30 characters. `memo` and `shipping_speed` are optional. Stripe prints the signature and memo on the check (raw lines 49–81).

### Add attachments to a paper check

Attachments must be PDF and are limited to five pages with standard shipping or 50 with priority shipping. In the guide's separate Files v1 request, upload with `purpose=check_send_attachment` and put the ID of the connected account that owns the financial account in `Stripe-Account`. This upload sample has no explicit Stripe-Version header. Pass the returned File ID as `to.payout_method_options.check_send.attachment_file` on the OutboundPayment. The guide leaves the upload path for a financial account without a connected owner open (raw lines 83–126).

The paper-check guide specifies `check_send_attachment` (raw lines 85–97). The same-date generic [[raw/stripe-api-files-create-2026-11-07|Files Create capture]] omits it from its published `purpose` enum (companion raw lines 48–94). The captures leave version, entitlement and runtime acceptance unresolved. The check request samples show no dispatch or physical delivery result.

## Related Pages

- [[stripe]] and [[stripe-index#Money Management Outbound Payments API (v2)|Money Management v2 Outbound Payments index]]
- [[source-stripe-api-v2-money-management-outbound-payments-create#Required request objects and destination defaults|Outbound Payment Create request reference]]
- [[source-stripe-api-files-create#Purpose and optional File Link|Files Create purpose reference]]

## Raw Sources

- [[raw/stripe-global-payouts-send-money-paper-checks-2026-12-29|December 29, 2026 · Send payouts by paper check]]

- [[raw/stripe-global-payouts-send-money-paper-checks-2026-11-07|November 2026 paper-check guide]]
