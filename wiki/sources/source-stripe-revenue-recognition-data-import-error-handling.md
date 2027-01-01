---
title: "Stripe — Revenue Recognition data import error handling"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/data-import/error-handling"
raw_files:
  - "stripe-revenue-recognition-data-import-error-handling-2026-11-07.md"
tags: [stripe, revenue-recognition-data-import]
---

## Overview

The November 7, 2026 guide described how to diagnose and recover from general, exclusion and journal entry import errors in Revenue Recognition. Most errors required reimporting the data. For unknown general or journal entry CSV failures, Stripe warned that some transactions might not have been imported and recommended contacting support (L9, L31, L121).

## Key takeaways and detail locators

- General imports of third-party transactions required a source identifier other than `Stripe`. The guide flagged missing booked dates, recognition dates, amounts and currencies for these transactions. Stripe transaction overrides required both recognition dates and empty amount and currency fields. The booked date field also had to remain empty for Stripe invoices. Recognition could not end before it started (L37–39, L64–73, L79–80, L87–88).
- For invoice-linked charges, the guide directed users to override the invoice in general imports and use the invoice ID in journal entry imports. Exclusion imports required excluding the invoice instead of an associated charge or payment (L40, L99–100, L159–160).
- For a missing split transaction ID, the guide directed users to supply the existing invoice line item ID when overriding its service period or a unique ID for each split when splitting a charge. If Stripe could not find a supplied transaction or split transaction ID, the guide recommended verifying the ID and, if it existed, switching to the appropriate test or live mode before reimporting (L41, L48–54).
- Split amounts had to total the original charge. For a split transaction mismatch, the guide recommended checking the ID against the previously imported ID. Resplitting required deleting the existing transactions before reimporting (L55–57, L81).
- General and journal entry CSV checks covered `YYYY-MM-DD` dates and three-letter ISO currency codes. For unsupported currencies, the guide recommended converting to a currency listed in the account-specific error message (L19–30, L88–89, L110–119, L145–146).
- For journal entries, the guide recommended removing duplicates from the file, verifying that the selected accounting period was open in Revenue Recognition settings and reconciling differing settlement and presentment amounts when their currencies matched (L120, L127–132, L138–139).
- For invalid debit or credit accounts, the guide recommended checking account names against default Stripe general ledger accounts. Separately, it advised leaving an unmatched GL name or code empty. A supplied name and code had to match the same configured account mapping, and the debit or credit account type had to match the type linked to that mapping (L152–153, L166–169).

## Related

- [[stripe]]
- [[stripe-revenue-recognition-data-import]]

## Raw Sources

- [[raw/stripe-revenue-recognition-data-import-error-handling-2026-11-07|revenue-recognition/data-import/error-handling · 2026-11-07]]
