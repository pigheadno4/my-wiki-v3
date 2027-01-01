---
title: "Stripe — Use invoices without code"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/invoices"
raw_files:
  - "stripe-no-code-invoices-2026-11-07.md"
tags: [stripe, subscriptions-invoices]
---

## Overview

The November 7, 2026 guide explains how merchants with a Stripe account can create and send invoices in the Dashboard, collect payments online, track invoice status and automate reconciliation. It covers first-time payment method defaults and restrictions that can prevent automatic selection for an invoice.

## Key takeaways and detail locators

- **Use invoices** and **How to get paid** — Subscriptions generate invoices automatically. Merchants can also create one-off invoices in the Dashboard. They can automatically charge a customer’s payment method on file, email an invoice with or without a payment page link, or manually share the invoice or link.
- **Choose your payment methods [Optional]** — The invoice template determines which payment methods customers can use by default. For first-time users, Stripe automatically enables card, Link, bank transfers, Cash App Pay and WeChat Pay. Merchants must activate additional methods in Payment methods settings. Stripe skips automatic selection of a method when restrictions such as currency or payment amount prevent its use for that invoice.
- **Set up your business brand [Optional]** — Customers see business and branding details on the hosted invoice page. Merchants can set up the customer portal so customers can manage past invoices and their billing information.
- **Set up a custom template [Optional]** — Merchants can set a default memo, footer, numbering scheme and payment terms. They are responsible for ensuring invoices include all required information.
- **Use invoices** and **Track an invoice** — Merchants can track invoices from draft through payment or other finalization and email customers a reminder when the due date approaches. The guide’s tracking link opens the test Dashboard.
- **Automate Invoice Reconciliation and Collection** and **Close your books and account for revenue** — Merchants can let Stripe handle invoice recovery. Automatic reconciliation removes the need to share sensitive bank account details with users or manually reconcile open invoices with the bank. Stripe can match incoming payments to invoice amounts, manage overpayments and underpayments, reduce the API calls needed to transfer funds into Stripe and manage payment retries on open invoices.

## Related

- [[stripe]]
- [[stripe-subscriptions-invoices]]

## Raw Sources

- [[raw/stripe-no-code-invoices-2026-11-07|no-code/invoices · 2026-11-07]]
