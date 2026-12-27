---
title: "Stripe — Credit notes and NetSuite credit memos"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/credit-notes-credit-memos"
raw_files:
  - "stripe-use-stripe-apps-netsuite-credit-notes-credit-memos-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The guide captured on November 7, 2026 described how the Stripe Connector for NetSuite created and applied credit memos for Stripe credit notes on open and paid invoices. It also covered earlier transactions, tax configuration, customer matching and line-item mapping.

## Key takeaways and detail locators

- A credit note reduced an open or paid invoice without voiding or replacing it. When a user applied a credit note to an open invoice, the connector created the NetSuite memo but waited until payment to apply it. This avoided a combination of a voided invoice and a credit note that NetSuite could not reconcile. The final NetSuite invoice reflected the adjusted amount due. (L13–L15)
- Paid-invoice actions could be combined. For a new refund to the customer’s payment method, the connector created a refund and memo and applied them to the payment and invoice. For an existing linked refund, it created and applied the memo to the customer refund. (L19–L24)
- For an out-of-band credit, the connector marked the memo as representing an out-of-band payment and left it unapplied. Users could identify these memos through queries and manually apply them to customer refunds. (L25–L30)
- A customer balance credit applied automatically to future invoices. The connector created the memo when the credit was applied to a future invoice. If the original invoice already had a credit balance applied, funds could return to the customer’s credit balance instead of the original payment method. (L26–L34)
- An implementation partner could configure an account’s sync start date to exclude all earlier records. For an earlier transaction, the manual workflow was to issue the credit note in Stripe, create and apply the NetSuite memo to the same transaction, invoice or refund, and manually reconcile the refund to the bank deposit. The connector skipped the refund with the attached credit note during reconciliation. (L38–L44)
- To post credit notes for earlier transactions to a single income account, the guide directed users to consult their implementation partner about the accounting and technical implications and have the partner enable **Summarize transactions before backfill** in the Stripe app settings. After the user issued the Stripe credit note, the connector recorded the attached refund on the deposit without linking it to the original invoice or creating a credit memo. (L46–L51)
- Users calculating tax and issuing credit notes had to select `Taxes as a separate line item`. NetSuite prevented setting tax rates on credit memo lines, so the connector did not support representing tax on each line. (L53–L55)
- The connector used the NetSuite customer associated with the Stripe customer. Manual changes to that NetSuite customer could cause memo creation to fail. The connector synced the credit note ID, creation date and currency and placed notes in the memo field. (L57–L59)
- For a linked product price, the connector used the corresponding NetSuite item. For an unlinked price, it created an item or used `Stripe Unallocated Invoice Item`. An empty credit note line description fell back to the invoice line description. The guide also documented quantity, amount and discount mapping. (L65–L79)
- For UK businesses using NetSuite’s gross amount field, the connector used that field on the memo. If the business did not use the gross amount, the connector used the amount field. For lines associated with invoice items, it copied invoice start and end dates so NetSuite could use the memo for revenue recognition. (L75–L81, L91–L93)
- Custom lines mapped to `Stripe Custom Credit Note Line Item` with their description and amount. The connector could not map metadata or custom fields. For a credit note without line items, the guide specified a global credit note item only when the credit was below the original invoice total. (L83–L89)

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-credit-notes-credit-memos-2026-11-07|use-stripe-apps/netsuite/credit-notes-credit-memos · 2026-11-07]]
