---
title: "Stripe — Customers and customer balances in NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/stripe-customers-netsuite"
raw_files:
  - "stripe-use-stripe-apps-netsuite-stripe-customers-netsuite-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite synced sent Stripe invoices and associated customers, handled payments from customers with saved Stripe details, and represented customer balances in NetSuite after use. It covered individual customer records, existing customer links and a single global customer.

## Key takeaways and detail locators

- The default was to create or link a customer when syncing the first transaction. The guide also described record creation for signups without payment or accounting impact, without specifying how that case related to the default timing. High signup volumes could overload NetSuite or slow synchronization. An implementation partner could disable `Disable customer events` for immediate creation after Stripe customer creation, or advise on metadata for delayed creation. L17, L35–L46
- The connector created company records by default. Individuals required first and last names. Metadata could map additional fields, override most mappings or supply defaults. The connector did not automatically update records after creation. For businesses accepting multiple currencies, it added all active NetSuite currencies to Stripe-created NetSuite customers. L48–L77, L90–L98
- An implementation partner had to enable customer matching in the Stripe app settings. Matching compared full values in configured standard or custom fields, ignored whitespace and capitalization, and excluded leads and contacts. The first match won. With no match, the connector created a unique NetSuite customer by default or used a generic customer if `Global Stripe customer workflow` was enabled. L104–L121
- Separately, a Stripe customer’s `netsuite_customer_id` metadata could identify an existing NetSuite customer by internal ID. An unresolved ID caused sync failure. Users could link the records manually in the Stripe app’s records synced drawer. L123–L127
- Matching preserved an existing NetSuite `externalId` and attempted to add the Stripe customer ID to `comments`. If `externalId` was populated and `comments` excluded, the link could be visible only in Stripe. L129–L133
- A NetSuite merge deleted the source customer and retained the target. Keeping the connector-linked customer as the target preserved the link. If that customer was deleted, enabled matching searched again using the configured fields. Without matching, users had to find the failed record by Stripe ID in the records synced drawer and manually relink it using the surviving customer’s NetSuite internal ID. L135–L145
- An implementation partner could enable `Enable global customer workflow` to associate all Stripe customers with `Stripe Unallocated Charges` when individual customer data was unnecessary. Charges created without a customer also appeared there. Multi-subsidiary support was limited. The connector generally required a one-to-one relationship between customers in a subsidiary and customers in a Stripe account. The guide recommended unique NetSuite customers per subsidiary. L147–L157
- The connector represented a customer balance only after use. It created a credit memo for the amount covered by the balance once the invoice was marked paid. Partial balance coverage required a corresponding Stripe charge for the remainder. An open invoice with an outstanding amount received no credit memo. L159–L173
- After a price downgrade, unused credit carried forward to future invoices as a Stripe Customer Balance item. An implementation partner could enable `Global item for customer balance` to use a dedicated item for all balance credits and post discounts to a specific general ledger account. L175–L184
- For a Stripe invoice with a negative total, the connector created a NetSuite invoice with **every line item set to zero**. It represented the negative amount as customer balance when that balance was used on subsequent invoices. L186–L190
- Separately, Stripe recommended customer-configured Accounts v2 objects for most use cases. The guide described Accounts v2 as generally available for Connect users and in public preview for other Stripe users. Preview participants had to specify a preview version in code. Joining required enabling `Reusable payment methods for Global Payouts` in Dashboard account previews. The guide did not present Accounts v2 as a connector prerequisite. L9–L17

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-stripe-customers-netsuite-2026-11-07|use-stripe-apps/netsuite/stripe-customers-netsuite · 2026-11-07]]
