---
title: "Stripe — Export Bacs data from Stripe"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/bacs-debit/export-data"
raw_files:
  - "stripe-payments-bacs-debit-export-data-2026-11-07.md"
tags: [stripe, bacs-direct-debit]
---

## Overview

The November 7, 2026 guide describes an outbound Bacs bulk change that takes approximately 6–8 weeks. Stripe coordinates the secure transfer of customer and payment method data with the new processor and sponsor banks. Exported mandates become inactive on Stripe, and customers can continue Direct Debit payments through the new processor without authorizing them again. The guide gives conflicting dates for Stripe’s mandate cancellation.

## Key takeaways and detail locators

- **Gather essential information** — Before submitting the request, gather the new processor’s name and public PGP key, your new Service User Number (SUN) and SUN display name, and the number of mandates to migrate.
- **Submit your Bacs export migration request** — Sign in to the account you want to export from and use the Stripe Support data migrations form. Select **Export data out of Stripe to a third party** and **Bacs**. Stripe assigns a specialist and requests the migration details in an authenticated email thread linked to the form.
- **Coordinate migration dates and prepare the bulk change deed** and **Bulk change deed** — The new processor initiates the bulk change with its Bacs sponsor bank. If you work directly with a bank, initiate the change according to its guidelines. Stripe supplies a signed deed authorizing the mandate transfer. Complete the remaining sections with the new processor.
- **Set a migration date** — Coordinate the export and bulk change dates to allow time for preparation, validation and customer notification. Stripe typically shares the data a few business days before the bulk change. The new processor and sponsor bank initiate replacement mandates on the bulk change date. The guide does not establish when those mandates become active.
- **Notify your customers** — After both sponsor banks give final approval, send the Letter to Payers at least 3 business days before the bulk change date. Explain the reason for the migration, its effect on payers and the Direct Debit Guarantee. Failure to notify payers can lead to failed payments and disputes.
- **Data export and mandate cancellation with Stripe** — On the agreed export date, Stripe encrypts the customer and payment method file with the new processor’s PGP key and uploads it to a secure SFTP server. You must relay the encrypted access credentials Stripe provides to the new processor.
- **Data export and mandate cancellation with Stripe** — Stripe cancels all exported mandates, making them inactive on Stripe. The new processor assumes responsibility for future payments. Cancel or redirect scheduled Stripe payments accordingly.

> **Warning:** **Set a migration date** (L47) places Stripe’s mandate cancellation on the bulk change date. **Data export and mandate cancellation with Stripe** (L71) places it before that date. The exact cancellation cutoff remains unresolved.

## Related

- [[stripe]]
- [[stripe-bacs-direct-debit]]

## Raw Sources

- [[raw/stripe-payments-bacs-debit-export-data-2026-11-07|payments/bacs-debit/export-data · 2026-11-07]]
