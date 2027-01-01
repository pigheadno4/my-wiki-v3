---
title: "Stripe Checkout Sessions API"
type: source
date_ingested: 2026-04-19
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout-sessions"
raw_files:
  - "stripe-payments-checkout-sessions-2026-12-29.md"
  - "stripe-api-checkout-sessions-list-2026-11-07.md"
  - "stripe-payments-checkout-sessions-2026-11-07.md"
  - "stripe-checkout-sessions-api-2025.md"
tags: [stripe, checkout-sessions, checkout, payment-element, adaptive-pricing, subscriptions]
---

## December 29, 2026 · The Checkout Sessions API

Stripe’s `Checkout Sessions API` overview now distinguishes an embedded full payment page from an embedded payment form and lists native iOS and Android checkout through Mobile Checkout Elements in private preview. Stripe recommends the API for most payment integrations with built-in tax calculation, discounts, subscriptions, shipping and currency conversion.

- Choose among a full hosted page, an embedded full page, an embedded form, Elements and native mobile checkout. The checkout lifecycle depends on the UI selected (lines 11–17 and 37).
- For the Elements quickstart, create a `Checkout Session` on the server and use its `client_secret` on the client. Keep sensitive information, including personal and card details, out of metadata (lines 19 and 41–52).

> [!warning] Contradiction
> The December overview still illustrates `ui_mode=custom` without specifying an API version (lines 43–50). The Stripe Checkout topic records that Session creation under `2026-03-25.dahlia` rejects `custom` and uses `elements` for that route. The overview example does not establish the mode accepted by a particular API version.

On November 7, 2026, Stripe listed three UI routes and called the `checkout/embedded/quickstart.md` route an embedded form (lines 11–17). On December 29, 2026, Stripe calls that route an embedded full page, directs embedded forms to `checkout/form/quickstart.md` and adds native mobile checkout in private preview (lines 11–19). The hosted route now points to `checkout/quickstart.md`, and the custom flow is labeled Elements. The server and client instructions and metadata request remain unchanged (November lines 17 and 41–50, December lines 19 and 43–52).

Evidence — [[raw/stripe-payments-checkout-sessions-2026-12-29|The Checkout Sessions API, December 29]] · Lines 11–19 cover UI selection, quickstart destinations and the Elements server/client boundary. Lines 27–37 cover API choice and lifecycle scope. Lines 39–52 cover metadata and the unversioned `ui_mode` example.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The April and November 2026 Stripe overviews recommend the Checkout Sessions API for most payments integrations. It supplies built-in tax calculation, discounts, shipping, subscriptions and Adaptive Pricing with less merchant-written checkout logic than the Payment Intents API. Stripe describes managed authentication, Session status/expiration and lifecycle tracking, and duplicate-charge prevention as product advantages. The lifecycle varies by payment UI; these overview statements do not show a completed payment or a universal outcome guarantee. See new raw lines 7-35 and old raw lines 6-34.

## Key Takeaways

- **Three UI routes:** Stripe-hosted redirect page, embedded form, and a custom payment flow built with Stripe Elements including the Payment Element. The Checkout Sessions API is the back end for all three. See new raw lines 11-17.
- **Server/client boundary in the linked Elements quickstart:** The server creates a Checkout Session; the client receives its `client_secret` for Stripe Elements. The overview does not show the client confirmation or paid state. The November quickstart URL is `https://docs.stripe.com/payments/quickstart.md`; the April overview linked `payments/quickstart-checkout-sessions.md`. See new raw lines 15-17, 54-56; old raw lines 14-16, 59-61.
- **Checkout Sessions versus Payment Intents:** Stripe says the former covers similar scenarios with significantly less code and built-in support for the listed features. It recommends Payment Intents when an integration needs control of every aspect of checkout state or builds discount, tax, subscription and currency-conversion logic itself. This overview does not say every Payment Intents integration lacks all ancillary services. See new raw lines 19-31.
- **Metadata:** Attach an internal order identifier to a Session for Dashboard/report reconciliation. Do not put personally identifiable information, card details or other sensitive data in metadata. See new raw lines 37-50.

## Captured UI and Mode Examples

| Route | Overview description |
| --- | --- |
| Stripe-hosted page | Redirect customer to Stripe-hosted payment page. |
| Embedded form | Embed Stripe payment form on merchant site. |
| Custom Elements flow | Build a custom checkout page using Stripe Elements/Payment Element. |

Both captured overviews illustrate server-side Session creation for the custom flow with literal `ui_mode=custom`, `mode=payment`, a return URL and `metadata[order_id]=6735`. The 2026-04-19 illustration is Node.js; the 2026-11-07 illustration is equivalent curl:

```sh
curl https://api.stripe.com/v1/checkout/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d mode=payment \
  -d ui_mode=custom \
  --data-urlencode "return_url=https://example.com/return" \
  -d "metadata[order_id]=6735"
```

The request shows creation and metadata association, not client confirmation, completed Session status, payment success or fulfillment. Preserve the example's `custom` value as printed in these overviews. Separate version-qualified React guidance for a new custom Checkout Elements page uses `ui_mode: 'elements'` with `CheckoutElementsProvider`; these captures do not settle which mode name a particular current SDK/API-version integration should use. See old raw lines 40-55, new raw lines 41-50, and [[stripe-checkout]].

## Dated Comparison

No substantive feature or lifecycle delta is established by the two pinned overviews. November changes the custom-flow and quickstart link to `payments/quickstart.md`, changes the metadata example language from Node to curl, and reflows headings/table formatting. The request fields and central claims remain. An updated link is navigation, not evidence about the linked guide's implementation or product rollout.

## List Checkout Sessions API

The separate [November 7, 2026 List API reference](https://docs.stripe.com/api/checkout/sessions/list) documents `GET /v1/checkout/sessions`. Optional `customer` filters by Customer and `customer_account` filters by Account. Use `payment_intent`, `payment_link` or `subscription` to look up Sessions by the corresponding object. The [[source-stripe-checkout-custom-components#Custom Fields (`custom_fields`)|custom-fields guide]] gives a subscription lookup example (List raw lines 106–148).

The `status` filter accepts `complete`, `expired` and `open`. A complete Session can still be processing payment. The response has a `data` array of Session objects, which is empty when no more Sessions are available. See List raw lines 108–124 and 132–152 for pagination and other optional filters. The secret-key cURL example uses API version `2026-10-28.endive`, requests only a limit, and shows a test-mode Session (List raw lines 9–16 and 18–104).

## Related Pages

- [[stripe]] — Stripe company route.
- [[stripe-checkout]] — concept, including the separate version-qualified `elements` React path.
- [[source-stripe-how-checkout-works]] — Checkout lifecycle and UI details.
- [[source-stripe-payment-intents]] — distinct Payment Intents and Setup Intents reference.

- [[source-stripe-api-checkout-sessions-create]] — Create endpoint and field contract.

## Raw Sources

- [[raw/stripe-payments-checkout-sessions-2026-12-29|December 29, 2026 · The Checkout Sessions API]]

- [[raw/stripe-api-checkout-sessions-list-2026-11-07|List Checkout Sessions API, 2026-11-07]]
- [[raw/stripe-payments-checkout-sessions-2026-11-07|2026-11-07 Checkout Sessions overview]] — newer full capture and curl metadata example.
- [[raw/stripe-checkout-sessions-api-2025|2026-04-19 Checkout Sessions overview]] — older full capture and Node metadata example.
