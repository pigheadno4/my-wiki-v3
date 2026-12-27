---
title: "Stripe — Set up the NetSuite Customer Payment Page"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page-setup"
raw_files:
  - "stripe-use-stripe-apps-netsuite-customer-payment-page-setup-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 capture documented how to configure and activate the Customer Payment Page in the Stripe Connector for NetSuite for a single Stripe account or multiple subsidiaries with separate Stripe accounts, then validate the customer balance shown in Checkout.

## Key takeaways and detail locators

- The guide directed existing SuiteSync users to separate migration instructions. It described support for global payment methods and ACH, including Stripe Financial Connections (L13–L15).
- Setup required copying each case-sensitive account ID from the Stripe Dashboard and installing the `Stripe Customer Payment Page` bundle (`497039`) in NetSuite. Using multiple subsidiaries and Stripe accounts also required the `Stripe Subsidiary Account ID` bundle (`218349`) and the corresponding Stripe account ID on each participating subsidiary record (L21–L33, L83–L85).
- The default formula for `custentity_customer_payment_page_link` used a fixed Stripe account ID for one account or `{subsidiary.custrecord_stripe_account_id}` for multiple accounts. Both branches had to use the same account value and the same environment setting, either `test` or `live` (L37–L75).
- New customer records automatically received a GUID after bundle installation. When the GUID was absent, the formula used the customer creation date to generate the URL identifier for older records (L45–L56, L61–L77).
- The guide specified `Hyperlink` as the payment page field type with `Store Value` unchecked. Both the payment page and GUID fields belonged on customer forms used to collect payments. The GUID field could remain hidden (L79–L81, L99).
- To activate page creation, the operator had to enable `NetSuite customer payment pages` under `NetSuite Initiated Payments` in the connector’s Payments settings and save the section (L91–L95).
- Validation covered the link on a new or existing customer record, the account ID, mode, customer internal ID and final identifier in the URL. Opening the link had to show the correct customer balance in a Checkout Session. This check did not establish payment completion (L97–L108).
- The guide linked to separate instructions for optional payment methods, saving methods for future use, branding, statement PDF buttons and email receipts, as well as troubleshooting (L110–L127).

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-customer-payment-page-setup-2026-11-07|use-stripe-apps/netsuite/customer-payment-page-setup · 2026-11-07]]
