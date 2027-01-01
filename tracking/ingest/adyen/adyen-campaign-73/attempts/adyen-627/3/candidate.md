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

Adyen’s December 27, 2026 guide covers redirect 3DS2 for cards in an existing Web Drop-in integration using Checkout API v49+ with /payments or /payments/details. Sessions-only integrations need no additional 3DS configuration. Set up the backend and payment form and add the desired cards in the test Customer Area (lines 28–48).

## Key takeaways

Configure Drop-in to collect the cardholder name. Set hasHolderName to true to display the field and holderNameRequired to true to require entry. Both default to false. Visa and JCB require paymentMethod.holderName (lines 34–38, 58–69, 116).

Send onSubmit state.data to the merchant server. Validate browserInfo presence and all required Web values, and match origin to the checkout page’s origin. Missing or invalid browserInfo or origin prevents 3DS2 from starting. Authorization may still occur without liability shift (lines 97–115).

Without an action, use resultCode. For a redirect, pass the action to the front end for dropin.handleAction(action). On v49–66, first save action.paymentData server-side (lines 734–772, 809).

On v67+, the server verifies the GET return through /payments/details with URL-decoded details.redirectResult. On v49–66, request authorization through /payments/details with saved paymentData and URL-decoded details.MD and details.PaRes. The return uses POST unless technical limitations require GET through redirectFromIssuerMethod (lines 816–833, 1303–1325).

The outcome also arrives by webhook. Manual capture requires separate capture after authorization. Keep all API requests for one live payment session in one endpoint region to avoid authentication errors (lines 1623–1642).

> [!info] Documentation changes
> On 2026-09-15, lines 109–112 required complete Web browserInfo and warned that a missing or incorrect origin prevented correct handling of the 3DS2 action. On 2026-12-27, lines 110–113 explicitly require the merchant server to check browserInfo presence and value validity and verify that origin matches the checkout page’s origin. Missing or invalid data in either field prevents 3DS2 from starting, yet the payment may be authorized without liability shift. The existing Web Drop-in prerequisite and the distinction between configuring name collection, requiring entry and supplying the name for Visa and JCB remain unchanged (2026-09-15 lines 32–40, 58–67, 108, 2026-12-27 lines 34–42, 60–69, 116). The historical summary omitted an exception to the v49–66 POST return. Both captures allow GET through redirectFromIssuerMethod when technical limitations require it (2026-09-15 lines 1034–1056, 2026-12-27 lines 1303–1325). December separates newer and earlier server SDK examples within the unchanged v67+ GET verification flow (2026-09-15 lines 771–808, 2026-12-27 lines 816–855, 1103–1121). The December Java /payments example replaces September’s return URL with the placeholder String, which does not satisfy the unchanged URL requirements (2026-09-15 lines 113–114, 225, 2026-12-27 lines 114–115, 234). Neither capture establishes when runtime behavior changed.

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
