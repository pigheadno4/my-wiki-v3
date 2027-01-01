---
title: "Stripe — Manage tax certificates"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-tax]
canonical_url: "https://docs.stripe.com/tax/certificates"
raw_files:
  - "stripe-tax-certificates-2026-12-29.md"
---

## December 29, 2026 · Manage tax certificates

The Stripe Tax Certificates API private preview lets you attach an exemption or resale certificate to a customer’s tax exemption. The exemption controls tax calculations, and you remain responsible for verifying that the certificate supports it.

- Confirm account access, set up Stripe Tax and a customer exemption, and use API version `2026-11-18.preview`. Restricted keys need `file_write` for uploads, `customer_write` for creation and deletion, and `customer_read` for retrieval and listing.
- Upload a PDF of at most 10 MiB (10,485,760 bytes) with `purpose=tax_certificate` in the exemption’s account and mode. Create the certificate separately using the file and exemption IDs. A file already attached to another certificate cannot be attached again.
- Each exemption permits one active certificate. Upload the replacement file before deleting the existing certificate, then create the replacement. A failed creation leaves the exemption without a certificate until creation succeeds. Tax treatment stays the same.
- Downloads require authentication. Public file links are unavailable. Deleted certificates remain retrievable by ID with `deleted=true` and disappear from lists. Deleting a certificate preserves the exemption and file. To stop applying the exemption, delete the exemption itself, which also deletes its associated certificates and retains the uploaded files.

Evidence — [[raw/stripe-tax-certificates-2026-12-29|Manage tax certificates, December 29]] · December 29, 2026 capture, lines 7–13 for purpose, responsibility and access, 15–21 for prerequisites and permissions, 23–37 for PDF upload, 39–53 for attachment and duplicate errors, 55–66 for listing, retrieval and downloads, and 68–82 for deletion and replacement.

## Related

[[stripe]] · [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-certificates-2026-12-29|December 29, 2026 · Manage tax certificates]]

