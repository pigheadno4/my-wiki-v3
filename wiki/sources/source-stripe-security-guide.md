---
title: "Stripe — Integration security guide"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/security/guide"
raw_files:
  - "stripe-security-guide-2026-12-29.md"
  - "stripe-security-guide-2026-11-07.md"
tags: [stripe, security]
---

## December 29, 2026 · Integration security guide

For Connect embedded components, sites whose Content Security Policy already allows inline styles through `'unsafe-inline'` can omit Stripe’s empty style element hash. Adding a hash or nonce to `style-src` can block existing inline styles.

- Browsers ignore `'unsafe-inline'` for styles governed by `style-src` when that directive contains a hash or nonce. Check which inline styles depend on it before changing the policy.
- If a CSS file loads web fonts for Connect embedded components, `connect-src` must allow its URL.

November 7, 2026 (L81–88) listed the Connect `style-src` hash without explaining when it could be omitted. December 29, 2026 (L81–90) retained the hash and web font rule and added the `'unsafe-inline'` exception and warning. The webhook definition changed from a JSON notification to a configurable endpoint, while the security instructions stayed the same (both captures L62).

Evidence — [[raw/stripe-security-guide-2026-12-29|Integration security guide, December 29]] · Content Security Policy → Connect embedded components, L81–90

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 capture described how payment integration design affected a business’s PCI DSS obligations. It also covered TLS and HTTPS, webhook security, product-specific Content Security Policy (CSP) directives and limitations on cross-origin isolation.

## Key takeaways and detail locators

- Stripe described its annual independent PCI Level 1 Service Provider certification. Businesses accepting payments still had to comply with PCI DSS and attest annually. The Dashboard listed each business’s documentation requirements. (L9–18)
- Handling sensitive card data directly could require more than 300 controls and external auditors. Sending payment information directly to Stripe without passing it through business servers reduced PCI obligations. The guide identified card type, last four digits and expiration date returned by a charge request as outside PCI scope and separately said businesses could store anything returned by the API. (L20–28)
- Payment pages required TLS 1.2 or later, with page resources also served over TLS. The guide allowed testing without HTTPS if necessary and instructed businesses to enable it before accepting live charges. All server interactions with Stripe using its libraries required HTTPS even during testing. (L34–47)
- Stripe recommended minimizing third-party JavaScript. For webhooks, it directed businesses to use TLS at the endpoint and required both signature verification and allowlisting Stripe IP addresses. The guide stated that webhook events never included sensitive information. (L60–62)
- For sites with CSP, the guide listed separate directives for Checkout (L74–79), Connect embedded components (L81–88) and Stripe.js (L90–104). Connect embedded components and Elements required `connect-src` to allow the CSS file URL when loading web fonts through CSS. (L70–98)
- For Stripe.js payment methods with redirects, the guide included `https://hooks.stripe.com` in `frame-src`. Using the Address Element with a business’s own Google Maps API key called for `https://maps.googleapis.com` in both `connect-src` and `script-src`. Trusted Types users had to permit dynamic scripts from `https://js.stripe.com` and `https://*.js.stripe.com`. The default policy was an example. (L100–117)
- Link added frame, connection and image directives to the Stripe.js policy. The guide listed `https://link.com` and `https://*.link.com` for frames and connections, and `https://*.link.com` for images. (L119–127)
- The embedded crypto onramp added `https://crypto-js.stripe.com` to `script-src` and `https://crypto.link.com` to `frame-src` and `connect-src` alongside the Stripe.js directives. Businesses had to load `crypto-onramp-outer.js` directly from the specified script origin and could not self-host it. The Stripe-hosted redirect flow required no additional CSP changes on the business’s page. (L129–139)
- At capture, Stripe reported that it did not support cross-origin isolated sites because several payment dependencies lacked support. (L141–145)

## Related

- [[stripe]]
- [[stripe-security]]

## Raw Sources

- [[raw/stripe-security-guide-2026-12-29|December 29, 2026 · Integration security guide]]

- [[raw/stripe-security-guide-2026-11-07|security/guide · 2026-11-07]]
