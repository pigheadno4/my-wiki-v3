---
title: "Adyen Redirect 3DS Web Drop-in Integration"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/3d-secure/redirect-3ds2/web-drop-in"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/web-drop-in/2026-12-27.md"
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/web-drop-in/2026-09-15.md"
tags: [adyen, web-drop-in, cards, 3d-secure, 3ds2, redirect, checkout-api]
---

## Overview

Adyen’s December 27, 2026 guide covers redirect 3DS2 for cards in an existing Web Drop-in integration using Checkout API v49 or later with /payments or /payments/details. Sessions-only integrations need no additional 3DS configuration. Set up the backend and payment form and add the cards in the test Customer Area (lines 28–48).

## Key takeaways

Send state.data from onSubmit to the merchant server. For Web, all browserInfo subfields are required. The server must validate the object and its values and check that origin matches the checkout page’s origin. If either is missing or invalid, 3DS2 cannot start and the payment may be authorized without liability shift (lines 97–119).

Without an action, use resultCode. For a redirect action, pass it to the front end for dropin.handleAction(action). On v49–66, first save action.paymentData on the server (lines 734–772, 807–809).

On v67+, verify the GET return through /payments/details using URL-decoded details.redirectResult. On v49–66, submit URL-decoded details.MD and details.PaRes with saved paymentData for authorization. The return defaults to POST, with redirectFromIssuerMethod available if technical limitations require GET (lines 816–833, 1303–1325).

The outcome also arrives by webhook. Manual capture requires a separate capture after authorization. Keep all live requests for one payment session in one region to avoid authentication errors (lines 1623–1642).

> [!info] Documentation changes
> On 2026-09-15, lines 109–112 required all Web browserInfo subfields and warned that an absent or incorrect origin prevented correct action handling. On 2026-12-27, lines 110–113 explicitly require the merchant server to validate browserInfo and its values and match origin to the checkout page’s origin. Missing or invalid data in either field prevents 3DS2 from starting, yet authorization may proceed without liability shift. The existing Web Drop-in prerequisite remains unchanged (2026-09-15 line 40, 2026-12-27 line 42). Both captures allow GET when technical limitations prevent the usual v49–66 POST return, a qualification missing from the earlier summary (2026-09-15 lines 1034–1056, 2026-12-27 lines 1303–1325). The v67+ GET verification flow remains unchanged despite revised SDK examples (2026-09-15 lines 771–803, 808, 2026-12-27 lines 816–850, 855, 1103–1121). Neither capture establishes when runtime behavior changed.

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen documentation page explains how to add redirect 3D Secure authentication for cards to an existing Web Drop-in integration using the advanced `/payments` and `/payments/details` flow. It applies to Checkout API 49 or later; an integration using only `/sessions` does not need the page's additional 3D Secure configuration. See [[adyen]] and [[adyen-3d-secure]].

### Key takeaways · 2026-09-15

- The merchant configures Drop-in to collect relevant shopper data, sends `state.data` plus the required or conditionally required web 3DS parameters to its server, and calls `/payments`. The field-level requirements and recommendations are preserved under `## Collect additional parameters in your payment form` and `## Make a payment`.
- When `/payments` returns a redirect `action`, the merchant passes it to the front end and Drop-in handles it with `dropin.handleAction(action)`. A response without an `action` is described as exempt or out of scope for 3DS and is handled through `resultCode`.
- After issuer authentication, for Checkout API v67 and later the redirect back to the merchant's `returnUrl` uses HTTP GET carrying `redirectResult`, which the merchant sends to its server for `/payments/details`; for v66 and earlier, the redirect uses HTTP POST carrying `MD` and `PaRes`, and `/payments/details` also needs the earlier `paymentData`.
- The synchronous `resultCode` is used for shopper presentation, while the payment outcome also arrives asynchronously by webhook. Authorization does not imply capture when manual capture is configured.

> [!warning] Live endpoint consistency
> All API requests for the same live payment session must use the same live endpoint region. Mixing regions between `/payments` and `/payments/details` can cause 3DS authentication errors.

### Detail locators · 2026-09-15

- `## Requirements` — existing Web Drop-in and backend prerequisites, card enablement, and the PSD2 SCA guide route.
- `## Collect additional parameters in your payment form` — holder name, billing address, email, and Drop-in configuration.
- `## Make a payment` — request parameters, examples, and the version-specific redirect-action response handling.
- `## Handle the redirect` — `handleAction`, return transport, and `/payments/details` completion for Checkout API v67+ versus v66 and earlier.
- `## Present the payment result` — result codes, shopper presentation, webhook outcome, and manual-capture qualification.
- `## Test and go live` — test scenarios, go-live route, and live-region consistency warning.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-3d-secure]]

## Raw Sources

- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/web-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/web-drop-in/2026-09-15|Adyen Redirect 3DS Drop-in integration (2026-09-15 snapshot)]]
