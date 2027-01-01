---
title: "Stripe Organization Sharing Behavior"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/orgs/sharing/customers-payment-methods/how-sharing-works"
raw_files:
  - "stripe-get-started-account-orgs-sharing-customers-payment-methods-how-sharing-works-2026-11-07.md"
tags: [stripe, organizations, customers, payment-methods]
---

## November 2026 Stripe organization sharing behavior

Each account can belong to one sharing group. Enabling sharing covers all Customers and supported PaymentMethods for participating accounts. The Dashboard offers no way to disable it. Contact Stripe Support to remove an account from sharing.

### Customer instances and fields

Each group account maintains a v1 Customer instance with the same ID. Synchronized fields include `name`, `email`, `address`, `phone`, `description`, `preferred_locales`, `metadata`, `business_name`, `shipping`, `tax_exempt`, `invoice_prefix` and Dashboard-only timezone. The November list labels the tax entry `tax_id` and links to Customer Create’s `tax_id_data`. The [[source-stripe-api-customers-object#September 2026 Endive additional shared Customer fields|September Endive changelog]] labels the entry `tax_ids`. These are the source-specific labels and do not establish a write parameter. The `default_source`, `invoice_settings.default_payment_method`, balance and discount remain account-local.

The [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods#November 2026 Stripe organization customer and payment method sharing|sharing setup guide]] says new Customers and PaymentMethods are shared immediately during initial sync (setup raw line 36). This behavior guide separately says a new Customer or newly attached PaymentMethod can take a few seconds to become available to other accounts. That is possible propagation time, with no maximum specified (raw lines 53–56 and 76–78). Use each account’s `customer.created` or allow propagation time before a cross-account charge. A shared field update emits `customer.updated` in each group account. A local field update emits it only in the updating account.

Sharing applies to v1 Customer objects. The guide says a v2 Account cannot join a sharing group, an account that already uses v2 Accounts configured as customers cannot participate, and a participating account cannot create one.

### Payment method eligibility and operations

PaymentMethods are stored with the creator and become shareable only after attachment, with possible propagation delay. Group accounts can charge, update or detach shared methods. Changes affect attached Customers across the group. Listing uses the requesting account and up to four other accounts with the most recently attached methods. Stripe generates payment method action events for the originating account, including exactly one `payment_method.attached` for an attachment.

Modern `pm_` cards with `type=card`, including Google Pay, Apple Pay and Link, are generally available in the capture. Standalone `type=link` methods, legacy objects and unlisted types are excluded. India-issued cards cannot be charged off-session by an account in a different region. ACH and SEPA sharing are private preview. Instant Financial Connections verification is excluded for ACH sharing. The guide describes microdeposits or direct entry and checking `us_bank_account.financial_connections_account`. It recommends a common SEPA Creditor Identifier for consistent mandate references and debit notices.

Group accounts can create Checkout Sessions, charges and subscriptions using shared Customers or methods. Charges appear in the creating account’s Transactions page. Card account updater fees are billed to the account that originally created the PaymentMethod.

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods#November 2026 Stripe organization customer and payment method sharing]]
- [[source-stripe-dashboard-basics#Organization and account scope]]
- [[source-stripe-api-customers-object#September 2026 Endive additional shared Customer fields]]

## Raw Sources

- [[raw/stripe-get-started-account-orgs-sharing-customers-payment-methods-how-sharing-works-2026-11-07|November 2026 capture]]
