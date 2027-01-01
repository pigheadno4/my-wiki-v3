---
title: "Stripe — Handling customer deletion requests"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/privacy/deletion-requests"
raw_files:
  - "stripe-privacy-deletion-requests-2026-11-07.md"
tags: [stripe, privacy-redaction-jobs]
---

## Overview

The November 7, 2026 guide recommended redaction jobs for businesses handling consumer data deletion requests. It distinguished permanent loss of access through the Dashboard and API from feature-specific object deletion and explained eligibility restrictions and invoice handling.

## Key takeaways and detail locators

- Redaction jobs could identify multiple objects related to those the business configured. Feature-specific delete endpoints acted only on the specified object for lifecycle management. Stripe might retain data after redaction where legally required. (L11–17)
- Businesses might need to finish using an object or wait for a risk period to end. Examples included canceling unused `PaymentIntent` and `SetupIntent` objects, detaching payment methods from a `Customer`, and closing open `Dispute` objects. Transactions could not be deleted and could only be redacted after 90 days. (L17–25)
- The Redaction API did not support invoices. Issued invoices could be subject to tax-integrity and record-retention requirements. The guide advised checking local regulations and consulting legal counsel. (L27–29)
- For an invoice in a sandbox, the guide directed businesses to delete the sandbox. It advised voiding finalized invoices or subscription invoices and deleting one-off invoices only if they were not finalized. (L31–35)

> [!warning] Contradiction
> The November 7, 2026 deletion guide stated a 90-day wait for transactions (L25). The [[source-stripe-privacy-redaction|public-preview Redaction Jobs guide]] gave 90 days from creation for most transactions, with immediate eligibility for failed and sandbox transactions and eligibility after refund completion for refunded transactions (L118–126). The [[source-stripe-privacy-redaction-integration|private-preview individual redaction guide]] described a 90-day dispute window (L146). The captures do not establish which rule takes precedence.

## Related

- [[stripe]]
- [[stripe-privacy-redaction-jobs]]

## Raw Sources

- [[raw/stripe-privacy-deletion-requests-2026-11-07|privacy/deletion-requests · 2026-11-07]]
