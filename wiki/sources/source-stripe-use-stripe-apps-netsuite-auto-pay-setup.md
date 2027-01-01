---
title: "Stripe — Set up the NetSuite Auto Pay workflow"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/auto-pay-setup"
raw_files:
  - "stripe-use-stripe-apps-netsuite-auto-pay-setup-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 guide described how Auto Pay and Triggered Payments shared Stripe Connector Add-ons bundle `502910` in the Stripe Connector for NetSuite (SCN). A scheduled SuiteScript used the Stripe API to capture charges for invoices and sales orders selected by a NetSuite saved search. SCN applied a customer payment to an invoice or related a customer deposit to a sales order (L7–L15).

## Key takeaways and detail locators

- Invoice Auto Pay covered recurring billing and one-time invoices where the customer agreed to a charge against a saved payment method when due. For qualifying sales orders, the script charged the amount due. When the order was billed, NetSuite applied the deposit to the invoice through a Deposit Application. Partial deposits required Payment Linker if a balance remained on the order (L53–L63).
- Triggered Payments required Auto Pay setup and a saved search configured for the relevant record types and Stripe ID fields. Customer-reference workflows used the `Stripe Customer ID` field on invoices or sales orders. The sales-order card-reference workflow used a payment method ID in `Stripe Payment Method ID` (L23–L47, L95).

> [!warning] Contradiction
> The invoice card-reference row specified a Stripe customer ID in `Stripe Payment Method ID`, while the payment-method instructions described that field as specifying a payment method. The intended invoice input remained unresolved (L42–L43, L159–L160).

- Install the bundle separately for the relevant NetSuite sandbox or production account. Set the saved search type and status, including `Due Date` for invoices and `End Date` for sales orders. Both date filters defaulted to `is on or before today` and could be adjusted (L67–L85).
- To prevent duplicate charges, enable `Allow Non-G/L Changes` globally and on each accounting period created before enabling it. Retain the template criteria requiring a main line, an empty `Stripe Payment ID (Custom Body)` and a memo that excludes `Stripe Add-on Error` (L87–L101).
- Save the customized search under a new name and select it in `Auto-Pay Invoice Search`. All matches shared one schedule. Separate deployments could use different searches, schedules and Stripe accounts. Selecting a single Stripe account for a deployment was optional (L103–L105, L127–L135).
- The guide recommended daily runs for most uses. A full day of 15-minute runs required a midnight start. A later start limited runs to the interval from that time through 11:45 PM. Single Event supported tests and manual batches (L117–L125).
- In live mode, each participating NetSuite customer needed a corresponding Stripe customer with a saved payment method eligible for automatic charges. The script looked for the default method and otherwise used the most recently added one. An explicit method could be specified on the transaction for Triggered Payments or on the NetSuite customer for Auto Pay. Saving methods from payment pages was an optional SCN setting (L23, L145–L160).
- Customer matching required `netsuite_customer_id` metadata containing the NetSuite internal customer ID. A script or workflow could supply it. Opening a payment page checked existing SCN links, then metadata, and created and linked a Stripe customer if neither matched. If Auto Pay found no prior link, a valid Stripe customer ID on the NetSuite customer record let the script add the metadata and establish the link (L164–L190).
- Set the deployment status to Testing or Scheduled, select Deployed when ready and save. Deployment was the final production trigger. Test Mode selected the Stripe API key. Keep it selected for Stripe sandboxes and legacy test mode sandboxes. In NetSuite production, clear it only for a live mode Stripe account (L137–L139, L192–L211).
- For sandbox validation, use a matching invoice or sales order and a test Stripe customer without linking metadata. Save its ID on the NetSuite customer and a test payment method on the Stripe customer. The guide supplied separate US and non-US test cards. Wait for the scheduled run or choose Save and Execute for a single event, then check the transaction within a few minutes for the corresponding payment or deposit (L215–L239).
- The guide directed SuiteSync users to separate migration instructions and linked troubleshooting separately (L13, L245–L247).

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-auto-pay-setup-2026-11-07|use-stripe-apps/netsuite/auto-pay-setup · 2026-11-07]]
