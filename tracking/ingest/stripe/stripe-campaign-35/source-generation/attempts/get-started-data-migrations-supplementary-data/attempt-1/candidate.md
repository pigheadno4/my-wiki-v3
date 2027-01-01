---
title: "Stripe Supplementary Migration Data"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/data-migrations/supplementary-data"
raw_files:
  - "stripe-get-started-data-migrations-supplementary-data-2026-11-07.md"
tags: [stripe, payments, data-migration, pgp, sftp]
---

## Encrypt PCI supplementary data

The November 7 guide requires encrypting PCI data with Stripe's public migration PGP key before uploading it through SFTP. It points to the [[source-stripe-get-started-data-migrations-pan-import#Secure transfer and merchant approval|PAN import guide]] for that key. The example imports and lists a local public key before encrypting the data file to a `.gpg` file (raw lines 5–38).

The text shows different key-import filenames in the instructions and command transcript. The example also displays a GnuPG key-ownership warning. The sample fingerprints and proceeding past the prompt are example evidence. Verify the actual recipient key against Stripe's authorized migration instructions before use (raw lines 19–36 and 40–55).

## Authorized SFTP upload and status

Sign in to Stripe and submit the secure migration intake to get credentials from the Data Migration team by secure email or text. The guide illustrates connecting to Stripe's SFTP service on port 22 with the migration username and uploading the encrypted file (raw lines 58–70).

A transferred file might no longer be visible in the original folder. Look for its successful status file in `upload-success`. That file reports the upload status. The guide does not give a migration-validation or completion result (raw lines 70–84).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-data-migrations-pan-import#November 2026 Stripe PAN data import]]
- [[source-stripe-subscriptions-migration#Three Migration Stages]]
- [[source-stripe-subscriptions-migration-api#Key Patterns]]

## Raw Sources

- [[raw/stripe-get-started-data-migrations-supplementary-data-2026-11-07|November 2026 supplementary migration data guide]]
