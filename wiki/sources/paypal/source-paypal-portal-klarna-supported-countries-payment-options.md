---
title: "PayPal · Klarna · Supported countries and payment options"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/reference/supported-countries-payment-options"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/reference/supported-countries-payment-options-2027-01-01.md"
tags: [paypal, apm, klarna, eligibility, currencies]
---

## Overview

The limited-release reference lists 23 merchant locations separately from 16 buyer rows. Its payment tables are specific to individual products and currencies (lines 16–76).

## Key takeaways

- Merchant codes are BE, BG, CY, CZ, DK, EE, FI, GR, HU, IE, LV, LI, LT, LU, MT, NL, NO, PL, PT, RO, SK, SI and SE (lines 22–44).
- The buyer table defines Pay Later as 14–30 days, Pay in 3 as equal installments, Fair Financing as 6–36 months and Pay Now as an instant bank transfer (lines 50–57).

## Details

### Buyer options and amounts

Ranges below are minimum to maximum in the row’s currency. A dash corresponds to NA. Financing availability is listed separately (lines 59–128).

| Buyer | Currency | Pay Later | Pay in 3 | Pay Now |
|---|---|---|---|---|
| AT, DE | EUR | 0.10–5,000 | — | 0–15,000 |
| BE | EUR | 1–1,500 new, 1–2,500 returning | — | 0–15,000 |
| DK | DKK | 1–50,000 | 350–50,000 | — |
| FI | EUR | 1–5,000 | — | — |
| FR, PT | EUR | — | 35–1,000 | — |
| IT, ES | EUR | — | 35–1,000 | 0–15,000 |
| NL | EUR | 1–5,000 | — | 0–15,000 |
| NO | NOK | 1–75,000 | — | — |
| PL | PLN | 1–7,000 | — | — |
| SE | SEK | 1–100,000 | — | 0–150,000 |
| CH | CHF | 1–1,000 | — | 0–15,000 |
| GB | GBP | 1–600 | 25–1,000 | — |
| US | USD | — | — | — |

Fair Financing minimums at six and 36 months respectively are EUR 25 and 1,500 in AT, FI and DE, NOK 250 and 15,000 in NO, and SEK 250 and 15,000 in SE. Klarna sets the maxima (lines 107–115).

> [!warning] Contradiction · Merchant and buyer markets on January 1, 2027
> The [[source-paypal-portal-klarna-overview|overview]] describes Europe and North America for merchants (line 70). The merchant list names only European countries (lines 16–44). The US appears as a buyer row with all four options marked NA (line 76). These pages cannot establish US merchant eligibility or a US buyer plan. The overview’s four-installment and card options also lack a matching country column.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/reference/supported-countries-payment-options-2027-01-01|Klarna · Supported countries and payment options · January 1, 2027]] — PayPal Developer, limited release
