---
title: "Stripe — NetSuite customer payment page"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page"
raw_files:
  - "stripe-use-stripe-apps-netsuite-customer-payment-page-2026-12-29.md"
  - "stripe-use-stripe-apps-netsuite-customer-payment-page-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## December 29, 2026 · NetSuite customer payment page

The Stripe Connector for NetSuite lets customers pay through Checkout toward their outstanding balance. The page defaults to the full balance, but customers can reduce the amount, and the connector creates an unapplied customer payment that the business can allocate across multiple invoices.

> [!warning] Contradiction
> The workflow says creating a NetSuite customer immediately generates the link. The diagram and page details identify invoice creation as the trigger. The guide does not resolve the discrepancy. (L19, L37, L48)

- Find the URL in `custentity_customer_payment_page_link`. If the remaining balance exceeds 0.50 after payment, the page becomes reusable after 24 hours. Optional NetSuite auto-apply allocates the payment to the oldest open invoices first. (L30, L48–L62)
- Saving a method for future use requires enabling **Save payment method to Stripe customers** and obtaining advance agreement to billing outside the connector flow. For offline charges, cover authorization for specified transactions, timing and frequency, how amounts are determined and any subscription cancellation policy. Retain the customer’s written agreement. (L64, L90–L101)

On November 7, 2026, the guide distinguished existing customers’ record creation dates from new customers’ random GUIDs and listed only Connect users for Accounts v2 general availability (L50, L84). On December 29, 2026, it described a random GUID for the URL without distinguishing customer age and listed both Connect and Global Payouts for general availability (L50, L84). Both captures retained the balance cap, reuse conditions and preview-version requirement for preview participants (L11, L52, L84).

Evidence — [[raw/stripe-use-stripe-apps-netsuite-customer-payment-page-2026-12-29|NetSuite customer payment page, December 29]] · How it works (L19–L43), Customer payment page details (L48–L64), Use the Accounts v2 API to represent customers (L82–L88) and Compliance (L90–L101).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite let customers pay toward their outstanding balance through Checkout. The page defaulted to the full balance, but customers could choose any amount up to that balance. The connector created an unapplied NetSuite customer payment that the business could allocate across multiple invoices. (L11–L15, L26–L30, L39–L41)

## Key takeaways and detail locators

> [!warning] Contradiction
> The workflow said that creating a NetSuite customer immediately generated the link. The diagram and page details instead identified invoice creation as the trigger. The guide did not resolve the discrepancy. (L19, L37, L48)

- The unique, secure Checkout URL appeared in `custentity_customer_payment_page_link`. The page used the customer record creation date for existing customers and a randomly generated GUID in `custentity_customer_payment_page_guid` for new customers. If the remaining balance exceeded 0.50 after payment, the page became reusable after 24 hours. (L48–L52)
- The business could share the link through an invoice email, PDF, portal or other communication. The page showed payment methods based on the customer’s region and used the NetSuite invoice currency where Stripe supported it as a presentment currency in the business’s region. The business could enable payment methods in Stripe. (L19–L26, L74–L76)
- NetSuite auto-apply could allocate the payment to the oldest open invoices until the payment was exhausted. To enable it through the connector’s **Field mappings**, the guide mapped `metadata.netsuite_auto_apply` to `auto-apply` under `customer_payment`. Businesses could also use NetSuite settings, custom workflows or SuiteScript for allocation. (L15, L30, L54–L62)
- Once the Stripe payout synced as a NetSuite bank deposit, the connector reconciled the payment and recorded processing fees and any currency conversion. Refunds and disputes synced automatically. Only the diagram showed Stripe sending the payout two business days later. (L32, L37–L43, L68–L70)
- Saving a payment method required selecting **Save payment method to Stripe customers** under **Control** → **NetSuite payment pages**. Stripe saved it to a new or existing customer-configured Account or Customer object and linked it to the NetSuite customer. Auto-Pay was an example of an add-on that could use it for future invoices. (L64, L78–L80)
- The guide described Accounts v2 as generally available to Connect users and in public preview for other Stripe users. Joining the preview required enabling **Reusable payment methods for Global Payouts** in Dashboard account previews and features. Preview participants had to specify a preview version in code. (L82–L88)
- The business was responsible for compliance with applicable laws, regulations and network rules. Before saving payment details for future use, it needed the customer’s agreement to billing outside the connector’s payment flow. (L90–L92)
- For planned offline charges, the terms also had to cover at least the customer’s authorization for the business to initiate one or more payments on their behalf for specified transactions, expected timing and frequency, how amounts would be determined and, for subscriptions, the cancellation policy. The guide instructed businesses to retain a record of the customer’s written agreement to those terms. (L94–L101)
- For automatic Stripe receipts, the business had to enable **Successful payments** in Dashboard customer email settings. The connector supplied the invoice ID and NetSuite customer email. For customized NetSuite receipts, the business had to disable Stripe email receipts and configure a NetSuite workflow. (L111–L117)

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-customer-payment-page-2026-12-29|December 29, 2026 · NetSuite customer payment page]]

- [[raw/stripe-use-stripe-apps-netsuite-customer-payment-page-2026-11-07|use-stripe-apps/netsuite/customer-payment-page · 2026-11-07]]
