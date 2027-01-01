---
title: "Stripe Terminal: Extended Authorizations"
type: concept
category: technology
tags: [stripe, stripe-terminal, extended-authorization, payment-intents, card-present]
---

## Definition

Extended authorizations allow later capture of a successfully authorized, confirmed card-present Terminal PaymentIntent. The May and November guides give a typical baseline of 48 hours, or five days for Visa, and an extension of up to 30 days depending on card brand and merchant category. The Charge gives the payment's actual deadline.

**Canonical use case**: a hotel authorizes in full at check-in, captures at check-out.

## Availability

Available on Visa, Mastercard, Amex, and Discover. **Not available** on single-message payment methods (Interac, eftpos).

| Card brand | Eligible merchant categories | Window |
| --- | --- | --- |
| Visa | Hotel, lodging, vehicle rental, cruise line | 30 days (actual: 29d 18h, to allow clearing) |
| Visa | Rentals of aircraft, bicycles (including electric scooters), boats, clothing and costumes, DVDs and videos, equipment and tools, furniture, motor homes and motorcycles, plus trailer parks and campgrounds | 10 days (actual 9d 18h) |
| Mastercard (excl. Maestro/Cirrus) | All | 30 days |
| American Express | Lodging and vehicle rental | 30 days* |
| Discover | Airline, bus charter/tour, car rental, cruise line, local/suburban commuter, passenger transportation including ferries, hotel, lodging and passenger railway | 30 days |

\* Amex: must capture by end of customer's stay or rental period even if within 30 days.

## Integration

For iOS `StripeTerminal@6.0.0`, SDK-side `PaymentIntentParametersBuilder` now defaults to `.automaticAsync`. Explicitly choose `.setCaptureMethod(.manual)` for extended authorization; the retained example enforces manual capture when this option is selected. Eligibility and `capture_before` checks remain necessary. See [[source-github-stripe-terminal-ios]] and [[changelog-github-stripe-terminal-ios]].

For Android `stripeterminal@6.0.0`, explicitly choose `CaptureMethod.Manual` for extended authorization because SDK-side creation defaults to `AutomaticAsync`. The changed Java/Kotlin examples select Manual for this option; the server-side example and capture-window checks below remain necessary. See [[source-github-stripe-terminal-android]] and [[changelog-github-stripe-terminal-android]].

The November webpage explicitly requires manual capture for iOS and Android SDK 6.0.0 creation. Its Swift and Kotlin samples omit the corresponding setter. The separately captured SDK examples above set it explicitly. The November React Native example adds `captureMethod: 'manual'` and specifies no React Native version threshold.

Set `payment_method_options.card_present.request_extended_authorization` to `true` and `capture_method` to `manual` when creating the PaymentIntent. The historical Node create example below is from the May 2026 guide. The November guide uses `allowed_payment_method_types[]=card_present` in its cURL example. See [[stripe-payment-intents|PaymentIntent request version notes]] for the separate `stripe@23.0.0` boundary.

```javascript
const paymentIntent = await stripe.paymentIntents.create({
  amount: 1000,
  currency: 'usd',
  payment_method_types: ['card_present'],
  capture_method: 'manual',
  payment_method_options: {
    card_present: {
      request_extended_authorization: true,
    },
  },
});
```

## Determining the Validity Window

After confirming the PaymentIntent, check `capture_before` on the Charge object — it gives the exact expiry timestamp. Always use this field rather than relying on card brand rules, which can change without notice.

If not captured by `capture_before`: the authorization expires, funds are released, and the PaymentIntent transitions to `canceled`.

## Relationship to Incremental Authorizations

- **Extended authorizations**: extend *when* you can capture (more time)
- **Incremental authorizations**: increase *how much* you can capture (higher amount)

Both require `capture_method: manual`. See [[stripe-terminal-incremental-authorizations]].

For online (non-Terminal) extended authorizations, see [[stripe-extended-authorization]] — different network availability rules apply.

## Sources

- [[source-stripe-terminal-extended-authorizations]] — May and November 2026 Terminal guides covering eligibility, SDK and server setup, and the Charge-based capture deadline.

## December 2026 documentation

- [[source-stripe-terminal-extended-authorizations#December 29, 2026 · Extended authorizations|Extended authorizations]] — Stripe Terminal extended authorization guide covering card eligibility, manual capture on iOS and Android SDK 6.0.0, and authorization capture deadlines on the Charge.
