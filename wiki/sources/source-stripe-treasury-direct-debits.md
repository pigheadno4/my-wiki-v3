---
title: "Stripe — Direct debits from a Treasury financial account"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/direct-debits"
raw_files:
  - "stripe-treasury-direct-debits-2026-12-29.md"
  - "stripe-treasury-direct-debits-2026-11-07.md"
tags: [stripe, treasury]
---

## December 29, 2026 · Direct debits

A business can share its Stripe financial account details with an external party to initiate one-time or recurring debits. The December 29, 2026 guide describes US ACH in public preview and UK Bacs in private preview.

- US ACH debits are enabled by default for USD financial accounts. Settings affect only the selected account. Disabling debits blocks saved vendors and causes scheduled payments to fail. Stripe retains the vendor list and limits (L19–L32).
- The default is 50,000 USD per ACH debit. Default and vendor-specific limits can each reach 500,000 USD. Vendor limits override the default. Stripe blocks amounts above the applicable limit. Add all expected vendors before choosing **Approve listed vendors** to avoid missed payments. **Set debit limits for listed vendors** permits unlisted vendors under the default limit (L34–L53, L61–L73).
- Dispute an unrecognized ACH debit in the Dashboard within one business day of settlement. Contact treasury-support@stripe.com for later ACH disputes or unrecognized Bacs debits. For UK Bacs, **Cancel** prevents that party from debiting the affected financial account again (L87–L107).

November 7, 2026 described viewing Bacs arrangements on “your financial account” and cancelling further debits from that account (L101–L103). December 29, 2026 describes viewing arrangements across “your financial accounts” and specifies that cancellation applies to “that financial account” (L101–L103). This clarifies scope without establishing a feature rollout. Preview status, ACH controls and dispute instructions were unchanged (both captures L9, L19–L97, L105–L107).

Evidence — [[raw/stripe-treasury-direct-debits-2026-12-29|Direct debits, December 29]] · L13–L15 for sharing account details and settlement notifications, L75–L85 for sandbox ACH simulations, L99–L121 for UK Bacs management and the access request example.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how a business could let external parties collect one-time or recurring payments from its own financial account. ACH Direct Debits were in public preview for US financial accounts and Bacs Direct Debits were in private preview for UK financial accounts (L7–L9).

## Key takeaways and detail locators

- The account holder selected a financial account in the Treasury Dashboard and shared the displayed bank account details with the business initiating the debit. Stripe emailed the account holder when the debit settled. Transactions appeared in **Recent activity** (L13–L15).
- US ACH debits were enabled by default for USD financial accounts. Settings under **More** → **ACH Direct Debits** applied only to the selected account. Turning debits off blocked even saved vendors and caused upcoming or scheduled debits to fail. Stripe retained the vendor list and limits for reactivation (L17–L32).
- The default limit was 50,000 USD per ACH debit. Account holders could configure a default or vendor-specific limit of up to 500,000 USD. A vendor’s own limit took precedence. Stripe blocked debits above the applicable limit (L34–L38, L51–L53).
- **Approve listed vendors** blocked unlisted vendors regardless of the default limit. The guide advised adding all expected vendors first to avoid missed payments. **Set debit limits for listed vendors** allowed unlisted vendors under the default limit while retaining listed vendors’ individual limits (L36, L46–L53, L61–L73).
- In a sandbox, account holders could simulate an ACH debit with an amount and optional ACH company ID to check whether the selected account’s settings allowed or blocked it (L75–L85).
- For an unrecognized ACH debit, the Dashboard dispute window was one business day from settlement. The guide directed later disputes to treasury-support@stripe.com (L87–L97).
- UK account holders could review Bacs arrangements on the Dashboard’s **Direct debits** page. **Cancel** prevented future debits by that party. Disputing an unrecognized Bacs transaction required contacting treasury-support@stripe.com (L99–L107).
- The UK private preview registration example showed how to request access by email. It did not establish approval or activation (L109–L121).

## Related

- [[stripe]]
- [[stripe-treasury]]

## Raw Sources

- [[raw/stripe-treasury-direct-debits-2026-12-29|December 29, 2026 · Direct debits]]

- [[raw/stripe-treasury-direct-debits-2026-11-07|treasury/direct-debits · 2026-11-07]]
