---
title: "Stripe — Python client library PGP key"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/security/python-client-pgp-key"
raw_files:
  - "stripe-security-python-client-pgp-key-2026-11-07.md"
tags: [stripe, security]
---

## Overview

The Stripe guide captured on November 7, 2026 identified a PGP public key as trusted for the Python client library and showed how to encrypt files with it using GPG. The capture does not independently establish the key’s current trust status or provide package verification instructions.

## Key takeaways and detail locators

- The guide linked to GPG and public key import instructions and listed `support-migrations@stripe.com` for questions or issues (lines 9–11). The complete public key block appears at lines 16–78.
- Stripe listed a 2048-bit RSA key with ID `05D02D3D57ABFF46`, fingerprint `C330 33E4 B583 FE61 2EDE 877C 05D0 2D3D 57AB FF46` and user ID `Stripe <security@stripe.com>` (lines 89–93).
- After importing the key, the guide’s example used `gpg --encrypt --recipient 05D02D3D57ABFF46 FILENAME` to produce `FILENAME.gpg` (lines 81–87).

## Related

- [[stripe]]
- [[stripe-security]]

## Raw Sources

- [[raw/stripe-security-python-client-pgp-key-2026-11-07|security/python-client-pgp-key · 2026-11-07]]
