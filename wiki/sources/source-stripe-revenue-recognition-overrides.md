---
title: "Stripe — Revenue Recognition transaction overrides"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/overrides"
raw_files:
  - "stripe-revenue-recognition-overrides-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described manual corrections to Revenue Recognition reports for invoices and eligible charges. Stripe warned that it would soon deprecate transaction overrides and recommended [data import](https://docs.stripe.com/revenue-recognition/data-import.md) instead. It gave no retirement date (L9–11).

## Key takeaways and detail locators

- Overrides used a transaction ID. Invoice line-item corrections required data import. For a charge associated with an invoice, the guide directed users to override the invoice itself (L20–25).
- Recognition start and end dates defined the service period over which revenue was recognized. Identical dates meant recognition all at once (L39).
- Exclusion removed all records of the transaction from Revenue Recognition. Only voided invoices or invoices manually marked as paid qualified, and neither could have a customer balance applied (L40).
- For past-period transactions, corrections took effect prospectively at the end of the current accounting period and appeared in its reports after close. Current-period transactions used the new attributes directly without a separate correction. Overrides left the underlying transaction attributes unchanged (L44–48).
- Changing an override required deleting it and creating a new one. For transactions in closed periods, the deletion took effect in the first open accounting period. For transactions in open periods, it applied directly to those periods (L50).

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-overrides-2026-11-07|revenue-recognition/overrides · 2026-11-07]]
