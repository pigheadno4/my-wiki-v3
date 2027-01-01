---
title: "Stripe — Manage imported data in Revenue Recognition"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/data-import/manage-imported-data"
raw_files:
  - "stripe-revenue-recognition-data-import-manage-imported-data-2026-11-07.md"
tags: [stripe, revenue-recognition-data-import]
---

## Overview

The November 7, 2026 guide described how to check CSV imports and manage imported transactions, exclusions and journal entries in the Revenue Recognition Dashboard.

## Key takeaways and detail locators

- The **Imported files** preview showed import status after a page refresh. Successful imports showed the number of lines imported. Failed imports showed errors alongside the affected line numbers. (L13–25)
- **Active** meant reports included imported transactions and journal entries or excluded transactions marked for exclusion. **Processing** meant Stripe had recorded the import but reports had yet to reflect its effect. (L33, L51, L66)
- The transaction list supported filtering by all associated dates. **Source**, **Transaction ID** and **Split transaction ID** required exact matches. The exclusion and journal entry lists also required exact matches for their respective ID filters. (L40, L55, L70)
- Selecting a row and clicking **Delete** deleted an imported transaction, reversed an exclusion or reversed a journal entry. Journal entries could be deleted only in open accounting periods. A closed period had to be reopened first. (L44, L59, L74)
- Revenue Recognition reports could take up to 24 hours to reflect transaction deletions, exclusion reversals or journal entry deletions. (L44, L59, L74)

## Related

- [[stripe]]
- [[stripe-revenue-recognition-data-import]]

## Raw Sources

- [[raw/stripe-revenue-recognition-data-import-manage-imported-data-2026-11-07|revenue-recognition/data-import/manage-imported-data · 2026-11-07]]
