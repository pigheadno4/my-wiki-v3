---
title: "Stripe — Radar Sessions (Provide Additional Fraud Data)"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/radar-session"
raw_files:
  - "stripe-changelog-dahlia-2026-07-29-radar-options-referrer-2026-11-07.md"
  - "stripe-radar-radar-session-2026-11-07.md"
  - "stripe-radar-sessions-2026.md"
tags: [stripe, radar, radar-sessions, fraud, device-fingerprint, tokenization, direct-api]
---

## Summary

A Radar Session captures a snapshot of browser and device details such as IP address, browser and screen information for Radar's fraud scoring. Use it when those signals are missing from a flow that tokenizes cards in-house or through a third party, or sends raw card numbers from the merchant server.

## When to Use

Preferred Stripe integrations such as Payment Links, Checkout, Elements and Stripe mobile SDK tokenization flows already send sufficient data and do not need an extra Radar Session. For the supplemental session flow, use Stripe.js on the web or the supported mobile SDK, iOS 21.6.0 or later or Android 16.9.0 or later.

## Integration Flow

1. Create the Radar Session on the client late in checkout or when saving card details. Use `stripe.createRadarSession()` on the web. The client example says a session error should typically let checkout continue.
2. Send the Radar Session ID to the merchant server, which attaches it using `radar_options.session`.

- [[raw/stripe-js-payment-intents-create-radar-session-2026-11-07]] — November 2026 raw reference — Create a Radar session.

## Attachment Strategy by Scenario

| Scenario | Where to attach the Radar Session |
| --- | --- |
| On-session | Stripe recommends attaching at PaymentMethod creation and when creating or confirming the PaymentIntent. This lets Radar compare save-time and payment-time signals. |
| Off-session | Attach when creating the PaymentMethod. Charges using that PaymentMethod use the associated client data. |

When creating a PaymentIntent with the session, the request must attempt a charge by setting `confirm=true`. For an existing PaymentIntent, pass the session to the separate Confirm endpoint. The Confirm example passes the session without the Create flag.

### July 2026 Dahlia Radar referrer input

The July 29, 2026 changelog adds optional `radar_options.referrer` on PaymentIntent Create and Confirm. It carries the current Checkout Session’s referrer URL for risk evaluation by Radar and Supportability. A referrer already available from a Radar Session or another source takes precedence. The field is request-only and appears in neither the PaymentIntent response nor webhook events. Direct REST uses `Stripe-Version: 2026-07-29.dahlia`. See [[source-stripe-api-payment-intents-confirm#Request scope|PaymentIntent Confirm request scope]] for the separate Confirm reference. (Changelog raw lines 9–21 and 69–74.)

Stripe recommends Radar Sessions to collect complete browser and device information. The fallback referrer is useful when a session is unavailable or has no referrer and can replace referrer submission through the deprecated Risk Metadata API. The note gives no URL validation, retention rules, precedence among existing sources or measured risk outcome. (Changelog raw lines 9–13.)

## Dated PaymentIntent Create Examples

The 2026-05-10 Node example selects card with `payment_method_types: ["card"]`. The 2026-11-07 cURL example uses `allowed_payment_method_types[]=card` and gives no explicit API version. The November Create reference documents `allowed_payment_method_types` as an optional request field and describes `payment_method_types` as the computed response list. See [[source-stripe-payment-intents]] for separate versioned changelog evidence about rejection of the old writable input.

## Verification

Check `radar_options.session` in the PaymentIntent or PaymentMethod response, or retrieve the object with a GET. This documents whether the session attached.

## Related Pages

- [[stripe-radar]] — Radar concept and Radar Sessions
- [[source-stripe-radar-optimize-risk-factors]] — automatically collected and merchant-supplied risk factors
- [[stripe]]

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-07-29-radar-options-referrer-2026-11-07|July 29, 2026 Dahlia Radar referrer input changelog]]
- [[raw/stripe-radar-radar-session-2026-11-07|2026-11-07 Radar Sessions integration guide and cURL examples]]
- [[stripe-radar-sessions-2026]] — 2026-05-10 Radar Sessions integration guide with historical Node examples
