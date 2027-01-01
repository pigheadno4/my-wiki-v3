---
title: "Stripe — Payment Record object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payment-record/object"
raw_files:
  - "stripe-changelog-endive-2026-09-30-3d-secure-payment-records-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-adds-link-wallet-details-to-payment-records-for-card-payments-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-adds-momo-payment-method-details-to-payment-records-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-link-funding-source-group-payment-records-2026-11-07.md"
  - "stripe-changelog-clover-2026-02-25-makes-tax-id-field-nullable-in-boleto-payment-method-details-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-payment-records-card-property-requirements-and-3d-secure-properties-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-card-payment-method-details-payment-record-2026-11-07.md"
  - "stripe-api-payment-record-object-2026-11-07.md"
tags: [stripe, api-v1, payment-records, orchestration, reconciliation]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the Payment Record and its nullable `latest_payment_attempt_record`. This ID points to the latest attached attempt. Follow the [[source-stripe-api-payment-attempt-record-object|Payment Attempt Record reference]] for the individual attempt and [[source-stripe-payment-records#Three-level history|Payment Records guide]] for the record hierarchy (raw lines 63–69 and 113–117).

- [[source-stripe-payment-records#August 2025 preview Payment Records field migration]] — 2025-08-27.preview reference. Dated Payment Record and Payment Attempt Record field migration.

- [[source-stripe-ideal#November 2025 Clover iDEAL transaction ID]] — 2025-11-17.clover reference. Dated iDEAL transaction ID readback and operation matrix.

- [[source-stripe-bank-debits#December 2025 Clover expected bank debit date fields]] — 2025-12-15.clover reference. Dated expected debit date readback for supported bank debits.

## Amounts and reporting

The schema distinguishes the intended `amount` from the initially requested `amount_requested`. It separately records portions authorized to be guaranteed, canceled or no longer intended for collection, failed, guaranteed by the provider, and refunded. These fields describe different payment outcomes; the guarantee field does not establish settlement (raw lines 71–90).

`reported_by` distinguishes `self` and `stripe`. The object separately describes processor and payment method details, optional customer presence, and the nullable ID of the Connect application that created the record (raw lines 92–108 and 122–138).

The JSON example labels itself live mode and uses a custom method and processor. It shows a positive authorized portion and zero guaranteed. It omits fields that the attribute list describes, including `amount` and `reported_by`. Use the definitions for field meanings without treating the fixture as an observed transaction or a complete response contract (raw lines 9–61, 71–90 and 128–135).

- [[source-stripe-api-charges-object#March 2026 Dahlia Tempo crypto network]] — 2026-03-25.dahlia reference. Dated Tempo enum on Charge and external payment record readback.

### December 2025 Clover Payment Record card details

The December 15, 2025 Clover note adds eight returned properties under `payment_method_details.card`. The prose describes Payment Record, and the REST row also lists [[source-stripe-api-payment-attempt-record-object#Overview|Payment Attempt Record]]. Stripe describes the details as previously available only on [[source-stripe-api-charges-object#Detail locators|Charge]]. (December changelog lines 9–30.)

- `authorization_code` is the payment authorization code. `description` describes card types in the range. `iin` is the issuer identification number, `installments` contains installment details, and `issuer` names the issuing bank.
- `network_advice_code` is the two-digit network advice for a declined payment. `network_decline_code` identifies the reason after a network decline as an alphanumeric code.
- `stored_credential_usage` records the off-session merchant-initiated transaction type passed, `recurring` or `unscheduled`.

- [[source-stripe-payment-intents#September 2026 preview card-on-file usage indicators]] — The September preview separately documents client/server request scope and again lists stored credential usage in the returned record details.

REST and seven SDK tables list both returned object branches. The direct REST upgrade uses `Stripe-Version: 2025-12-15.clover`. The note gives no request input, nullability or population guarantee, backfill, retry policy, or actual authorization or settlement outcome. See [[source-stripe-payment-records#Three-level history|Payment Record history]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog]]. (Lines 26–83.)

### February 2026 Clover Boleto tax ID readback nullability

The February 25, 2026 Clover change makes `payment_method_details.boleto.tax_id` nullable on Payment Record and [[source-stripe-api-payment-attempt-record-object#Overview|Payment Attempt Record]]. Code that reads the field needs to handle `null`. The REST table changes its type from string to nullable string on the two returned objects. It leaves response-key omission unspecified. The direct REST upgrade uses `Stripe-Version: 2026-02-25.clover` (changelog raw lines 9–21 and 61–68).

The changelog prose says the tax ID can still be supplied when recording a Boleto payment and is optional for recording. It gives no exact recording request field. See the [[source-stripe-boleto#Voucher and payment flow|separate Boleto voucher flow]] and [[source-stripe-api-changelog#Named release families and preview companions|Clover release navigation]].

### March 2026 Dahlia Payment Record card nullability and 3D Secure

The March 25, 2026 Dahlia changelog describes six returned `payment_method_details.card` fields as optional on Payment Record because records can render at different lifecycle points. The REST matrix makes those fields nullable on both Payment Record and [[source-stripe-api-payment-attempt-record-object#Overview|Payment Attempt Record]]. It lists `last4` as a nullable string, `exp_month` and `exp_year` as nullable long integers, `moto` as a nullable boolean, and `brand` and `funding` as nullable enums. Funding retains `credit`, `debit`, `prepaid`, and `unknown`.

The REST table also adds three properties on both `payment_method_details.card.three_d_secure` branches. The prose describes these as optional and defines them as follows.

- `electronic_commerce_indicator` records the protocol-level degree of authentication.
- `exemption_indicator` records an exemption requested through 3D Secure and accepted by the issuer at authentication time.
- `exemption_indicator_applied` indicates whether Stripe requested that exemption value in the transaction.

The Java and Go tables list the 3D Secure additions only. The .NET table also lists nullability changes for the two expiration fields and `moto`. The direct REST upgrade uses `Stripe-Version: 2026-03-25.dahlia`. The release leaves exact population timing, omission versus explicit null, reporting request fields, and liability outcomes unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[source-stripe-api-charges-object#September 2026 Endive Data Share Only authentication result]] — 2026-09-30.endive reference. Dated Data Share Only response scope and transaction date boundary.

### September 2026 Endive 3D Secure versions on Payment Records

The September 30, 2026 Endive release adds `2.3.0` and `2.3.1` to the open enum `payment_method_details.card.three_d_secure.version` on Payment Record, [[source-stripe-api-payment-attempt-record-object#Overview|Payment Attempt Record]], and Payment Attempt Record Entry. These are additional returned 3D Secure protocol versions. Update code that branches on the exact enum value to handle both additions (changelog raw lines 9–23).

Python, PHP, Node.js and Go list the three returned enum branches in their change tables. Ruby, Java and .NET are marked unaffected. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive`. The release gives no request input, protocol negotiation rule, authentication outcome, or liability change (raw lines 25–70).

### September 2026 Endive Link card wallet details on Payment Records

The September 30, 2026 Endive release adds Link card wallet details to the Payment Record and [[source-stripe-api-payment-attempt-record-object#Overview|Payment Attempt Record]] objects. For a Link card payment, `payment_method_details.card.wallet.type` can be `link`. The corresponding `payment_method_details.card.wallet.link.funding_source_group` is optional. When present, it identifies the group used to confirm the Link card payment. The REST and SDK tables list the added `link` branch under `payment_method_details.card.wallet` on both objects (changelog raw lines 9–23 and 25–65).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 69–76). The note covers the returned card-wallet branch and gives no enum, null-versus-omitted contract, backfill, or observed payment outcome. See [[source-stripe-link-payment-methods#Dashboard and API representation|Link payment representation]] and the [separate Link funding source group release](https://docs.stripe.com/changelog/endive/2026-09-30/link-funding-source-group-payment-records.md).

### September 2026 Endive MoMo payment record details

The September 30, 2026 Endive release adds `payment_method_details.momo` to the Payment Record and [[source-stripe-api-payment-attempt-record-object#Overview|Payment Attempt Record]] responses. When `payment_method_details.type` is `momo`, the response includes `momo.fingerprint`, which Stripe describes as uniquely identifying the MoMo account. If the payment creates or uses a mandate, `momo.mandate` contains the ID of the associated multi-use [[source-stripe-api-mandates-object|Mandate]]. Stripe says existing integrations require no changes for this additional readback (changelog raw lines 9–21).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 67–74). The note leaves fingerprint stability across accounts and time, record backfill, and reporting request inputs unspecified. See the separate [MoMo guide](https://docs.stripe.com/payments/momo.md) for payment integration navigation.

### September 2026 Endive Link funding source groups on Payment Records

The September 30, 2026 Endive release adds `payment_method_details.link.funding_source_group` to Payment Record, [[source-stripe-api-payment-attempt-record-object#Overview|Payment Attempt Record]], and Payment Attempt Record Entry. The returned field carries the Link funding-group code assigned when the payment is confirmed. It appears only when a value is available. The REST and SDK change rows list all three returned object branches (changelog raw lines 9–23 and 25–65).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 69–76). The release applies to the standalone `link` details branch. It gives no code inventory, exact omission or null encoding, or mapping to a unique underlying instrument. See [[#September 2026 Endive Link card wallet details on Payment Records|the separately documented card-wallet path]] and [[source-stripe-link-payment-methods#Dashboard and API representation|Link representation]].

## Related

- [[stripe-orchestration]] — Orchestration processor and reporting context.
- [[source-stripe-payment-records]] — Separate reporting, retrieval and preview entry workflows.

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-3d-secure-payment-records-2026-11-07|September 2026 Endive 3D Secure versions on Payment Records]]
- [[raw/stripe-changelog-endive-2026-09-30-adds-link-wallet-details-to-payment-records-for-card-payments-2026-11-07|September 2026 Endive Link card wallet details on Payment Records]]
- [[raw/stripe-changelog-endive-2026-09-30-adds-momo-payment-method-details-to-payment-records-2026-11-07|September 2026 Endive MoMo payment record details]]
- [[raw/stripe-changelog-endive-2026-09-30-link-funding-source-group-payment-records-2026-11-07|September 2026 Endive Link funding source groups on Payment Records]]
- [[raw/stripe-changelog-clover-2026-02-25-makes-tax-id-field-nullable-in-boleto-payment-method-details-2026-11-07|February 25, 2026 Clover Boleto tax ID readback nullability changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-payment-records-card-property-requirements-and-3d-secure-properties-2026-11-07|March 2026 Dahlia Payment Record card nullability and 3D Secure changelog]]
- [[raw/stripe-changelog-clover-2025-12-15-card-payment-method-details-payment-record-2026-11-07|December 15, 2025 Clover Payment Record card details changelog]]
- [[raw/stripe-api-payment-record-object-2026-11-07|Payment Record object API, captured 2026-11-07]]
