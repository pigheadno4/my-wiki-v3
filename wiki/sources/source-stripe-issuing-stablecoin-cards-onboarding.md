---
title: "Stripe Issuing — Onboard and launch a stablecoin-backed card program"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/stablecoin-cards/onboarding"
raw_files:
  - "stripe-issuing-stablecoin-cards-onboarding-2026-11-07.md"
tags: [stripe, issuing, stablecoins, onboarding, launch]
---

## Access and approval

The November 7, 2026 [[stripe|Stripe]] [[stripe-issuing#Overview|Issuing]] guide says launching requires approval from Stripe, the sponsor bank and the card network. Contact Stripe Sales and sign the program addendum. Stripe then schedules kickoff and sets up the sandbox and Bridge developer account. A dedicated Stripe implementation expert guides the launch, and integration work can proceed alongside onboarding. After kickoff, use the program’s project board to track deadlines and submit documents for Stripe and partner review. This is program-level approval. See [[source-stripe-issuing-bridge-stablecoin-cards#Consumer and commercial onboarding|Bridge customer endorsement]] and [[source-stripe-issuing-global#Stablecoin-backed cards in public preview|global market context]] separately. [November guide, lines 7–25](../../raw/stripe-issuing-stablecoin-cards-onboarding-2026-11-07.md#L7-L25)

## Stages and typical timing

| Stage | Cardholder scope | Timing in the guide |
| --- | --- | --- |
| Kickoff | No cardholders. Build and test in a sandbox. | After signing the addendum |
| Production testing | Up to ten internal employees. | About two weeks after kickoff |
| Launch | External customers. The stage table lists no limit for that phase. | Typically six to eight weeks after kickoff |

The timeline describes the provider’s typical onboarding progression. The specific launch depends on completing the required reviews and is separate from [[source-stripe-issuing-stablecoin-cards#Market approval and launch|approval for the program’s markets]]. [November guide, lines 15–25](../../raw/stripe-issuing-stablecoin-cards-onboarding-2026-11-07.md#L15-L25)

## External launch requirements

- Test customer, Cardholder and Card creation and authorization/webhook handling in the sandbox and with internal employees in production. See [[source-stripe-issuing-stablecoin-cards-authorizations|stablecoin authorization and webhook handling]] and [[source-stripe-issuing-stablecoin-cards-testing|testing]].
- Present the issuing bank’s terms to each cardholder and record acceptance.
- Provide statements at least monthly, meet the card network’s support requirements or use Managed Support, and maintain a process to receive, resolve and report complaints each month. See [[source-stripe-issuing-stablecoin-cards-manage|servicing and reporting]].
- Obtain Stripe and its bank partners’ approval for marketing materials before publishing. Follow the [[source-stripe-issuing-commercial-compliance#Marketing, oversight and records|Issuing marketing guidelines]] and the additional stablecoin card guidelines provided during onboarding.

[November guide, lines 27–36](../../raw/stripe-issuing-stablecoin-cards-onboarding-2026-11-07.md#L27-L36)

## Raw Sources

- [[raw/stripe-issuing-stablecoin-cards-onboarding-2026-11-07|November 7, 2026 stablecoin card program onboarding guide]]
