---
title: "Stripe — Treasury for platforms fraud guide (legacy v1)"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/examples/fraud-guide"
raw_files:
  - "stripe-treasury-connect-legacy-v1-examples-fraud-guide-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide covered fraud prevention, liability and incident response for legacy v1 Treasury for platforms. Stripe warned against building new v1 integrations because v1 lacked many v2 features. The guide required platforms to verify connected accounts at signup and continuously monitor transactions for risk (L9–L19).

## Key takeaways and detail locators

- The first-party ACH debit example showed how spending funds before an unauthorized-debit return left the originating account negative (L25–L36). In the third-party examples, the platform might avoid liability for an incoming ACH credit or wire because the originating institution usually could not recall it, though compliance and reputational risks remained (L38–L52). In the ACH debit example, the fraudulent actor used the connected account’s financial account to pull funds from a third party’s external account and then spent or withdrew them. When the third party’s bank returned the payment to its owner, the platform had to repay the bank and absorb the loss (L42–L43, L58–L64).
- The guide described inbound RTP credits as irreversible, available around the clock and settled within seconds. It recommended size limits and real-time monitoring. In the force-capture or overcapture example, the issuer lacked dispute rights and bore any negative card account balance (L54, L66–L76).
- Stripe recommended extra identity and bank ownership checks, account security controls and manual risk reviews. For accounts also using Stripe for payments, it recommended limiting faster payouts to trustworthy accounts. It also advised restricting pull funding, limiting ACH debit amounts until trust was established and scheduling new-account payouts at least 4 days after ACH debits. It said most ACH debit returns occurred within 4 business days (L82–L93). Monitoring metrics and issued-card controls appear at L109–L142.
- Stripe said it blocked movements its models identified as high risk and disabled `inbound_transfers`. In rare cases of serious fraud, it also disabled `outbound_transfers`, `outbound_payments`, `card_issuing` and `intra_stripe_flows`. Disabled features showed `restricted_other` with reason `automated_fraud_prevention`. Stripe advised monitoring by webhook and investigating restrictions. Its controls left platform liability and risk management responsibility unchanged (L99–L107).
- Optional inbound transfer holds could apply before bank submission or after submission but before funds were released. Cancellation was possible only before submission. The guide invited email requests for preview access to inbound transfer holds and, separately, received debit disablement. Neither invitation established account access (L151–L165, L182–L192).
- Stripe could block creation of a same-day inbound transfer for high fraud risk. The `inbound_transfer_not_same_day_eligible` error meant Stripe could not guarantee same-day settlement. The guide advised retrying with standard ACH submission (L167–L169).
- For suspected fraudulent `ReceivedDebit` transactions, the guide advised processing a `DebitReversal` and required reversal within 2 business days of the original transaction (L171–L180). Separately, it required notifying Stripe of any ACH debit return request at least 24 hours before the settlement date. Issued-card disputes could be filed through the Dashboard or API until 110 days after capture. Stripe advised closing and replacing suspected compromised cards (L212–L219).
- For suspected account fraud or takeover, the guide directed platforms to restrict `outbound_flows` pending verification. For confirmed fraudulent accounts, it directed them to disable both `outbound_flows` and `inbound_flows`. A zero-balance account could then be closed (L194–L202).
- For a compromised legitimate account, platforms were to expire sessions, disable logins, verify the owner’s identity and help reset credentials before restoring access and features once secure. Reimbursement depended on the platform’s policies, which it was to communicate clearly. Stripe also advised checking other accounts for the same vulnerability and revising controls (L204–L210, L221–L223).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-examples-fraud-guide-2026-11-07|treasury/connect/legacy/v1/examples/fraud-guide · 2026-11-07]]
