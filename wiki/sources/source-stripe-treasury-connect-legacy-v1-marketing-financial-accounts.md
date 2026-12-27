---
title: "Stripe — Treasury for platforms messaging for legacy v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/marketing-financial-accounts"
raw_files:
  - "stripe-treasury-connect-legacy-v1-marketing-financial-accounts-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide covered how US platforms using legacy Treasury v1 should describe financial accounts, market cash back and disclose conditional FDIC pass-through insurance eligibility. It warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L9–L13).

## Key takeaways and detail locators

- Stripe described US Treasury as a stored-value product offered by Stripe Payments Company under its money transmission licenses in partnership with FDIC-insured banks. It cautioned that many states restricted banking terminology for entities without a bank or credit union charter (L13).
- The guide recommended terms such as “money management account,” “wallet” and “stored-value account.” It advised against calling the product a bank account, describing funds as deposits, claiming the platform paid or set interest, or suggesting users received banking services directly from partner banks (L15–L52).
- Platforms could calculate cash back using a customer’s business account balance. Stripe advised presenting it as a reward, avoiding interest or yield claims, comparisons to the Fed Funds Rate and suggestions that a partner bank passed interest through to users (L54–L65).
- Stripe recommended prominently disclosing that the cash back program could change and under what conditions, notifying existing customers whenever it changed and prominently displaying the calculation method in their Dashboard (L58–L61).
- Stripe described stored-value accounts held for users’ benefit with Fifth Third Bank, N.A. It approved conditional wording such as “Eligible for FDIC pass-through insurance” and warned against describing accounts as insured or coverage as guaranteed (L69–L71, L77–L83).
- Every eligibility claim required both disclosures. First, unless otherwise indicated, USD balances in business accounts could qualify only under FDIC rules and if pass-through requirements were met. Coverage was limited to USD 250,000 per depositor, per financial institution, for deposits in the same ownership category. Second, neither Stripe nor the platform was an FDIC-insured institution, and coverage protected only against failure of an FDIC-insured depository institution (L71–L74).
- The FAQ placed responsibility on customers to know which institutions held their funds. The FDIC could aggregate other business balances at the same institution toward the limit and generally counted personal accounts separately. Eligibility offered no protection against fraud or other financial loss. The FDIC made the final coverage determination at bank failure (L85–L90).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-marketing-financial-accounts-2026-11-07|treasury/connect/legacy/v1/marketing-financial-accounts · 2026-11-07]]
