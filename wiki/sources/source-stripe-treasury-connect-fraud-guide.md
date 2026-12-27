---
title: "Stripe — Manage fraud in Treasury for platforms and Issuing"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/fraud-guide"
raw_files:
  - "stripe-treasury-connect-fraud-guide-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described fraud prevention for platforms that managed connected account risk and were responsible for losses on their Treasury and Issuing programs. Platforms retained responsibility for designing and operating their prevention programs. Stripe’s automatic controls supplemented those programs without changing loss liability (L7–L25).

## Key takeaways and detail locators

- Stripe’s automatic controls required no rules. Stripe could block a risky inbound transfer and restrict `inbound_transfers`. In rare cases of serious suspected fraud, typically involving a new account, it could also restrict `outbound_transfers`, `outbound_payments`, `spend_card` and `charge_card`. For Issuing, Stripe could block the highest-risk authorizations or suspected card testing. The guide reported that these controls usually affected less than 0.5% of authorizations (L15–L15, L25–L37).
- An inbound bank debit could fund a financial account before the bank returned it. If the holder spent or withdrew the funds before Stripe received the return and the account went negative, the platform could be liable. The return window ran from funds availability to the final return deadline and varied by rail and reason. For US ACH debits, the guide gave examples of a few business days for insufficient funds and up to 60 days for unauthorized consumer debits (L45–L49).
- The guide recommended verifying accounts before funding, monitoring suspicious bank linking, returns and negative balances, and considering tighter limits or manual review for new accounts. During the return window, platforms could limit or delay outbound transfers, payments or Issuing spend after risky funding (L53–L66).
- In authorized push payment (APP) fraud, a deceived account holder approved the payment. The guide recommended checking new or changed recipients, unusual payments and account takeover signals before funds left, then providing reporting, investigation and recovery procedures. Platforms could consider temporary outbound restrictions during investigation (L70–L81, L91–L100).
- UK platforms supporting outbound Faster Payments or other local push-payment flows could face reimbursement obligations for eligible APP scam claims under UK rules and program terms, even when authorized payments passed standard controls. The guide advised confirming applicability with Stripe and legal teams (L83–L87).
- Platforms could also be liable when a connected account received and moved APP fraud proceeds. Large or rapid incoming credits followed by attempts to send funds quickly to a new or changed recipient could indicate a mule or compromised account. The guide recommended reviewing recent activity and considering outbound restrictions during investigation (L102–L108).
- The guide marked paid risk tooling as private preview. Platforms using the optional paid Radar for platforms product could configure rules for inbound transfers and received credits. A `review` action added an item to Dashboard Radar Review without blocking the transfer, removing capabilities or restricting movement. A pause prevented outflows from all connected account balances, including transfers and withdrawals, pending the platform’s assessment of what to do next (L110–L132).
- Suggested review rules included elevated transaction risk, more than five unauthorized returns in a day, or an inbound amount above USD 10,000 on an account less than two days old. Suggested pauses used `highest` account risk alone or together with `highest` transaction risk. These were configuration examples. The guide advised confirming syntax in the rule builder (L125–L125, L134–L172).
- For platforms using Issuing, the guide described a separate Radar product for issued cards with authorization risk signals, blocking or challenge rules, SMS challenges for elevated risk and possible card compromise alerts (L174–L183).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-fraud-guide-2026-11-07|treasury/connect/fraud-guide · 2026-11-07]]
