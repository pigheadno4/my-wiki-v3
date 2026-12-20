---
title: "Stripe — Create a Tax Registration"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/registrations/create"
raw_files:
  - "stripe-changelog-endive-2026-09-30-removes-igic-tax-registration-type-from-non-spain-eu-countries-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-us-parking-tax-registration-types-2026-11-07.md"
  - "stripe-changelog-clover-2026-02-25-tax-registrations-sri-lanka-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-stripe-tax-for-tickets-new-tax-registration-types-2026-11-07.md"
  - "stripe-api-tax-registrations-create-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-registrations]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/tax/registrations` to create and return a [[stripe-tax|Tax Registration]]. Supply `active_from`, an ISO alpha-2 `country`, and `country_options` for that country. `active_from` accepts `now` or a future Unix-seconds timestamp. Optional `expires_at` ends activity at that timestamp. Without it, the registration remains active indefinitely once activated (raw lines 5–7 and 87–103). The [country options query](https://docs.stripe.com/api/tax/registrations/create.md?query=country_options) points to the nested schema.

Both `2026-10-28.endive` secret-key fixtures set `active_from=now`. One shows California state sales tax and the other Colorado admissions tax with jurisdiction `07850`. Their responses show `active`, `livemode=false` and no expiry. These are examples of recording registration in Stripe (raw lines 13–44 and 46–85).

- [[raw/stripe-changelog-acacia-2024-09-30-support-us-state-sales-tax-elections-api-2026-11-07]] — Acacia US state sales-tax election fields on registration creation.

- [[raw/stripe-changelog-acacia-2024-10-28-tax-registration-new-countries-2026-11-07]] — 2024-10-28.acacia reference. Nine dated Tax Registration country_options additions on Create and object.

- [[raw/stripe-changelog-acacia-2024-12-18-tax-registration-21-new-countries-2026-11-07]] — 2024-12-18.acacia reference. Tax Registration country and country-specific options matrix.

- [[raw/stripe-changelog-basil-2025-04-30-additional-tax-registration-countries-2026-11-07]] — 2025-04-30.basil reference. Twelve Tax Registration Create and object country_options additions. See raw lines 15–34 for the exact dated list.

- [[raw/stripe-changelog-clover-2025-10-29-stripe-tax-taiwan-remote-support-2026-11-07]] — 2025-10-29.clover reference. Dated Taiwan remote-seller Stripe Tax registration support.

### February 2026 Clover Sri Lanka Tax Registration

The February 25, 2026 Clover changelog adds `country_options.lk` for Sri Lanka digital-services tax collection. When creating a Tax Registration for Sri Lanka, set `country_options.lk.type=simplified`. The REST change table lists the `lk` branch on Create and on the returned [[source-stripe-api-tax-registrations-object#Overview|Tax Registration object]] (changelog raw lines 9–21).

The direct REST upgrade uses `Stripe-Version: 2026-02-25.clover`. The release leaves tax rates and filing procedures unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]] (changelog raw lines 67–74).

### April 2026 preview ticket sales Tax Registration types

The April 22, 2026 Dahlia preview changelog lists eight US event tax registration types for `country_options.us.type` on Tax Registration Create: `admissions_tax`, `attendance_tax`, `entertainment_tax`, `gross_receipts_tax`, `hospitality_tax`, `luxury_tax`, `resort_tax`, and `tourism_tax`. The April announcement describes these options as previously available through the Stripe Dashboard or private SDK parameters. Its REST upgrade instructions specify `Stripe-Version: 2026-04-22.preview`.

The changelog separately says Product retrieval responses from `/v1/products` include `tax_details`. The announcement establishes a response field and leaves its shape, nullability, and write contract unspecified. The Ruby, Python, and PHP tables display inconsistent `Me` or `me` labels on an enum row whose link points to the US parameter. Use the REST row for the US Tax Registration Create field and consult the exact SDK reference for language bindings. The release does not establish eligibility by jurisdiction or tax obligations.

