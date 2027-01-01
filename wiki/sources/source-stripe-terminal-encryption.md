---
title: "Stripe — Encryption"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/terminal/encryption"
raw_files:
  - "stripe-terminal-encryption-2026-12-29.md"
---

## December 29, 2026 · Encryption

Stripe Terminal uses end-to-end encryption (E2EE) by default for all payments. Eligible businesses in certain industries, including healthcare and education, can enable optional paid, PCI-audited point-to-point encryption (P2PE).

- Check eligibility and enable P2PE before using it. Getting started requires no additional integration. Once enabled, consult the P2PE Instruction Manual (PIM) for implementation guidance.
- P2PE adds a decryption step through hardware security modules before Stripe sends payment data to card networks. Stripe describes its third-party-validated solution as reducing PCI audit scope and costs.

Evidence — [[raw/stripe-terminal-encryption-2026-12-29|Encryption, December 29]] · Encryption, L9 for default E2EE and industry examples, L11 for P2PE processing, validation and audit benefits, L13 for pricing, eligibility and enablement, and L15 for implementation guidance.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-encryption-2026-12-29|December 29, 2026 · Encryption]]

