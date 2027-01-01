---
title: "Stripe — Payment Linker workflow setup for NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/payment-linker-setup"
raw_files:
  - "stripe-use-stripe-apps-netsuite-payment-linker-setup-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 setup guide described how the Stripe Connector for NetSuite (SCN) used the Stripe Connector Add-ons bundle `502910`, a saved search and SuiteScript to match up-front payments or capture authorizations against NetSuite invoices and sales orders. It covered external e-commerce and billing integrations and SCN’s Sales Order Payment Page. SuiteSync migration had separate instructions. (L7–L15, L31–L35)

## Key takeaways and detail locators

- **Record creation and IDs.** For website orders, a third-party or custom integration had to create the NetSuite transaction. Except for Sales Order Payment Page authorization, the implementer had to maintain a process to populate `Stripe Associated Charge ID` (`custbody_suitesync_authorization_code`) during record creation or through a later upsert. Both up-front workflows accepted a PaymentIntent or charge ID. SCN applied a customer payment to an invoice or related a customer deposit to a sales order. (L31–L33, L186–L202)
- **Saved search.** The template defaulted to open invoices. Type and status could change, but the search had to retain main-line records only, a populated Stripe Associated Charge ID, an empty Stripe Last Modified field and a memo excluding `Stripe Add-on Error`. Both up-front workflows could share a search and deployment on one schedule. Stripe recommended a separate deployment for authorization capture. (L43–L45, L63–L88)
- **Authorization capture.** For external e-commerce authorizations, the integration had to pass the PaymentIntent ID to the sales order. With **Capture Funds** selected, the script captured against that PaymentIntent when the order or resulting invoice matched the search. For invoice capture, the invoice form had to include the ID field so it could inherit the order’s value. SCN used the resulting charge ID for the deposit or payment. (L34, L122–L130, L146–L148, L204)
- **Sales Order Payment Page.** The team had to enable the page in SCN, configure authorization capture and select **Stripe Authorize Only** on each applicable order. The customer authorized the payment, and scripts populated the PaymentIntent ID automatically. A search restricted to those orders needed the authorization flag set to true. Without the flag, the page captured up front and created an order deposit without requiring Payment Linker. (L154–L181)

> [!warning] Contradiction
> The Sales Order Payment Page process table said the invoice option applied the customer payment to the sales order (L182). The workflow description and capture instructions said it applied to the invoice (L35, L130, L146). The guide did not resolve the discrepancy.

- **Sync timing.** SCN initiated sync immediately by default. If the transaction ID was missing at that point, SCN treated the payment as an unapplied customer payment. The guide advised reviewing allowlisting or denylisting under **App Settings → General** to accommodate the time needed to populate the ID. (L210–L212)
- **Deployment and environment.** The deployment had to reference the saved search. A default Stripe account was optional. For daily runs every 15 minutes across the full day, the start time had to be midnight. A later start limited runs to the remaining interval through 11:45 pm. **Test Mode** selected the Stripe API key and had to remain checked for Stripe sandboxes and legacy test mode sandboxes. In NetSuite production, it was to be cleared only for a live mode Stripe account. Deployment was the final workflow trigger, so production timing mattered. (L96–L116, L218–L233)
- **Up-front validation.** The guide described testing with a matching transaction and a Stripe test payment for the same amount, saving the charge ID on the NetSuite record, then waiting for the scheduled run or using **Save and Execute** for a single event. It advised checking for the applied payment record within about three minutes after the script ran. (L235–L265)

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-payment-linker-setup-2026-11-07|use-stripe-apps/netsuite/payment-linker-setup · 2026-11-07]]
