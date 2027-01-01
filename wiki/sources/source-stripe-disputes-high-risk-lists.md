---
title: "Stripe — High Risk Merchant Lists (MATCH and VMSS)"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-06
original_format: webpage
raw_files:
  - "stripe-disputes-match-2026-11-07.md"
  - "stripe-disputes-high-risk-lists-2026.md"
tags: [stripe, disputes, match, vmss, tmf, high-risk, chargebacks, fraud, mastercard, visa]
---

## Summary

The May 2026 summary uses broad processor wording. See the [[#November 2026 Stripe MATCH and VMSS guide|November 2026 guide]] for the separate scope of acquirer screening, reporting and processor decisions.

Criteria and implications for inclusion in Mastercard's MATCH and Visa's VMSS Terminated Merchant File (TMF) databases. All processors must check and report to these databases.

## MATCH (Mastercard Alert to Control High-risk Merchants)

### Qualitative Criteria (11 codes)

| Code | Reason |
| --- | --- |
| 1 | Account Data Compromise |
| 2 | Common Point of Purchase |
| 3 | Laundering |
| 7 | Fraud Conviction |
| 8 | Mastercard Questionable Merchant Audit Program |
| 9 | Bankruptcy/Liquidation/Insolvency |
| 10 | Violation of Standards |
| 11 | Merchant Collusion |
| 12 | PCI DSS Non-Compliance |
| 13 | Illegal Transactions |
| 14 | Identity Theft |

### Quantitative Criteria (2 codes — most common)

| Code | Reason | Threshold |
| --- | --- | --- |
| 4 | Excessive Chargebacks | >1% of Mastercard transactions in a calendar month AND ≥$5,000 in chargebacks |
| 5 | Excessive Fraud | ≥8% fraud-to-sales ratio AND ≥10 fraudulent transactions AND ≥$5,000 in a calendar month |

**Key details**:
- Counts only Mastercard transactions (even though MATCH applies to all networks)
- Month = calendar month (not rolling)
- Must be added within 1 business day of termination
- Qualifies retroactively: if thresholds were met in February and relationship ends in September, still must be reported
- Chargebacks reversed or won by merchant still count

### MATCH Removal

The May 2026 capture supplies the automatic-purge wording below. See the [[#MATCH reporting and removal|November 2026 MATCH guidance]] for removal by the listing acquirer and the dated five-year active-listing wording above that section.

Can only be removed if:
- Added in error, OR
- Code 12 (PCI) and business is now compliant

Records auto-purged after **5 years**.

## VMSS (Visa)

### Qualitative Criteria (13 codes, codes 23–35)

Transaction laundering, illegal transactions, Visa risk compliance, merchant collusion, CPP data compromise, fraud conviction, bankruptcy, violation of agreement, Visa rules violation, PCI/PA-DSS noncompliance, account data compromise, identity theft, Visa disqualification.

### Quantitative Criteria (2 codes — most common)

See the [[#VMSS reporting, removal and processing|November 2026 VMSS guidance]] for the inadequate-remediation qualification and the exact amount-ratio descriptions.

| Code | Reason | Threshold |
| --- | --- | --- |
| 21 | Excessive Fraud | $250,000 fraud amount AND 1.8% (180 bps) fraud-to-sales ratio in a single month |
| 22 | Excessive Disputes | 1,000 dispute count AND 1.8% (180 bps) dispute-to-sales ratio in a single month |

### VMSS Removal

The retained May summary follows. See the [[#VMSS reporting, removal and processing|November 2026 VMSS guidance]] for active listing length and correction by the reporting bank.

Only if added in error. No auto-purge timeline mentioned.

## Stripe's Policy

The May 2026 summary below combines the two networks. See the [[#MATCH reporting and removal|November 2026 MATCH guidance]] for proof-based consideration and the [[#VMSS reporting, removal and processing|November 2026 VMSS guidance]] for Stripe's separate VMSS wording and the network's identity-theft flag.

- Cannot process for MATCH/VMSS listed businesses unless extenuating circumstances (e.g. identity theft victim)
- Cannot remove a merchant added for excessive chargebacks/fraud even if issues are remediated

## November 2026 Stripe MATCH and VMSS guide

The November 7 [[stripe]] terminated merchant files guide says acquirers screen applicants and report qualifying terminations, and most processors reject a listed business or principal owner. Listings are active for five years. The originating acquiring bank controls correction or removal requests. The May capture assigned screening and reporting to processors in broader terms and explicitly described an automatic purge for MATCH. The November capture describes active listing length for both databases (November raw lines 5–19 and 133–143; May raw lines 8–14 and 96–103).

### MATCH reporting and removal

The dated guide calls for listing a qualifying merchant within one business day of termination or eligibility. Code 4 requires Mastercard chargeback count above 1% of Mastercard sales transaction count and chargebacks totaling at least 5,000 USD in the same calendar month. Code 5 requires a fraud-to-sales dollar volume ratio of at least 8%, at least ten fraudulent transactions and at least 5,000 USD in fraudulent volume in the same calendar month. Other networks can separately request listing. Account closure does not prevent listing if qualification or official termination occurs months afterward. In the guide’s numerical example, winning or reversing the chargebacks later leaves qualification unchanged. Stripe does not disclose MATCH database information to users (November raw lines 17–76).

The originating acquirer can remove an erroneous MATCH listing or a Code 12 listing after verifying full PCI DSS compliance. The November guide generally excludes MATCH-listed merchants from Stripe processing and describes case-by-case consideration on proof of extenuating circumstances, such as verified identity theft (November raw lines 78–92).

### VMSS reporting, removal and processing

The November guide describes reporting the business and principal owners. The Code 21 description requires 250,000 USD in fraud and a 1.8% fraud-to-sales amount ratio in one month, with inadequate remediation. Code 22 requires 1,000 disputes and a 1.8% dispute-to-sales amount ratio in one month, also with inadequate remediation (November raw lines 94–104 and 124–131).

Visa offers no direct merchant appeal. The listing bank can correct or remove an erroneous entry. Later chargeback remediation alone does not qualify for removal. The guide says a VMSS listing generally disqualifies Stripe processing. VMSS Code 34 describes the network's identity-theft flag for stolen application details. The November guide expressly describes proof-based processing consideration in its MATCH section. The May VMSS guidance separately mentions possible extenuating circumstances (November raw lines 90–106 and 119–143; May raw lines 158–170).

## Related Pages

- [[stripe-high-risk-merchant-lists]] — concept page
- [[disputes]] — dispute rate and chargeback management
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-disputes-match-2026-11-07|November 2026 capture]]

- [[stripe-disputes-high-risk-lists-2026]] — verbatim MATCH and VMSS criteria page
