---
title: "Stripe Issuing — Issuing watchlist"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/issuing-watchlist"
raw_files:
  - "stripe-issuing-issuing-watchlist-2026-11-07.md"
tags: [stripe, issuing, cardholders, verification, sandbox]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes automatic screening of relevant Issuing user data against US and international sanctions lists. Screening can occur at onboarding, when lists change or when a Cardholder is created or updated. A flag opens a manual review. During that review, all cards for the flagged Cardholder decline authorizations with `cardholder_verification_required`. Stripe says it updates information about flagged Cardholders within 24 hours. That timing refers to the information update. See [[stripe-issuing#Cardholders and cards]] and the [[source-stripe-api-issuing-cardholders-object#Status, verification and decline reasons|Cardholder object status reference]] (raw lines 9–15).

## Review states and notifications

Listen for `issuing_cardholder.updated`. The guide describes these outcomes for `requirements.disabled_reason` (raw lines 17–67).

| Reason | Guide behavior |
| --- | --- |
| `under_review` | Screening starts when a user creates or updates a Cardholder. The fixture has an empty `past_due` list. |
| `null` | The automated review typically clears the Cardholder within a few seconds. The example shows no past-due requirements. |
| `listed` | Stripe identifies a possible match. `requirements.past_due` identifies further information to provide before authorizations can proceed. The fixture requests the individual’s date-of-birth components. The guide describes a Dashboard Cardholder banner and an email requesting more information. |
| `rejected.listed` | If Stripe rejects a listed Cardholder, the guide shows this reason with `status=blocked`. |

## Date of birth, physical shipment, and sandbox testing

The guide recommends supplying a date of birth at Cardholder creation, since analysts must otherwise contact the platform or Cardholder for it in the reviews described. Stripe ships an optional physical card only after completing onboarding screening and determining that it does not hit the watchlist (raw lines 69–72).

In a sandbox, create a Cardholder with date of birth `1900-01-01` to simulate an OFAC watchlist hit. The guide uses this simulation for testing the Cardholder update webhook, UI changes for the different disabled reasons and communications during review (raw lines 74–84).

## Raw Sources

- [[raw/stripe-issuing-issuing-watchlist-2026-11-07|November 7, 2026 capture]]
