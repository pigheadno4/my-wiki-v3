---
title: "Stripe — Set up the Paid Out of Band workflow in NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/paid-out-of-band-setup"
raw_files:
  - "stripe-use-stripe-apps-netsuite-paid-out-of-band-setup-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite Add-ons bundle `502910` used a native search and SuiteScript to find NetSuite copies of Stripe invoices paid outside Stripe. The bundle used the Stripe API to mark the corresponding Stripe invoices as `Paid Out of Band` (L15).

## Key takeaways and detail locators

- Installing the Add-ons bundle created the Stripe tab in NetSuite. The guide directed users to Manage Add-ons to edit the Paid Out of Band script deployment. The script had fixed search criteria. SuiteSync migration had separate instructions (L13, L23–L39).
- The fastest daily schedule ran every 15 minutes. Full-day coverage required a midnight start. A later start limited that day’s runs to the interval from the selected time through 11:45 PM. A single event supported testing or manual one-time batches (L41–L45).
- Users set the deployment’s `Effective Date` and could select a custom record in `Stripe Account` to use one Stripe account for the deployment. Otherwise, the field could remain blank. The guide also described account associations at the NetSuite account, subsidiary, customer and transaction levels (L47–L55).
- A NetSuite sandbox supported scheduled or single-event deployment. In NetSuite production, deployment was the final trigger and required careful timing. The guide instructed users to set the status to `Testing` or `Scheduled`, select `Deployed` when ready and save (L57–L78).
- In NetSuite production, users were to clear `Test Mode` only for a live mode Stripe account and keep it selected for a Stripe sandbox or legacy test mode sandbox so the script used the test API key (L76).
- Validation required at least one matching record. In the test example, the user created a Stripe invoice with a test customer and test products, verified that the connector created an `Open` NetSuite copy, then recorded a customer payment in NetSuite representing an outside payment such as a check. The expected NetSuite status was `Paid in Full` (L82–L93).
- After a scheduled run or a single event started with `Save and Execute`, the user checked the original Stripe invoice in the Dashboard for `Paid Out of Band` (L99–L104).

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-paid-out-of-band-setup-2026-11-07|use-stripe-apps/netsuite/paid-out-of-band-setup · 2026-11-07]]
