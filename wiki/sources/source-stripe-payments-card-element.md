---
title: "Stripe — Card Element quickstart (deprecated)"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/card-element"
raw_files:
  - "stripe-payments-card-element-2026-12-29.md"
  - "stripe-payments-card-element-2026-11-07.md"
tags: [stripe, elements]
---

## December 29, 2026 · Deprecated Card Element quickstart

The deprecated Card Element quickstart shows how to collect card payments on web, iOS, Android and React Native using a server-created PaymentIntent and client-side confirmation. Stripe strongly recommends the more capable Payment Element even for cards.

- Load Stripe.js directly from `js.stripe.com` without bundling or self-hosting it. Connect users who set `on_behalf_of` on a PaymentIntent or SetupIntent must supply the same `onBehalfOf` value to Elements. Web confirmation can prompt the customer for 3D Secure authentication. Show decline errors so the customer can retry with another card.
- Stripe recommends webhooks for fulfillment after payment succeeds. Web receipts using `receipt_email` require live-mode success. For off-session reuse, create the Customer first and supply its ID and `setup_future_usage=off_session` on the initial PaymentIntent. Regional requirements apply, including in Europe and India. After success, Stripe attaches the PaymentMethod to the Customer. To charge again, create a new PaymentIntent with both IDs and set `off_session` and `confirm` to `true`.

On November 7, 2026, the setup sections omitted the Dashboard key path, the Objective-C example read `clientSecret` from the request dictionary, Android Java referenced `PayCallback`, and the React Native POST omitted a body (L17–165, L955–975, L1850–1852, L2343–2350). On December 29, 2026, setup points to Dashboard → Developers → API keys, Objective-C decodes the response, Java shows request failure handling and response parsing, and React Native sends an example `items` array (L17–181, L986–1007, L1911–1930, L2438–2446). Sample dependencies also changed for Node, Python and Go. The deprecation warning and server-to-client confirmation flow stayed the same (November L11–15, L165, L277 and December L11–15, L181, L293).

Evidence — [[raw/stripe-payments-card-element-2026-12-29|Deprecated Card Element quickstart, December 29]] · December 29, 2026 L179–219, L237–265 and L287–349 cover web setup, confirmation, receipts and reuse. See L517–563 for iOS, L1823–1868 for Android, L2381–2420 for React Native and L2488–2490 for fulfillment.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 quickstart describes legacy card payment flows for web, iOS, Android and React Native. A server creates a PaymentIntent and returns its client secret for client-side confirmation. Stripe strongly recommends the Payment Element for all payment methods, including cards.

## Key takeaways and detail locators

- **Server and request timing** — Under `Create a PaymentIntent`, the server creates an Intent that tracks failed attempts and limits the customer to one charge for that Intent. It returns the client secret. Under each platform’s `Fetch a PaymentIntent`, web clients request the Intent on checkout page load and native iOS and Android clients request it on view load. React Native waits until the customer taps Pay (L2317).
- **Web card collection** — `Load Stripe.js`, `Initialize Stripe.js`, `Add a CardElement` and `Create the Card Element` describe loading Stripe.js directly from `js.stripe.com` with a publishable key. Stripe says never to bundle or self-host the script. An iframe collects the card number, expiration date, CVC and postal code in one input and sends sensitive details directly to Stripe. `Listen for load errors` covers failure to load the Element.
- **Connect** — Under `Initialize Stripe Elements`, Connect users who set `on_behalf_of` when creating a PaymentIntent or SetupIntent must pass the same value as `onBehalfOf` when initializing the Elements group.
- **Web confirmation and declines** — Under the web `Complete the payment` and `Handle the API response`, submit the client secret and Card Element through `confirmCardPayment()`. Stripe automatically displays an authentication modal when the card requires it, including for 3D Secure. On a decline, show the Stripe.js error so the customer can retry with another card.
- **iOS** — `Install the SDK`, `Define your payment form`, `Collect payment details` and `Complete the payment` (L527) describe support for apps targeting iOS 13 or later. Collect card details with `STPPaymentCardTextField`, combine them with the client secret in `STPPaymentIntentParams` on Pay and call `confirmPayment()`.
- **Android** — `Define your payment form`, `Collect payment details` and the two Android `Finish the payment` passages describe `CardInputWidget` and `ConfirmPaymentIntentParams` built from the card details and client secret. The Java and Kotlin samples call `paymentLauncher.confirm()`. The native iOS and Android result handlers following `Make a test payment` distinguish success or completion, cancellation and failure.
- **React Native** — `Define your payment form`, `Confirm the payment` (L2321) and `Handle the response from Stripe` describe passing `clientSecret` to `confirmPayment()`. The SDK collects the card details from `CardField`. The app can supply `billingDetails` through `paymentMethodData`. On a decline, the returned promise contains an error to show the customer for another-card retry.
- **Fulfillment and receipts** — `Handle the API response` and `Fulfillment` recommend webhooks for business-critical actions after successful payment. Under `Provide the email address to Stripe`, the web integration passes `receipt_email` to `confirmCardPayment()`. Stripe sends the receipt after a successful live-mode payment and does not send it in a sandbox.
- **Saving and charging a card again** — Under `Create a customer` and `Add the customer to the PaymentIntent`, create the Customer first, then supply its ID and `setup_future_usage=off_session` on the initial PaymentIntent. Stripe flags regional reuse requirements, including in Europe and India. After the Intent succeeds, Stripe automatically attaches the card’s PaymentMethod to the Customer. Under `Charge the card`, create a new PaymentIntent with that Customer ID and the chosen PaymentMethod ID, setting `off_session` and `confirm` to `true`.

## Related

- [[stripe]]
- [[stripe-elements]]

## Raw Sources

- [[raw/stripe-payments-card-element-2026-12-29|December 29, 2026 · Deprecated Card Element quickstart]]

- [[raw/stripe-payments-card-element-2026-11-07|payments/card-element · 2026-11-07]]
