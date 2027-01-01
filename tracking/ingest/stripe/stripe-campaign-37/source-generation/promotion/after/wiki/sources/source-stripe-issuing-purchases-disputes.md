---
title: "Stripe Issuing — Dispute captured card transactions"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/purchases/disputes"
raw_files:
  - "stripe-issuing-purchases-disputes-2026-11-07.md"
tags: [stripe, issuing, disputes, evidence, card-networks]
---

## Before filing

The November 7, 2026 [[stripe|Stripe]] guide covers issuer-side disputes under [[stripe-issuing#Disputes|Stripe Issuing]]. A user or their cardholder can dispute a transaction after the acquiring business captures it. The acquiring business decides whether to reverse an authorization. Stripe offers Dashboard and API filing, recommends the Dashboard for lower volumes and the API for higher volumes, and describes 30–90 days as typical for the process. Submit once with all required evidence. For consumer disputes such as not received, canceled or not as described, the cardholder must first try to resolve the issue with the business and include documentation of that attempt. Account for refunds in the amount disputed. Some reasons, such as Incorrect Amount, require a partial amount. [November guide, lines 9–27](../../raw/stripe-issuing-purchases-disputes-2026-11-07.md#L9-L27) · [Dispute amount, lines 57–59](../../raw/stripe-issuing-purchases-disputes-2026-11-07.md#L57-L59)

## Fraud intake and eligibility

The guide describes Visa and Mastercard fraud as cases where the cardholder denies participating. When the cardholder participated, such as in a scam, use another reason if they have dispute rights under it. Platforms must let connected accounts submit fraud disputes directly to Stripe through a dashboard provided using the API or embedded components, without restricting submission. Stripe reviews submitted fraud disputes for reimbursement. Stripe might block filing when local fraud protection is unavailable and the account holder has no network dispute rights. The guide says a platform that submits an obligated dispute fulfills that filing obligation even if Stripe blocks it. The Dashboard enables dispute filing only for eligible transactions, and an ineligible API request returns an error. [November guide, lines 29–49](../../raw/stripe-issuing-purchases-disputes-2026-11-07.md#L29-L49)

## Deadlines and lifecycle

| Network and reason | Deadline described in the guide |
| --- | --- |
| Visa, most fraud and processing errors | 110 days from the transaction date |
| Visa, Authorization | 65 days from the transaction date |
| Visa, most consumer cases such as Canceled, Not Received or Not as Described | 110 days from cancellation or expected delivery |
| Mastercard, Authorization, Incorrect Amount and Duplicate | 80 days from the transaction date |

The expiration section varies the clock by network and reason. The separate lifecycle text says an unsubmitted dispute expires after 110 days from transaction clearing. The diagram shows an unsubmitted expiration at 110 days and several paths with up to 30 days per step for the business response, counter-evidence, Stripe response, arbitration or network ruling. Use the network and reason-specific rules for filing deadlines. [Expiration, lines 51–55](../../raw/stripe-issuing-purchases-disputes-2026-11-07.md#L51-L55) · [Lifecycle, lines 61–85](../../raw/stripe-issuing-purchases-disputes-2026-11-07.md#L61-L85)

Evidence and metadata are editable while the dispute is `unsubmitted`. At `submitted`, no evidence or supplemental evidence can be added, but metadata remains editable. Network and bank adjudication can resolve the dispute to `won` or `lost`. The guide's general lifecycle says a win requires reimbursement and a loss leaves reimbursement discretionary. Its later US platform section describes separate regulatory liability considerations. The diagram labels a rejection after submission as `lost`. The rejection prose says eventual `expired`. The capture does not reconcile those descriptions. [Lifecycle, lines 67–89](../../raw/stripe-issuing-purchases-disputes-2026-11-07.md#L67-L89) · [Rejection, lines 115–125](../../raw/stripe-issuing-purchases-disputes-2026-11-07.md#L115-L125)

## US regulatory protection

The US-platform section conditions additional protection on the account, location or card type. Stripe describes Regulation Z protection for certain unauthorized credit-card use, including on business-purpose cards, and a general USD 50 liability cap for unauthorized use. Under Regulation E, Stripe says covered consumer electronic fund transfers can require provisional credit depending on the investigation, which can take 45 or 90 days depending on the case. The guide says provisional credit becomes permanent if the dispute remains unresolved beyond the required timeframe. It separately describes network adjudication and a further Stripe investigation into eligible cardholder protection when the platform is held liable. These are the archived provider's descriptions. See the separate [[source-stripe-issuing-consumer-compliance#Support, disputes, and statements|Consumer Credit and Debit or Prepaid program guidance]] and [[source-stripe-issuing-dispute-settlement-details#Signed money movement|settlement records]]. [November guide, lines 91–113](../../raw/stripe-issuing-purchases-disputes-2026-11-07.md#L91-L113)

## Related

- [[source-stripe-api-issuing-disputes-create]], [[source-stripe-api-issuing-disputes-update]] and [[source-stripe-api-issuing-dispute-submit]] for the separate draft, edit and submission operations.
- [[source-stripe-api-issuing-disputes-object#Evidence, status and outcomes|Dispute object, evidence, status and outcome fields]]. The capture lists examples of rejection and loss by reason. [Rejection and loss examples, lines 115–168](../../raw/stripe-issuing-purchases-disputes-2026-11-07.md#L115-L168)

## Raw Sources

- [[raw/stripe-issuing-purchases-disputes-2026-11-07|November 7, 2026 Issuing disputes guide]]
