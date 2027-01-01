---
title: "Stripe PAN Data Import"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/data-migrations/pan-import"
raw_files:
  - "stripe-get-started-data-migrations-pan-import-2026-11-07.md"
tags: [stripe, payments, data-migration, pan, pci]
---

## November 2026 Stripe PAN data import

Stripe's Data Migrations team handles imports of customer records and saved payment details from a previous processor or a custom payment solution. Merchants can take new payments on Stripe while existing customers still pay through the previous processor. Stripe-to-Stripe copy and Billing subscription migration use separate workflows. For subscriptions, cancel the previous subscriptions when the Stripe subscriptions become active to avoid billing customers twice (raw lines 9–33).

### Request and scope

An account is required. Imported payment methods attach to Customer objects. Stripe creates new Customers by default. To attach methods to existing Customers, provide a mapping CSV. To import only a subset, supply an inclusion CSV of Customer IDs or PaymentMethod IDs at intake (raw lines 35–50).

Request the export from the previous processor and then submit the Stripe intake form while signed in. The guide says Stripe follows up by email within three business days and does not offer phone or chat for migration requests. Keep sensitive card and customer information out of the direct request and use the migration team's secure transfer process (raw lines 52–66).

### Secure transfer and merchant approval

Stripe creates a dedicated SFTP destination for the request. It delivers encrypted SFTP credentials to the previous processor using that processor's public PGP key, or sends the username by email and password by SMS when using the mobile-number path. The previous processor encrypts the transfer file with Stripe's public PGP key before uploading. Use the verified migration key for the transfer. The capture's key and upload example are dated evidence (raw lines 68–81, 283–297 and 423–431).

Use CSV and preserve identifiers, including leading zeros. The guide covers saved cards and billing details, ACH, Bacs, SEPA and PADs, with exact fields in the method-specific guides. It excludes CVC, data the previous processor did not store, and subscriptions, invoices and other billing data (raw lines 299–309).

Stripe reviews the upload, resolves issues with the parties, and shares a validation summary. It may ask the merchant to verify the last four digits of payment methods for two Customer IDs. Stripe executes the import after the merchant explicitly approves it and returns an old-to-new ID map in CSV or JSON (raw lines 311–319).

### Mapping, cutover and timing

Use the returned ID map to update integration storage before switching existing customer payments. The guide can import cards as PaymentMethods when requested and illustrates separate mapping shapes for card, PaymentMethod, ACH bank-account, Bacs and SEPA results. A change in merchant identifier can temporarily increase declines. The guide recommends ramping volume, starting with one-time or customer-initiated payments and domestic traffic (raw lines 321–409).

**December 29, 2026 update.** For Bacs imports, the payment method migration guide now says to allow **at least six weeks overall**. The four-to-six-week estimate below is from the earlier PAN import guide. See [[source-stripe-get-started-data-migrations-payment-method-imports#December 29, 2026 · Import payment method data|Import payment method data]].

The previous processor's export can take days to months. Stripe's standard processing period is 10 business days after receiving all valid data. Imports above one million records may take longer. Bacs requires sponsor-bank approval and typically takes four to six weeks end to end (raw line 33 and raw lines 411–413). The later FAQ points to outbound export after migration. See the dedicated export guide for recipient and key-hosting requirements (raw lines 433–435).

## Related Pages

- [[stripe]]
- [[source-stripe-connect-migrate-to-stripe#November 2026 Connect migration to Stripe]]
- [[source-stripe-subscriptions-migration#Three Migration Stages]]
- [[source-stripe-get-started-data-migrations-map-payment-data#November 2026 payment data migration mapping]]
- [[source-stripe-get-started-data-migrations-pan-export#November 2026 Stripe payment data export]]
- [[source-stripe-get-started-data-migrations-payment-method-imports#November 2026 Stripe payment method imports]]
- [[raw/stripe-get-started-data-migrations-pan-copy-self-serve-2026-11-07]] — Stripe-to-Stripe PAN copy variant selector.

## Raw Sources

- [[raw/stripe-get-started-data-migrations-pan-import-2026-11-07|November 2026 external processor PAN import guide]]
