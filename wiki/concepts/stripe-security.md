---
title: "Stripe security and integration security"
type: concept
category: technology
tags: [stripe, security, pci-dss]
---

## Overview

Stripe describes how it protects its infrastructure and the payment data it handles. Its integration guide separately describes how the design of an integration affects the responsibilities of the business using it.

## Sources

- [[source-stripe-tls-certificates]] — TLS certificate guide covering API client trust bundles, pinning restrictions and root certificate rotation notices.

- [[source-stripe-security]] — Organization-wide security overview covering PCI certification and merchant assistance, compliance reports, product safeguards, card vault isolation and internal access controls.
- [[source-stripe-security-guide]] — Integration security guide covering merchant PCI attestation, transport and webhook security, product-specific CSP directives and cross-origin isolation support as of November 7, 2026.
- [[source-stripe-security-python-client-pgp-key]] — Python client library PGP key guide covering the published key identity and GPG file encryption example.

## Related

- [[stripe-api-keys]]
- [[stripe-sdks]]
- [[stripe]]
