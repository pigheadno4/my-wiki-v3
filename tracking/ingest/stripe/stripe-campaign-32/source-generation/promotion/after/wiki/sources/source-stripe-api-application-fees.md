---
title: "Stripe — Connect Application Fees API overview"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/application_fees"
raw_files:
  - "stripe-changelog-clover-2026-02-25-settlement-type-2026-11-07.md"
  - "stripe-api-application-fees-2026-11-07.md"
tags: [stripe, connect, application-fees, refunds, api-v1, webhooks]
---

## Summary

The November 7, 2026 Stripe overview says that when a Connect platform collects its own transaction fee on a charge made for a user, Stripe creates an Application Fee object in the platform's account. This object represents the fee the platform collects and has its own retrieval and refund routes. Stripe's processing fees are a separate concept (raw lines 19–27).

- [[raw/stripe-connect-marketplace-2026-11-07]] — Exact November Connect platform-MoR Marketplace overview.

## Endpoints and events

The overview lists `GET /v1/application_fees/{id}` to retrieve a fee and `GET /v1/application_fees` to list fees (raw lines 7–15). It documents `application_fee.created` when an application fee is created on a charge. `application_fee.refunded` covers an application fee refunded through a charge refund or directly through fee refunds, including partial refunds. The event description is scoped to situations where the application fee is refunded (raw lines 17–25).

- [[source-stripe-api-fee-refunds-create]] — Create an Application Fee Refund endpoint.

- [[source-stripe-connect-platform-pricing-tools-testing#November 2026 testing Connect platform pricing schemes]] — Sandbox testing of Connect dynamic pricing schemes and scoped test behavior.

### February 2026 Clover Application Fee settlement type

The February 25, 2026 Clover changelog adds the returned `ApplicationFee.settlement_type` for platform reporting and reconciliation. `net_settled` means the fee is settled at charge time. `gross_settled` means it is settled at the end of a billing cycle. The release describes the settlement basis and leaves the cycle length, exact settlement amount and bank payout timing unspecified (changelog raw lines 9–25).

The REST table lists the addition on `ApplicationFee`, and the direct upgrade uses `Stripe-Version: 2026-02-25.clover`. See [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]] (changelog raw lines 29–33 and 79–86).

## Related Pages

- [[stripe]]
- [[stripe-refunds#Connect|Connect charge refunds]]
- [Collecting application fees](https://docs.stripe.com/connect/direct-charges.md#collect-fees)

- [[raw/stripe-connect-direct-charges-2026-11-07]] — Exact November Connect direct-charge integration guide.

- [[source-stripe-connect-marketplace-tasks-app-fees#November 2026 Marketplace application fees]] — Dated Marketplace application fee and platform balance treatment.

## Related raw API references

- [[raw/stripe-api-application-fees-object-2026-11-07|Application Fee object]]
- [[raw/stripe-api-application-fees-retrieve-2026-11-07|Retrieve an application fee]]
- [[raw/stripe-api-application-fees-list-2026-11-07|List application fees]]
- [[raw/stripe-api-fee-refunds-2026-11-07|Fee Refunds API family]]

- [[raw/stripe-changelog-2013-12-03-application-fees-provide-expandable-account-field-2026-11-07]] — 2013-12-03 historical Stripe API change. Application fees now provide an expandable account field to obtain user details.

- [[raw/stripe-changelog-2014-07-26-application-fees-include-refunds-sublist-refunds-field-2026-11-07]] — 2014-07-26 historical Stripe API change. Application fees now include a sublist of refunds through the refunds field.

- [[raw/stripe-changelog-2013-12-03-2026-11-07]] — Historical 2013-12-03 release navigator and linked change notes.

## Raw Sources

- [[raw/stripe-changelog-clover-2026-02-25-settlement-type-2026-11-07|February 25, 2026 Clover Application Fee settlement type changelog]]
- [[raw/stripe-api-application-fees-2026-11-07|Application Fees API overview, captured 2026-11-07]]