See [[source-stripe-api-products-object#Customer-facing, shipping, and tax fields|Product fields]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[source-stripe-api-tax-calculations-create#March 2026 preview Tax Calculation event location]] — March preview Tax Calculation evidence, including the dated REST row listing the eight US registration values.

- [[source-stripe-api-tax-location-object#September 2026 Endive ticket sales Tax Location]] — 2026-09-30.endive reference. Dated ticket-sales Tax Location and separate line and registration fields.

### July 2026 Dahlia US parking Tax Registration types

The July 29, 2026 Dahlia changelog adds `parking_tax` and `mass_transit_parking_tax` to US Tax Registration Create. Set `country_options.us.type` to the applicable type and supply the matching `country_options.us.parking_tax.jurisdiction` or `country_options.us.mass_transit_parking_tax.jurisdiction` with the jurisdiction’s FIPS code. The REST table lists both branches and `type` values on Create and the returned [[source-stripe-api-tax-registrations-object#Overview|Tax Registration object]]. Direct REST uses `Stripe-Version: 2026-07-29.dahlia`. (Changelog raw lines 9–27 and 93–100.)

The REST enum row also lists Calculation-level, Calculation Line Item and Calculation shipping-cost breakdowns, Transaction shipping-cost breakdowns, TaxRate object and Create and Update, and tax-rate data on Invoice Add Lines, Invoice Update Lines and Invoice Line Item Update. The note leaves eligible jurisdictions, code validation, rates, filing and observed remittance unspecified. See [[stripe-tax#How It Works|Stripe Tax]] for the separate legal-registration boundary. (Changelog raw lines 9–27.)

### September 2026 preview IGIC registration outside Spain

The September 30, 2026 preview restricts the Tax Registration type `igic` (Impuesto General Indirecto Canario) and its associated options to Spain’s `country_options.es` branch. Remove references to the type and options when creating or reading Tax Registrations for the 26 named non-Spain EU countries: AT, BE, BG, CY, CZ, DE, DK, EE, FI, FR, GR, HR, HU, IE, IT, LT, LU, LV, MT, NL, PL, PT, RO, SE, SI, and SK. Stripe says the type previously appeared as valid for those countries. The capture gives no evidence of prior runtime acceptance (preview raw lines 9–42).

The REST table labels the Spanish enum `Added` on Create and the returned [[source-stripe-api-tax-registrations-object#Overview|Tax Registration object]]. The non-Spain removal is documented in the prose. Ruby and .NET are marked unaffected in the SDK tables. The direct REST upgrade pins `Stripe-Version: 2026-09-30.preview`. This API note gives no exact failure status or code, existing-record handling, tax rate, legal filing consequence, or later stable-version scope. See [[stripe-index#api/tax|Tax API routes]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]] (preview raw lines 42–101).

## Related Pages

- [[source-stripe-api-tax-registrations]] — Tax Registrations family and the separate process of registering with authorities.
- [[source-stripe-api-tax-registrations-object]] — Activation, expiry and status fields.
- [[source-stripe-api-tax-registrations-update]] — Update activation and expiry.

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-removes-igic-tax-registration-type-from-non-spain-eu-countries-2026-11-07|September 30, 2026 preview IGIC Tax Registration changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-us-parking-tax-registration-types-2026-11-07|July 29, 2026 Dahlia US parking Tax Registration types changelog]]
- [[raw/stripe-changelog-clover-2026-02-25-tax-registrations-sri-lanka-2026-11-07|February 25, 2026 Clover Sri Lanka digital-services Tax Registration changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-stripe-tax-for-tickets-new-tax-registration-types-2026-11-07|April 2026 ticket sales registration types changelog]]
- [[raw/stripe-api-tax-registrations-create-2026-11-07|Create a Tax Registration API, captured 2026-11-07]]
