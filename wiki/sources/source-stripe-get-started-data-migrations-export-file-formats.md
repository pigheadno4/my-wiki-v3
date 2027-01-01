---
title: "Stripe Migration Export File Formats"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/data-migrations/export-file-formats"
raw_files:
  - "stripe-get-started-data-migrations-export-file-formats-2026-11-07.md"
tags: [stripe, data-migration, exports, payments]
---

## November 2026 Stripe migration export file formats

Stripe's November 7 processor migration guide describes fixed export formats. The receiving processor can filter, map or transform them. The stated standard SLA is 10 days after Stripe receives all valid data, excluding Bacs. Card exports are available as CSV or JSON. ACH, SEPA, Bacs, Australian and New Zealand BECS, and Canadian PADs/ACSS are CSV (raw lines 5–11).

Card CSV does not include unique metadata fields by default. Supply exact field names to request them. Small JSON exports include customer metadata by default (raw lines 13–18).

### File fields by payment method

| Method | Distinguishing fields in the capture |
| --- | --- |
| Card | Customer and card identifiers, address and expiry, PAN, default source, network transaction IDs, Mastercard transaction link ID and wallet subtype. The documented wallet subtypes distinguish Apple Pay merchant and device tokens and Google Pay FPAN and DPAN. Fields and examples are in raw lines 20–49. |
| ACH | Customer and bank account identifiers, default source, routing and account numbers, holder details and checking or savings `use` (raw lines 51–78). |
| SEPA | Source or PaymentMethod ID, IBAN, mandate reference and currency. The fixture shows examples with one of the two ID fields blank (raw lines 80–102). |
| Bacs | Stripe account, Customer and PaymentMethod IDs, mandate reference and effective date, six-digit sort code and eight-digit account number, with possible leading zeros. The guide also lists recipient details (raw lines 104–130). |
| AU BECS | Six-digit BSB and account number, Source ID field and holder details (raw lines 132–153). |
| NZ BECS | Bank and branch codes, account number and suffix, plus bank name and owner contact fields (raw lines 155–180). |
| PADs/ACSS | PaymentMethod, account, institution and transit identifiers, contact/address fields, transaction type, payment schedule and `is_default` (raw lines 182–216). |

### Table and fixture differences

The ACH field table describes `account_holder_type` as Boolean. Its example rows show the string `individual`, and the example includes a `name` column missing from the table. The Bacs example includes a `TOKEN` column missing from the field table. The dated capture leaves those schema details unresolved and does not demonstrate a receiving processor's actual import or mandate transfer (raw lines 55–78 and 108–130).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-data-migrations-pan-export#November 2026 Stripe payment data export]]
- [[source-stripe-ach-migrate-from-processor#Summary]] — Inbound ACH migration.
- [[source-stripe-nz-becs-migrate-from-processor#Summary]] — Inbound NZ BECS migration.

## Raw Sources

- [[raw/stripe-get-started-data-migrations-export-file-formats-2026-11-07|November 2026 export file formats guide]]
