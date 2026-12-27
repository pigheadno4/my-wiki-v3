---
title: "Stripe — Issuing and Treasury for platforms sample app"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/examples/sample-app"
raw_files:
  - "stripe-treasury-connect-legacy-v1-examples-sample-app-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described a Next.js sample app combining Issuing with legacy Treasury for platforms v1. It demonstrated connected account onboarding, financial account activity, card issuance, sandbox funding and payouts. Stripe warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L5–L19, L21–L36, L322–L328).

## Key takeaways and detail locators

- The sample requested `transfers`, `card_issuing` and `treasury` for a US connected account. It created a USD financial account for that connected account and requested card issuing, deposit insurance, an ABA financial address, inbound ACH transfers, intra-Stripe flows and outbound payments and transfers by ACH or US domestic wire. Connect Onboarding collected profile information for the requested capabilities. These requests did not establish activation (L44–L104).
- The balance display used the first financial account returned. The chart and transaction list queried up to 100 transactions for the selected financial account (L106–L148, L189–L210).
- The app simulated sending funds by ACH or wire. Its `OutboundPayments` example specified a third party’s external US bank account as the destination (L28–L29, L212–L236).
- Issuing required a `Cardholder` before issuing a card against the financial account. The example requested an active virtual USD card. The guide listed PCI-compliant display of sensitive card numbers and simulated card authorizations among the app’s examples (L31–L34, L238–L284).
- In sandboxes, the `ReceivedCredit` test helper simulated an incoming ACH transfer from an external bank account into the financial account (L326–L340).
- The payment link example reused the connected account’s first active one-time `Price` without filtering by currency. It created a USD `Price` only when the lookup returned none. The customer was redirected to complete payment into the connected account (L342–L392).
- The payout example assumed the connected account’s external account was its financial account. It checked only the first external account and did not verify an existing destination against the financial account. If none existed, the sample used the first financial account’s first financial address to register its ABA details as a US external bank account (L394–L436).
- The payout request used the first available payments balance entry’s amount, specified USD and omitted an explicit destination. Moving funds to the financial account depended on the external account setup (L436–L450).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-examples-sample-app-2026-11-07|treasury/connect/legacy/v1/examples/sample-app · 2026-11-07]]
