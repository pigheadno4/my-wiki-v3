---
title: "Stripe — Send customer emails"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/send-email"
raw_files:
  - "stripe-invoicing-send-email-2026-12-29.md"
  - stripe-invoicing-send-email-2026-11-07.md
tags: [stripe, billing, invoicing, customer-emails]
---

## December 29, 2026 · Send customer emails

Stripe’s Send endpoint accepts one-off email reminders only for invoices with `collection_method=send_invoice`. API invoice creation defaults to `charge_automatically`, which charges the payment method on file and precludes using Send.

- For customer-initiated payment, set `collection_method=send_invoice` and specify `days_until_due` or `due_date`. Use `POST /v1/invoices/{id}/send` for a reminder. The Dashboard also offers **Send invoice**.
- Configure customer notifications under **Subscriptions and emails**. You can’t mix Stripe-hosted and custom self-service URLs across emails. Enable **Subscription Management** to include subscription management links and avoid the compliance risks Stripe identifies.

On November 7, 2026, the guide directed API users to Send without stating a collection-method restriction and described automatic charging broadly as an API default (lines 86–95). On December 29, 2026, it specifies that the default applies at invoice creation and explicitly excludes automatically charged invoices from Send. The curl example and the requirement to supply `days_until_due` or `due_date` with `send_invoice` remain unchanged (lines 86–95 in both captures).

Evidence — [[raw/stripe-invoicing-send-email-2026-12-29|Send customer emails, December 29]] · December 29, 2026, Configure email reminders and notifications, lines 42–55. Email reminders, Dashboard and API, lines 69–95.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

The November 7, 2026 [[stripe]] Invoicing guide covers Dashboard settings for customer notifications, manual reminders, recipient lists, and custom email delivery.

## November 2026 invoicing emails and recipients

Choose the notifications and self-service links under **Settings > Billing > Subscriptions and emails**. For payment-method updates and optional subscription management, choose a Stripe-hosted portal or your own URL. The guide disallows mixing those hosted and custom self-service links by email type. On custom URLs, Stripe appends `stripe_source` with one of `free_trial_ending`, `upcoming_invoice`, `invoice_receipt`, or `failed_payment`. The guide calls for enabling **Subscription management** to include manage-subscription links. A verified custom email domain is used for outgoing invoicing emails. [Guide raw lines 15–55](../../raw/stripe-invoicing-send-email-2026-11-07.md#L15-L55) [Guide raw lines 57–65](../../raw/stripe-invoicing-send-email-2026-11-07.md#L57-L65)

On the customer's Dashboard record, edit **Billing information** and clear **Same as account email**. Enter comma-separated **To** and **Emails to CC** addresses. Leaving **To** blank uses the account email. Added recipients prepopulate invoices sent from the Dashboard. The guide describes this recipient configuration as Dashboard-only, including for payment receipts. [Guide raw lines 115–128](../../raw/stripe-invoicing-send-email-2026-11-07.md#L115-L128)

## Automatic notifications and one-off reminders

The unpaid recurring invoice setting lets you schedule reminders before, on, or after the due date using predefined offsets. For a one-off reminder, choose **Send invoice** on its Dashboard record or call `POST /v1/invoices/{id}/send`. The [[source-stripe-api-invoices-send#Overview|Send API reference]] covers that operation, and its [[source-stripe-api-invoices-send#Test-mode event and email|test-mode section]] documents `invoice.sent` without email delivery. [Guide raw lines 57–95](../../raw/stripe-invoicing-send-email-2026-11-07.md#L57-L95)

The guide's collection paragraph links to [[source-stripe-api-invoices-create#Automatic advancement and collection|Invoice Create]] for the `charge_automatically` default. It scopes automatic retries after a failed charge to Invoicing Plus and the configured retry settings, and otherwise says Stripe marks the payment failed. For customer-initiated collection, use `send_invoice` with `days_until_due` or `due_date`. These are collection settings, with manual Send covered by the separate endpoint reference. [Guide raw lines 84–97](../../raw/stripe-invoicing-send-email-2026-11-07.md#L84-L97)

Separate Dashboard settings cover failed card payments, unpaid one-time invoice reminders, finalized invoices, and successful-payment receipts. The credit-note setting applies even when the original invoice is never emailed. For a card on file requiring 3D Secure, enabling the Stripe-hosted authentication link setting allows Stripe to email the customer a hosted confirmation link when required. [Guide raw lines 99–113](../../raw/stripe-invoicing-send-email-2026-11-07.md#L99-L113)

## Custom delivery, PDFs and email logs

A configured custom email template applies to new invoices. Disabling **Successful payments** stops email receipts for automatically charged customers. Disabling finalized-invoice emails leaves invoice webhooks available so an integration can send its own email. [Guide raw lines 130–145](../../raw/stripe-invoicing-send-email-2026-11-07.md#L130-L145)

Stripe's invoice emails include the invoice PDF. Receipt emails include both the original invoice and receipt PDFs when successful-payment emails are enabled and the invoice is set to charge automatically, subject to Invoice settings. Look up customer email logs for the last 60 days on the **Customers** page. The guide documents the lookup and provides no evidence of receipt by a customer. See [[source-stripe-billing-revenue-recovery-customer-emails#Hosted links, sandbox and email logs|Revenue Recovery email settings]] for the separate recovery and sandbox guidance. [Guide raw lines 147–153](../../raw/stripe-invoicing-send-email-2026-11-07.md#L147-L153)

## Related

- [[stripe-index#api/invoices|Stripe Invoice API sources]]
- [[source-stripe-billing-revenue-recovery-customer-emails]]
- [[source-stripe-api-invoices-send]]

## Raw Sources

- [[raw/stripe-invoicing-send-email-2026-12-29|December 29, 2026 · Send customer emails]]

- [[raw/stripe-invoicing-send-email-2026-11-07|Send customer emails, captured 2026-11-07]]
