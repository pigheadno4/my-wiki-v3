---
title: "Stripe Payment Data Export"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/data-migrations/pan-export"
raw_files:
  - "stripe-get-started-data-migrations-pan-export-2026-11-07.md"
tags: [stripe, payments, data-migration, exports, pci]
---

## November 2026 Stripe payment data export

The November 7 guide describes a Stripe-coordinated transfer of customer card data to a new processor. Contact Stripe with the new processor's name so Stripe can assess the recipient. Stripe works with that processor on secure delivery for import (raw lines 9–19 and 25–27).

### Receiving processor requirements

Stripe transfers card data only to a PCI DSS Level 1-compliant processor. The recipient supplies a current PCI Attestation of Compliance or its listing on Visa's Global Registry of Service Providers. It also supplies a PGP public encryption key of at least 4096 bits, hosted over HTTPS on one of its domains named in that attestation or listing (raw lines 13–19).

### Included data and exclusions

For the workflow described here, Stripe prepares an encrypted JSON file with customer card details, emails and attached metadata. The guide's sample shows customer and card fields. Stripe excludes credentials saved through Link (raw lines 21–61).

Payment history, subscriptions and other account objects are outside this export. Use the Dashboard or API for that data. The guide says access continues after you stop processing payments through Stripe if the account stays open and undeleted (raw line 63).

For the separate per-request forwarding integration, see [[source-stripe-vault-and-forward#Summary]]. The broader export format guide covers card and bank debit schemas.

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-data-migrations-overview#November 2026 Stripe data migration planning]]
- [[source-stripe-get-started-data-migrations-export-file-formats#November 2026 Stripe migration export file formats]]
- [[source-stripe-vault-and-forward#Summary]]

## Raw Sources

- [[raw/stripe-get-started-data-migrations-pan-export-2026-11-07|November 2026 Stripe payment data export guide]]
