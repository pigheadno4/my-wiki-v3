---
title: "Stripe — TLS certificates"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/tls-certificates"
raw_files:
  - "stripe-tls-certificates-2026-11-07.md"
tags: [stripe, security]
---

## Overview

The November 7, 2026 guide explained how API clients verified Stripe servers over HTTPS, maintained trusted root certificates and prepared for certificate rotations (L9–L20, L35–L39).

## Key takeaways and detail locators

- The guide described certificate validation as checking that the certificate matched the server’s domain, had not expired and came from a trusted certificate authority (L11).
- To update trusted roots, Stripe directed integrators to download its PEM bundle and configure their HTTP client or SDK to use it. A separate JSON manifest listed certificate metadata and PEM encodings. Stripe updated both files when the root list changed. Integrators keeping a local bundle had to replace it before each announced change took effect (L15–L20).
- The server-side Ruby example set `Stripe.ca_bundle_path` before creating a `Stripe::StripeClient`. The guide required loading the API key from an environment variable or secrets manager instead of embedding it in code (L22–L29).
- Stripe discouraged certificate pinning because certificate updates could break integrations. If pinning was unavoidable, integrators had to pin all and only the roots listed for Stripe domains. The guide expressly prohibited pinning the entire chain, intermediate certificates or leaf certificates (L35–L37).
- Stripe specified seven days’ notice through the API announce mailing list for routine root list changes. All API clients, including mobile applications, had to accommodate changes on that schedule. Emergency rotations could come with less notice (L31, L39).
- The November 7, 2026 inventory listed 12 roots. Exact serial numbers and SHA-1 and SHA-256 fingerprints appear under DigiCert (L43–L77), GlobalSign (L79–L89), Let’s Encrypt (L91–L101) and Sectigo (L103–L113). The guide linked to each issuer’s certificate page (L115).

## Related

- [[stripe]]
- [[stripe-security]]

## Raw Sources

- [[raw/stripe-tls-certificates-2026-11-07|tls-certificates · 2026-11-07]]
