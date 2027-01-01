---
title: "Adyen Redirect 3D Secure Web Component Integration"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/3d-secure/redirect-3ds2/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/web-component/2026-12-27.md"
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/web-component/2026-09-15.md"
tags: [adyen, web-component, cards, 3d-secure, 3ds2, redirect, checkout-api]
---

## Overview

The December 27, 2026 guide covers redirect 3D Secure for existing Web Card Component integrations using the Advanced flow with Checkout API v49 or later. Sessions-only integrations need no additional 3DS configuration. The guide directs v46 and earlier to separate instructions (lines 28–45).

## Key takeaways

For /payments, the merchant server must check that browserInfo is present, validate all required Web values and match origin to the checkout page. Missing or invalid browserInfo or origin prevents 3DS2 from starting, yet authorization remains possible without liability shift (lines 75–81).

Collect email outside the Component. Visa and JCB have additional name, IP and contact requirements, including a phone number if email is omitted (lines 47–57, 82–85).

Without an action, present the resultCode. For a redirect action, call handleAction to send the shopper to the issuer. On v49–v66, first store action.paymentData server-side (lines 700–738, 775).

On v67+, URL-decode the GET return’s redirectResult for server-side verification through /payments/details. If payment completed without a return, await the AUTHORISATION webhook. On v49–v66, request authorization through /payments/details with stored paymentData and decoded MD and PaRes. The return normally uses POST, with GET available for technical limitations (lines 783–802, 1230–1252).

Capture Authorised payments separately when using manual capture. Keep live requests for one payment session in the same endpoint region (lines 1550–1569).

> [!info] Documentation changes
> On 2026-09-15, lines 73–80 already required paymentMethod, all Web browserInfo subfields and origin, and warned that an absent or incorrect origin impaired action handling. On 2026-12-27, lines 75–81 retain those requirements and explicitly require the merchant server to validate browserInfo and match origin to the checkout page. Missing or invalid data in either field prevents 3DS2 from starting, while authorization remains possible without liability shift. Both paymentMethod rows identify the same state.data.paymentMethod object from onSubmit. The revised table adds parameter types.
>
> The historical summary incorrectly attributes both redirect legs to the Card Component. In both captures, handleAction sends the shopper to the issuer. After authentication, the shopper returns to returnUrl. For v49–v66, the issuer initiates that return, or Adyen’s back end does so in test (2026-09-15 lines 728–732, 742 and 961–967, 2026-12-27 lines 773–777, 787 and 1230–1236).
>
> December updates the SDK examples and separates latest and earlier library examples within v67+ verification. The Java /payments example replaces September’s URL with a String placeholder, but returnUrl still requires HTTP or HTTPS (2026-09-15 lines 79–80, 136–149, 191, 761–792 and 1000–1026, 2026-12-27 lines 80–81, 138–158, 200, 806–852, 1072–1106 and 1269–1302). Both captures retain the v67 return boundary, manual capture condition and live-region warning (2026-09-15 lines 686–693, 738–757, 961–983 and 1244–1263, 2026-12-27 lines 731–738, 783–802, 1230–1252 and 1550–1569). The revisions establish neither a new SDK minimum nor when runtime behavior changed.

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide adds redirect 3D Secure authentication to an existing Web Card Component integration using Checkout API v49 or later and the Advanced `/payments` and `/payments/details` flow. The Card Component handles the shopper redirect after the merchant passes it a redirect action. An integration using only `/sessions` needs no additional 3D Secure configuration under this guide; Checkout API v46 or earlier is routed to a separate guide. See [[adyen-3d-secure]].

### Key takeaways · 2026-09-15

- The merchant collects payment-form and browser data, sends a server-side `/payments` request with the web 3DS parameters, and checks the response. The guide strongly recommends collecting email, cardholder name, billing address, and IP address for higher authentication rates; its request table distinguishes universally required fields from Visa/JCB or other conditional fields. The Card Component has no shopper-email form configuration, so email is collected outside it.
- If `/payments` returns `action.type: redirect`, the merchant passes the action to the Card Component's `handleAction(action)`, which redirects the shopper to the issuer and then back to the merchant's `returnUrl`. The page describes a response without an action as exempt or out of scope for 3DS, with `resultCode` used for shopper presentation.
- **Checkout API v67 and later:** the return uses HTTP GET with URL-encoded `redirectResult`; the merchant decodes it and sends it server-side in `/payments/details`. If the shopper completes payment but does not return to the site, wait for the `AUTHORISATION` webhook to learn the result.
- **Checkout API v49–v66:** store `action.paymentData` on the server. The return normally uses HTTP POST with `MD` and `PaRes`; the server sends decoded values plus `paymentData` in `/payments/details`. The page provides a conditional `redirectFromIssuerMethod` option when technical limits require GET instead.
- Use `/payments` or `/payments/details` `resultCode` to present the shopper result; the outcome also arrives asynchronously by webhook. If manual capture is configured, an `Authorised` payment still needs capture. In live use, requests for the same payment session must use the same live endpoint region; mixing regions between `/payments` and `/payments/details` may cause 3DS authentication errors.

### Detail locators · 2026-09-15

- **Opening scope and Requirements**, raw lines 26–43 — Card Component prerequisite, Checkout API version and endpoint selection, Sessions exception, earlier-version route, and PSD2 SCA guide.
- **Step 1**, raw lines 45–63 — recommended shopper data and Card Component collection options.
- **Step 2**, raw lines 65–87 — required versus conditionally required request fields, including `origin`, `returnUrl`, and Visa/JCB cases; raw lines 89–653 contain test-environment and library-version examples.
- **Step 2 response tabs**, raw lines 655–726 — action handling and the v67 versus v66-and-earlier `paymentData` split.
- **Step 3**, raw lines 728–1233 — `handleAction`, test-only credentials, redirect return methods, server-side `/payments/details` requests and responses for each version branch.
- **Step 4 and Test and go live**, raw lines 1244–1263 — result codes, webhook outcome, manual capture, test route, and live-region warning.

### Related · 2026-09-15

- [[adyen-3d-secure]]
- [[adyen-psd2-sca-and-3d-secure]]
- [[adyen-webhooks]]

## Raw Sources

- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/web-component/2026-09-15|Adyen Redirect 3DS Web Component guide (2026-09-15 snapshot)]]
