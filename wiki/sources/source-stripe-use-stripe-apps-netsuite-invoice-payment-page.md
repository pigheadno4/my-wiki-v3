---
title: "Stripe — NetSuite invoice payment page"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/invoice-payment-page"
raw_files:
  - "stripe-use-stripe-apps-netsuite-invoice-payment-page-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite generated a single-use Checkout link for each new invoice, let customers pay the full balance, applied the payment to the NetSuite invoice and reconciled it against the subsequent bank deposit. The separate free, self-serve version accepted payments through a Stripe payment link without syncing payments or other data to NetSuite (L11–L13, L17–L28, L44–L46).

## Key takeaways and detail locators

- The business could share the secure URL from the custom transaction body field through an invoice email, PDF, website portal or other communication. Past invoices required a script from the implementation partner (L17–L24, L44–L46).
- The guide covered single-subsidiary and OneWorld accounts. Each participating OneWorld subsidiary needed its own connector connection. Checkout displayed enabled payment methods based on the customer’s region and used the invoice currency if supported as a presentment currency in the business’s region (L11, L19–L22, L60–L66).
- Once the Stripe payout synced as a NetSuite bank deposit, the connector reconciled the payment and recorded fees and any currency conversion. Refunds and disputes also synced automatically. The diagram illustrated a payout after two business days without promising that timing (L26–L39, L56).
- Saving payment methods required selecting **Save payment method to Stripe customers** under **Control** → **NetSuite payment pages**. At payment completion, the connector saved the method to a new or existing Stripe customer, either a customer-configured `Account` or a `Customer`, linked to the NetSuite customer. Auto-Pay was an example of an add-on that might use it (L50, L70, L113).
- To save payment details for future use, the business had to obtain advance agreement to billing outside the connector’s payment flow and keep a record of the customer’s written agreement. The business remained responsible for applicable laws, regulations and network rules. For offline charges, the terms also had to cover authorization to initiate payments for specified transactions, anticipated timing and frequency, how amounts would be determined and, for subscriptions, the cancellation policy (L74–L83).
- For NetSuite email receipts, the business had to disable Stripe email receipts in the Dashboard and set up a NetSuite workflow. Alternatively, Stripe could send receipts automatically using the invoice ID and customer email supplied by the connector (L95–L99).
- The test procedure called for a production-like NetSuite invoice with a balance greater than 0.50. Verify that the invoice form shows the payment page field and that the link opens Checkout. If needed, check the URL structure and test or live setting under **Validation and Defaulting**. Use test payment methods and verify records in both systems after clicking **Pay**. The guide described 30 seconds as typical (L103–L111).
- The test instructions attributed Stripe customer creation and linkage to accessing the “customer payment page,” which the guide also linked separately. They did not clearly establish whether opening the invoice payment page alone created that object. The guide directed testers to verify the customer in the Dashboard (L113, L123).
- Verify that the original invoice changed from `Open` to `Paid in Full`, the payment showed as `Undeposited` and the general ledger account showed `Undeposited Funds` before deposit reconciliation (L39, L115–L119).

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-invoice-payment-page-2026-11-07|use-stripe-apps/netsuite/invoice-payment-page · 2026-11-07]]
