---
title: "Stripe — How Capital for Platforms Works"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/how-capital-for-platforms-works"
raw_files:
  - "stripe-capital-how-capital-for-platforms-works-2026-11-07.md"
tags: [stripe, capital, connect, financing, underwriting, repayment]
---

## Platform program and eligibility

In the November 7, 2026 [[stripe|Stripe]] overview, [[stripe-capital|Capital for platforms]] offers financing to eligible connected accounts through Connect in Australia, Canada, France, Germany, the UK and the US. Stripe and its financing partners manage eligibility, underwriting, pricing, funding, servicing and collections. Stripe reviews connected accounts daily using their platform payment activity (raw lines 7–34 and 222–235).

The general eligibility table describes a for-profit business in a supported country with a local address and good standing, at least three months of Stripe payments with the platform, local-currency annual volume of at least 5,000 and monthly average of at least 1,000. The applicant must be a representative, controller or director, age 18 or older with at least 25% ownership. These criteria do not guarantee an offer. Stripe also weighs processing consistency, growth, customer breadth and dispute rate (raw lines 222–235).

## Financing terms by market

Offers typically pair principal with a flat fee, a specified withholding rate and, where applicable, a periodic minimum. Funding remains subject to review and approval. The lifecycle table's one-to-two-business-day bank timing is an overview statement and does not establish approval or deposit from acceptance alone (raw lines 28–57 and 184–220).

| Connected account market | Terms in the dated guide |
| --- | --- |
| US | Celtic Bank or Lead Bank flex loans have 60-day minimums and shortfall bank debits. Their fixed-term loans use imported outside-Stripe payment data, weekly minimums and capped withholding. YouLend merchant cash advances purchase future receivables and have no regular debits. The Celtic Bank or Lead Bank line of credit is private preview, with separately described draws repaid in nine monthly payments and the limit reevaluated every 90 days (raw lines 59–68). |
| AU and CA | Fundbox loans have 30-day minimums and shortfall bank debits. The guide excludes New Zealand connected accounts, Saskatchewan connected accounts and Quebec sole proprietors within the respective country sections. If a refill is accepted, its proceeds first pay the previous balance (raw lines 70–122). |
| DE and FR | YouLend GmbH or YouLend SAS loan advances have contractual weekly minimums. Each country table specifies no bank debit for a shortfall, qualifying the guide's general minimum-payment description. The DE table lists a soft check at application and a hard check on funding. The FR table lists no credit check (raw lines 124–186 and 286–292). |
| GB | YouLend cash advances are for sole proprietors, individuals and unincorporated entities. The cash advance has no minimum and the table lists a soft check at application and hard check upon funding. Incorporated entities can receive a loan advance with a weekly minimum and no credit check. Neither type has a shortfall bank debit in the table (raw lines 188–220). |

For DE, FR and GB refills, the original financing stays active and YouLend applies the new withholding rate to it until the original clears. The guide describes periodic reevaluation, with no guaranteed new offer after early payoff (raw lines 149–151, 180–182, 216–218 and 294–302).

> [!warning] Contradiction
> The platform overview describes refills around 80% repaid. The November reporting guide uses around 75%. The dedicated Refills guide describes substantial repayment progress. These captures give no single exact trigger. See [[source-stripe-capital-reporting#Dashboard funnel, eligibility and export]].

For Germany, France and the UK, the platform guide says applicants who are directors **and** beneficial owners must provide a personal guarantee (raw lines 133, 164 and 193). The separately scoped [[source-stripe-capital#Country-specific eligibility and repayment|direct German financing guide]] says director **or** beneficial owner ([direct guide raw line 408](../../raw/stripe-capital-2026-11-07.md#L408)). Each phrase belongs to its stated program. These captures do not establish the guarantee requirement for an individual offer.

Stripe's dated guidance says some platforms may need a German credit-broker license or French IOBSP registration before going live. It does not determine any individual platform's obligations (raw lines 124–159).

- [[source-stripe-capital-mca-marketing-guidelines#Credit checks and guarantees]] — Separate guidance for marketing copy about credit checks and guarantees, with country and financing-type qualifications.

## Offer acceptance, visibility and servicing

A connected account must accept an offer through a Stripe-hosted Capital page or embedded component. Stripe-branded offers can appear directly in full Dashboard and cannot be disabled there. The Stripe-branded Express route is limited to US connected accounts. Express settings can manage future offers while previously sent offers remain active until expiration. Stripe separately presents no-code, embedded and API integration paths (raw lines 237–264).

The guide routes financing balances, transactions and repayment progress to hosted or embedded UI or API reporting. It distinguishes marketing emails in selected markets from application and transactional notices and directs servicing and support to Stripe and its partners (raw lines 266–302).

- [[source-stripe-capital-servicing#Routine support by connected-account market]] — The focused November servicing guide lists market-specific contacts and financing-partner routes.

## Related Pages

- [[stripe-capital#Capital for platforms]] — program, integration and servicing routes.
- [[source-stripe-capital]] — separate direct business financing guide.
- [[source-stripe-capital-getting-started]] — integration mode comparison.
- [[source-stripe-capital-connect-integration]] — effects for connected accounts, payouts and reporting.
- [[source-stripe-api-capital-connect-financing-object]] — Financing Offer API object and lifecycle.

- [[source-stripe-capital-api-integration]] — Build a custom Capital program.

- [[source-stripe-capital-embedded-component-integration]] — Set up an embedded components integration.

- [[raw/stripe-capital-getting-started-enable-financial-account-payouts-2026-11-07]] — Capital for Platforms Financial Accounts v1/v2 setup selector.

- [[source-stripe-capital-import-non-stripe-data]] — Import non-Stripe data into Capital underwriting.

- [[source-stripe-capital-launch-checklist]] — Track progress on launching your Capital program.

- [[source-stripe-capital-marketing]] — Marketing your Capital program.

- [[source-stripe-capital-no-code-integration]] — Set up a no-code integration.

- [[source-stripe-capital-promotional-tile]] — Capital promotional tile component.

- [[source-stripe-capital-refills]] — Refills.

- [[source-stripe-capital-regulatory-compliance]] — Regulatory compliance guidelines.

- [[source-stripe-capital-replacements]] — Replacements.

- [[raw/stripe-capital-reporting-and-reconciliation-2026-11-07]] — Capital reporting and reconciliation navigation.

- [[source-stripe-capital-testing]] — Testing Capital.

## Raw Sources

- [[raw/stripe-capital-how-capital-for-platforms-works-2026-11-07|Stripe — How Capital for Platforms Works, captured November 7, 2026]]
