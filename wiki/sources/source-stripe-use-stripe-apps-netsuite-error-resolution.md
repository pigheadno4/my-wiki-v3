---
title: "Stripe — Troubleshoot the Connector for NetSuite"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/error-resolution"
raw_files:
  - "stripe-use-stripe-apps-netsuite-error-resolution-2026-12-29.md"
  - "stripe-use-stripe-apps-netsuite-error-resolution-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## December 29, 2026 · Troubleshoot the connector

Use the Stripe Connector for NetSuite’s sync records window to diagnose record and payment page errors and the payout details page to investigate blocked deposits. Deposits proceed automatically once all associated transactions sync and all validation errors are resolved.

- Customer payment pages require a minimum balance of 50 cents USD and allow one payment per day. A successful payment through the page within the past 24 hours triggers `scn_recent_payment_found` (L271, L289).
- The connector skips duplicate invoice payments by default. Optional handling imports them as unapplied payments on fully paid invoices. Consult the implementation partner before enabling this globally, or set `netsuite_allow_duplicate: true` on an individual duplicate charge’s metadata through the Stripe API (L295–L307).

> [!warning] Contradiction
> `scn_invalid_record_type` groups sales orders with invoices, but `scn_invalid_payment_link_resource` identifies sales orders as invalid and `scn_unsupported_record_type` explicitly says sales-order payment links are unsupported (L267, L270, L293).

The November 7, 2026 capture presented field-default examples and several payment page troubleshooting steps across multiple lines (L20–L31, L282–L287, L295–L298, L308–L311). The December 29, 2026 capture places them inline within their table rows (L20–L21, L272, L280, L290). The examples, instructions and limits are unchanged.

Evidence — [[raw/stripe-use-stripe-apps-netsuite-error-resolution-2026-12-29|Troubleshoot the connector, December 29]] · Record sync L13–L23, payout sync and validation L25–L248, payment page errors L250–L293, duplicate payments L295–L307, payment link fields and permissions L309–L334, bulk sync and status L336–L389.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide covered troubleshooting the Stripe Connector for NetSuite when syncing Stripe records and payouts into NetSuite, loading invoice or customer payment pages, reconciling duplicate payments and resubmitting records for sync.

## Key takeaways and detail locators

- **Record sync.** The connector’s sync records window listed errors. The guide covered failed payment applications, missing or invalid field defaults, deleted records referenced in Stripe metadata and payments exceeding invoice balances. It directed businesses to their implementation partner for missing tax configuration and required restoring the original amount on manually modified connector-created invoices (L13–L33).
- **Payout waiting states.** `inventorying_waiting_on_child_records` meant associated transactions had yet to sync. The guide advised checking payout details, fixing underlying errors and retrying as needed. `validating_waiting_on_child_records` meant transactions had failed validation. The deposit proceeded automatically once all transactions synced and all validation errors were resolved (L52–L62, L141–L155).
- **Account configuration.** Each payout currency required a bank deposit account mapping. The connector also required an undeposited funds account and any other account mappings identified by the error. For inaccessible accounts, the guide recommended checking NetSuite records, mapped IDs and the Stripe Limited Access role’s viewing permissions. Missing mappings called for saving the configuration and retrying the payout sync (L39–L50, L64–L84, L110–L131).
- **Search permissions.** For an unavailable subsidiary, a NetSuite administrator was directed to grant the Stripe Limited Access role access to required subsidiaries and at least View under Lists > Subsidiaries. For a failed subsidiary search, the guide advised retrying after a few minutes, then checking Full subsidiary permission, Reports > Search and the bank account’s subsidiary configuration. Deposit searches required at least View under Transactions > Make Deposits and Reports > Search enabled (L86–L108, L238–L248).
- **Retries and escalation.** The connector automatically retried `transient_netsuite_error` with exponential backoff. The guide advised contacting Stripe support after more than 24 hours of persistence. For the listed internal payout errors, it requested the payout ID and error code even though some operations could retry automatically (L133–L139, L250–L258).
- **Deposit reconciliation.** A record could not be deposited twice. The guide distinguished a manual deposit or incorrect ledger account from a valid earlier payout that might require exclusion with Stripe support. It advised checking audit history before recreating unintentionally deleted records and contacting support to relink them. Each Stripe transaction within a payout required a distinct NetSuite record. Duplicate associations could be corrected with the connector’s manual override tool (L157–L197).
- **Accounting checks.** Records needed a subsidiary valid for the deposit account, a common undeposited funds account and amounts matching Stripe exactly. The guide advised consulting the accounting team before changing subsidiaries or accounts because corrections might require journal entries. Intentional amount differences warranted Stripe support (L199–L236).
- **Payment page access.** The integration and corresponding page feature needed to be enabled. The guide also identified incorrect bundle live mode, missing business and live mode configuration, incomplete onboarding and missing currency as possible failures. Customer subsidiary access required the Stripe Limited Access role to cover every subsidiary used by the connector, allow cross-subsidiary record viewing and have View permission for Subsidiaries (L266–L276, L295–L306).
- **Customer payment pages.** The guide specified a minimum customer balance of 50 cents USD and one payment per day. A successful payment through the customer page within the preceding 24 hours triggered `scn_recent_payment_found` (L281, L288, L307).
- **Invoice links.** Invoice templates used with payment links required Currency and a visible Amount Due or Amount Remaining field. A paid invoice or one without a payable balance could invalidate the link. The invoice’s internal ID and stored GUID had to match the link, with two GUID parts separated by an underscore (L267, L279, L282–L291, L308–L312, L330–L337).
- **Bundle and field access.** The Hidden GUID field did not automatically generate IDs for invoices created before bundle installation, including invoices created from earlier sales orders. Bundle updates reset the Default Value configuration and required reconfiguration. The Stripe Limited Access role needed any invoice-specific permissions. Roles unable to retain a saved GUID needed Edit access on `custbody_stripe_payment_link_guid` because View was insufficient (L339–L355).
- **Duplicate payments.** Stripe allowed invoice overpayment, but NetSuite rejected another payment on a fully paid invoice. The connector skipped duplicates by default. For a deposit reconciliation error, the guide offered manually removing the first payment from the invoice to allow the second. Optional duplicate handling imported payments on fully paid invoices as unapplied payments for use on another invoice or manual refund in Stripe. The guide advised discussing accounting and technical implications with the implementation partner before enabling **Allow duplicate invoice payments** globally. Alternatively, the Stripe API could set `netsuite_allow_duplicate: true` in an individual duplicate charge’s metadata (L316–L328).
- **Bulk sync.** Dashboard Support Tooling accepted comma-separated Stripe resource IDs up to the limit shown in the interface. Accepted IDs entered the queue immediately. Rejected IDs could be corrected and resubmitted. Queue statuses were Queued, Successful and Unsuccessful. Sync statuses were Before Backfill for records predating go-live, Successful and Unsuccessful. A valid ID could be ineligible for sync, and an already successful ID needed no retry. Prioritized indicated precedence over other record syncs (L357–L410).

> [!warning] Contradiction
> `scn_invalid_record_type` grouped sales orders with invoices when describing excluded record types, but `scn_invalid_payment_link_resource` identified sales orders as invalid and `scn_unsupported_record_type` explicitly described sales-order payment links as unsupported. The wording does not establish sales-order support (L277–L280, L314).

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-error-resolution-2026-12-29|December 29, 2026 · Troubleshoot the connector]]

- [[raw/stripe-use-stripe-apps-netsuite-error-resolution-2026-11-07|use-stripe-apps/netsuite/error-resolution · 2026-11-07]]
