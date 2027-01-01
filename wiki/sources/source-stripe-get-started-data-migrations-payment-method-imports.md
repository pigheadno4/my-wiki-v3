---
title: "Stripe Payment Method Imports"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/data-migrations/payment-method-imports"
raw_files:
  - "stripe-get-started-data-migrations-payment-method-imports-2026-12-29.md"
  - "stripe-get-started-data-migrations-payment-method-imports-2026-11-07.md"
tags: [stripe, payments, data-migration, bank-debits, mandates]
---

## December 29, 2026 · Import payment method data

Allow at least six weeks overall for a Bacs Direct Debit migration to Stripe. The guide gives this minimum specifically for Bacs imports.

Your current Bacs processor must sign the bulk change deed. Stripe recommends scheduling the bulk change date at least six weeks after you submit the signed deed to Stripe. Before that date, the parties must agree on the schedule, Stripe must complete the Notification of Change form, the sponsor banks must approve the documents, and the data transfer and import preparation must be complete (December 29, lines 248–281). Send the Letter to Payers before the bulk change, only after final sponsor-bank approval and in accordance with the Advance Notice Period for your current Service User Number (SUN) (December 29, lines 275–281 and 295–299).

On November 7, 2026, Stripe described the overall Bacs migration as taking approximately six weeks (line 215). On December 29, 2026, Stripe specified at least six weeks overall (line 215). Both captures recommend scheduling the bulk change at least six weeks after submission of the signed deed (November 7 and December 29, lines 273–275 in each).

Evidence — [[raw/stripe-get-started-data-migrations-payment-method-imports-2026-12-29|Import payment method data, December 29]] · Bacs, lines 213–215. Submit your Bacs import migration request, Complete the bulk change deed and Coordinate your bulk change timeline, lines 237–283. Send letters to payers and Communication timing, lines 285–301.

