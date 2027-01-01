---
title: "Stripe — High Risk Merchant Lists (MATCH & VMSS)"
type: concept
category: framework
tags: [stripe, match, vmss, tmf, high-risk, chargebacks, fraud, mastercard, visa, merchant-risk]
---

## Overview

Terminated Merchant File (TMF) databases are maintained by card networks to track accounts closed for high chargebacks or rule violations. All processors must check these databases at onboarding and report terminated merchants who meet criteria. Being listed effectively bars a business from most processors.

The two major lists:
- **MATCH** — Mastercard Alert to Control High-risk Merchants
- **VMSS** — Visa's equivalent TMF database

November 2026 Stripe guidance assigns applicant screening and reporting qualifying terminations to acquirers. It separately says most processors reject listed businesses or principal owners. See [[source-stripe-disputes-high-risk-lists#November 2026 Stripe MATCH and VMSS guide]].

## MATCH (Mastercard)

### Qualitative Criteria (11 codes)

Breaches of network rules: account data compromise, common point of purchase, laundering, fraud conviction, Mastercard audit program, bankruptcy, standards violation, merchant collusion, PCI DSS non-compliance, illegal transactions, identity theft.

### Quantitative Thresholds (most common, codes 4 & 5)

| Code | Trigger |
| --- | --- |
| 4 — Excessive Chargebacks | >1% of **Mastercard** transactions in a calendar month AND ≥$5,000 in chargebacks |
| 5 — Excessive Fraud | ≥8% fraud-to-sales ratio AND ≥10 fraudulent transactions AND ≥$5,000 in a calendar month |

**Important nuances**:
- Only Mastercard transactions count toward code 4 threshold
- Month = calendar month (not rolling 30 days)
- Qualification is retroactive: qualifying in February requires reporting even if relationship ends in September
- Reversed/won chargebacks still count toward the threshold
- Must report within 1 business day of termination

### MATCH Removal

Only two valid removal reasons:
1. Added in error
2. Code 12 (PCI non-compliance) and business achieved compliance

Records auto-purged after **5 years** by Mastercard.

The November 2026 guide gives a five-year active-listing period. The explicit automatic-purge wording belongs to the May MATCH capture. The November guide limits removal to the originating acquirer for an erroneous entry or a Code 12 listing after verified PCI DSS compliance. See [[source-stripe-disputes-high-risk-lists#MATCH reporting and removal]].

## VMSS (Visa)

### Qualitative Criteria (13 codes, 23–35)

Similar to MATCH: laundering, illegal transactions, Visa risk compliance, collusion, CPP data compromise, fraud conviction, bankruptcy, agreement violation, Visa rules violation, PCI/PA-DSS noncompliance, data compromise, identity theft, Visa disqualification.

### Quantitative Thresholds (codes 21 & 22)

| Code | Trigger |
| --- | --- |
| 21 — Excessive Fraud | $250,000 fraud amount AND 1.8% fraud-to-sales ratio in a single month |
| 22 — Excessive Disputes | 1,000 dispute count AND 1.8% dispute-to-sales ratio in a single month |

**Note**: VMSS thresholds are much higher than MATCH (volume-based, not ratio-only). Removal only if added in error.

The November 2026 Code 21 and Code 22 descriptions include inadequate remediation. For a single month, Code 21 gives 250,000 USD fraud and a 1.8% fraud-to-sales amount ratio. Code 22 gives 1,000 disputes and a 1.8% dispute-to-sales amount ratio. See [[source-stripe-disputes-high-risk-lists#VMSS reporting, removal and processing]].

## Stripe's Position

- Cannot process for MATCH/VMSS listed businesses except for identity theft victims
- Cannot remove merchants added for quantitative criteria even after remediation
- Contact Stripe support for dispute assistance

The November 2026 guide generally disqualifies MATCH-listed and VMSS-listed merchants from Stripe processing. It expressly describes proof-based consideration for MATCH, such as verified identity theft. Its separate VMSS Code 34 describes a network identity-theft flag. The earlier May VMSS capture separately mentioned possible extenuating circumstances. See [[source-stripe-disputes-high-risk-lists#VMSS reporting, removal and processing]].

## Sources

- [[source-stripe-disputes-high-risk-lists]] — MATCH and VMSS criteria, removal rules, Stripe policy
