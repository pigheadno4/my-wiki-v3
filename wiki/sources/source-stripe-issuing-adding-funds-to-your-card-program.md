---
title: "Stripe Issuing card program funding options"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/adding-funds-to-your-card-program"
raw_files:
  - "stripe-issuing-adding-funds-to-your-card-program-2026-11-07.md"
tags: [stripe, issuing, funding, connect]
---

## Overview

[[stripe|Stripe]] Issuing requires funds in the Issuing balance for card spend. This November 2026 guide compares bank top-ups with transfers from Stripe Payments balances or Connect platform Issuing balances. Defaults are US pull top-up and UK/Europe push top-up. See [[stripe-issuing#Funding|Issuing funding]] and [[source-stripe-issuing-funding-balance|direct balance funding]] (raw lines 9–40).

## Bank top-ups

- **Pull, US.** Pull from an external bank account. Availability can take up to five business days, with expedited transfers available in some cases. The guide describes Dashboard and [[source-stripe-api-topups-create#Create a Top-up|Top-up API]] routes for direct and Connect integrations. A platform's connected accounts initiate pulls through the API only (raw lines 42–50).
- **Push, UK/Europe and US preview.** Push to Stripe-provided bank details without adding the external bank account to Stripe. The guide lists US same-day wire or ACH credit transfer in preview, UK Bacs/FPS/CHAPS and European SEPA Credit Transfer. Speed depends on the rails and early top-ups may take longer. This overview says a connected account can view routing information only through List Funding Instructions. It separately describes Dashboard and Create/List access generally (raw lines 52–71). See [[source-stripe-api-issuing-funding-instructions#API routes|Funding Instructions API]].

The separate [[source-stripe-issuing-connect-funding|Connect funding guide]] illustrates platform Create Funding Instructions requests with connected-account headers in its US, EU and UK examples. That is a platform operation in connected-account context. Keep it separate from this overview's statement about a connected account viewing routing details (Connect funding raw lines 120–132, 221–235 and 322–336).

## Preview balance transfers

Stripe balance transfers use Payments proceeds and require Stripe payment processing. The guide describes instant US availability and settlement within one business day in the UK and Europe. Connected accounts initiate through the API only. A payout is a separate route for withdrawing excess Issuing funds (raw lines 73–85).

Connect balance transfers require Connect. The overview describes instant transfers to or from the connected account's Issuing balance using the platform's Issuing balance. A US example diagram additionally shows a platform Issuing balance transferring to a connected account's Stripe balance, as well as to its Issuing balance. The prose and diagram leave the shared scope of those destination types unresolved. The example does not establish live eligibility or settlement. See [[source-stripe-issuing-funding-post-fund|post-fund arrangements]] for a separate funding model (raw lines 87–123).

## Raw Sources

- [[raw/stripe-issuing-adding-funds-to-your-card-program-2026-11-07|November 7, 2026 capture]]