Related — [[stripe]] · [[stripe-data-migration]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe payment method imports

This November 7 guide supplements the Stripe-managed migration from an external payment processor with each payment method's import format, authorization and notification requirements. See the [[source-stripe-get-started-data-migrations-pan-import#November 2026 Stripe PAN data import|managed import workflow]] for intake, encrypted transfer, validation and approval, and [[source-stripe-subscriptions-migration#Three Migration Stages]] for the separate subscription data migration.

### Cards

The guide offers `pm_` PaymentMethods and legacy `card_` objects. It also documents default behavior for legacy `src_` data. With no default supplied, `card_` makes the first imported card the default. The `pm_` and `src_` paths leave no card set as default by the import. An explicit default overrides an existing Customer default. Check the receiving integration's expected object type (raw lines 9–36).

Apple Pay DPAN migration requires coordination with a Stripe representative and the previous processor's DPAN, expiry and network transaction ID. The guide says other wallet-tokenized cards such as Google Pay require new payment methods. Skipping expired cards leaves possible Card Account Updater changes and fees for non-expired cards. For SCA-impacted merchants the field table requires network transaction IDs, and the guide uses those IDs to request SCA exemptions. Stripe Tax requires the specified billing address fields. A Japanese business not using 3DS must disclose it in **Additional Details** on the migration request. The guide says Stripe interprets that disclosure by default as indicating the card was set up to be exempt from the Japan 3DS mandate after migration. The capture establishes the stated intake interpretation. Exemption entitlement remains unverified (raw lines 38–76, 78–86 and 111–132).

### ACH Direct Debit

The intake certifies that the merchant holds mandates. Collect missing mandates before import, retain evidence and supply it when requested. The certification also covers WEB debit account validation before first use and after an account-number change. Stripe describes legacy `ba_` import with no customer migration notice. A `pm_` import with customer emails sends an automatic post-import confirmation that requires no customer action (raw lines 134–211).

### Bacs Direct Debit

The bulk change requires Bacs activation, a shared or custom Service User Number (SUN), a signed bulk change deed from the current processor, sponsor-bank approval, and notice to payers before import. The guide describes approximately six weeks overall and recommends allowing at least six weeks from submission of the signed deed to bulk change. Send the Letter to Payers only after final sponsor-bank approval and within the existing SUN's Advance Notice Period. Edits to the template require Stripe sponsor-bank review. Marks or amendments can invalidate the deed (raw lines 213–301).

The prior processor cancels the old mandates before Stripe imports on the agreed date. After cancellation, the old processor cannot be used to charge those customers. The guide's business-day milestones are T+0 import and mandate submission, T+3 mandate activation and payment submission, T+5 customer bank debit, and T+7 funds available in Stripe (raw lines 303–321).

### SEPA Direct Debit

Stripe imports SEPA as PaymentMethods. The new mandate object preserves the existing mandate reference and underlying authorization. Inform customers before migration. The separate per-debit email is required, and the import table requires the customer's email. Stripe sends the notice automatically by default, or the merchant can send it manually. Non-EU IBANs require address line 1 and country in the import file (raw lines 361–388, 436–454 and 483–489).

### Canadian PADs

The guide requires eligible pre-authorized debits and certification that the merchant holds the mandates. Notify customers of the migration. The PAD section gives no timing for that notice (raw lines 507–509). Choose automatic debits, on-demand debits or both. On-demand-only PADs cannot be used for automatic invoices, subscriptions or recurring debits. A schedule description is required for interval and combined schedules. An import row fails if both email and full address are absent (raw lines 499–525 and 543–582).

### Australian BECS

Import as `pm_`. Stripe creates a replacement Direct Debit Request (DDR) representing the original agreement and lists initial limits of 10,000 AUD per transaction and per week for new users. Notify customers at least 30 days before the first debit through Stripe. Include the DDR and Direct Debit Request Service Agreement update and a link to the updated agreement (raw lines 584–612).

The per-debit prose advises notification and says Stripe can email on the merchant's behalf if the merchant chooses to notify. The field table marks email required and describes signup and debit emails as required. Keep both wordings scoped to their respective passages. The import guidance requires the customer email address (raw lines 614–618 and 643–651).

### New Zealand BECS

Import as `pm_`. Stripe creates a replacement Direct Debit Instruction (DDI) representing the existing authorization. The guide lists initial limits of 10,000 NZD per transaction and per week for new users. Notify customers of migration at least 10 days before the first Stripe debit. The guide separately states that a mandate confirmation is due within five days of establishment and notice is due at least ten days before each debit. Stripe sends both automatically by default (raw lines 663–692).

> [!warning] NZ BECS notice timing
> The managed-import guide states at least ten days before each debit (raw line 690). The same-date [NZ BECS payment-method overview](../../raw/stripe-payments-nz-bank-account-2026-11-07.md#L224-L249) states no later than the debit day and describes sending after successful PaymentIntent confirmation (overview raw lines 226 and 247–249). The separate [manual processor migration guide](../../raw/stripe-payments-nz-bank-account-migrate-from-another-processor-2026-11-07.md#L21-L38) routes to the overview for timing and also calls for a merchant notice after the first successful post-migration payment. The captures do not resolve which deadline governs a particular managed import.

### Import files and output

The per-method sections specify UTF-8 CSV with LF row endings, comma delimiters, quoted fields containing commas, doubled internal quotes, empty missing values, no embedded newlines, and a consistent column count. They require encrypting sensitive data with Stripe's PGP key before SFTP submission. The exact required fields vary by method (raw lines 95–132, 158–193, 323–359, 463–497, 527–568, 627–661 and 701–737). The closing **Review migration output** section in the NZ BECS portion describes an error log and CSV or JSON mapping, and says Stripe adds `old_id` metadata to Customer objects (raw lines 739–741).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-data-migrations-pan-import#November 2026 Stripe PAN data import]]
- [[source-stripe-ach-migrate-from-processor#Key Details]]
- [[source-stripe-nz-becs-migrate-from-processor#Customer Notifications]]
- [[source-stripe-nz-becs-debit#Mandates and customer emails]]
- [[source-stripe-subscriptions-migration#Three Migration Stages]]

## Raw Sources

- [[raw/stripe-get-started-data-migrations-payment-method-imports-2026-12-29|December 29, 2026 · Import payment method data]]

- [[raw/stripe-get-started-data-migrations-payment-method-imports-2026-11-07|November 2026 Stripe payment method imports guide]]
