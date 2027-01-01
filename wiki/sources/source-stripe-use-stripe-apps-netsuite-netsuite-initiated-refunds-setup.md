---
title: "Stripe — Set up the NetSuite-Initiated Refunds workflow"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/netsuite-initiated-refunds-setup"
raw_files:
  - "stripe-use-stripe-apps-netsuite-netsuite-initiated-refunds-setup-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 guide described how to configure, deploy and validate NetSuite-Initiated Refunds in the Stripe Connector for NetSuite (SCN). The Stripe Connector Add-ons bundle `502910` supplied a saved search and SuiteScript that acted on refund-related records users created in NetSuite to initiate refunds against original Stripe charges. (L7–L15, L37–L49)

## Key takeaways and detail locators

- **Credit memos.** For an invoice originally paid through Stripe, the user created a credit memo. The workflow refunded the original Stripe charge, then created and linked a NetSuite customer refund applied to the credit memo. (L47)
- **Customer refunds.** For a customer payment unapplied to any invoice, the user created a customer refund from the payment. The workflow refunded the original Stripe charge and linked the Stripe refund to that customer refund. (L48)
- **Cash refunds.** For a NetSuite cash sale linked to a Stripe charge through metadata, the user created a cash refund from the sale. The workflow refunded the original charge and linked the Stripe refund to the cash refund. (L49)
- **Saved search.** In the NetSuite-Initiated Refunds template, set `Type` for the desired records. Additional filters were optional. Retain all four required criteria, `Main Line: true`, `Stripe Last Modified (Custom Body): is empty`, `Refund via Stripe (Custom Body): is true` and `Memo: does not contain Stripe Add-on Error`. Remove `template` from the search name, use **Save As** and assign the new search to `Records to Process Search` on the deployment. (L37–L39, L55–L64, L78)
- **Account selection.** Set `Stripe Account` on the deployment to use one Stripe account or leave it blank. The guide also described account associations on NetSuite account, subsidiary, customer and transaction records. The dropdown listed Stripe account custom records created during bundle installation. (L80–L86)
- **Schedule.** The shortest interval was 15 minutes. Full-day operation at that interval required a midnight start. A later start limited runs to the period from that time through 23:45 that day. `Single Event` supported testing or manual one-time batches. (L72–L76)
- **Deployment.** A NetSuite sandbox allowed scheduled or single-event deployment. In NetSuite production, deployment was the final workflow trigger and required careful timing to avoid unintended behavior. Set `Status` to `Testing` or `Scheduled`, select **Deployed** when ready to activate the deployment and save. In NetSuite production, clear **Test Mode** only for a live mode Stripe account. Keep it selected for a Stripe sandbox or legacy test mode sandbox so the script uses the test API key. (L88–L111)
- **Validation.** Confirm at least one matching record. For an automated test in a test environment, use a NetSuite payment SCN originally created or linked, select **Refund via Stripe** and create a related refund record of a configured type. Stripe could only refund payments it originally created. Check the scheduled run or use **Save and Execute** for a single event, then verify the refund on the customer or payment in the Stripe Dashboard. (L115–L136)
- **Follow-up records.** Check for a second NetSuite record when the scenario requires one. In the guide’s credit memo example, the SCN App created a corresponding customer refund within a few minutes of the script running. (L138)
- The guide linked separately to SuiteSync migration instructions and troubleshooting. (L13, L146)

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-netsuite-initiated-refunds-setup-2026-11-07|use-stripe-apps/netsuite/netsuite-initiated-refunds-setup · 2026-11-07]]
