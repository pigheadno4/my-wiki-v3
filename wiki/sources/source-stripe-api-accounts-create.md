---
title: "Stripe — Create a Connect Account with Accounts v1"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/accounts/create"
raw_files:
  - "stripe-connect-migrate-to-controller-properties-2026-12-29.md"
  - "stripe-connect-migrate-to-controller-properties-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-express-connected-accounts-v1-stripe-owned-pricing-negative-balance-liability-2026-11-07.md"
  - "stripe-api-accounts-create-2026-11-07.md"
tags: [stripe, connect, connected-accounts, accounts-v1, onboarding, account-controller]
---

## December 29, 2026 · Migrate your Connect integration to use controller properties instead of account types

Stripe’s December 29, 2026 Accounts v1 migration guide rules out combining `controller.losses.payments=application` with `controller.fees.payer=account` when creating a connected account with controller properties. Connect platforms can migrate incrementally from account types to controller properties without changing API versions or updating existing accounts.

- Replace `type` in account creation requests and update each type-based code branch to check the relevant controller properties. Stripe maps existing and future typed accounts automatically. Omitting both `type` and all controller properties gives Standard behavior. Changing Dashboard type requires a new `Account` (lines 13–29, 47–55 and 288–306).
- When creating an Accounts v1 connected account with controller properties, `controller.losses.payments=application` is incompatible with `controller.fees.payer=account` regardless of who collects requirements (lines 323–325). With platform loss responsibility, the platform manages connected-account credit and fraud risk and must review and acknowledge its responsibilities in the Dashboard. With `controller.losses.payments=stripe`, Stripe covers payment-related negative balances the connected account cannot repay. The platform remains liable for its own negative balance (line 39).
- Accounts v1 accepts only `application` or `account` as `controller.fees.payer` inputs. Accounts created with `type=express` and `type=custom` have `controller.losses.payments=application` and return `application_express` and `application_custom` respectively as fee payers. Their controller-based examples use `application` and return outer `type=none`. `none` is invalid as a creation input for `type` (lines 40–43, 127–202, 204–286 and 300–306).
- For direct charges, Stripe bills the connected account for payment processing under `application_express` and `application_custom`, and bills the platform under `application`. The fee payer cannot be changed on an already configured account (December 29 fee behavior guide, lines 13–21, 63–78 and 101–103).
- `controller.requirement_collection=application` excludes `controller.losses.payments=stripe`, `controller.fees.payer=account` and Express or full Dashboard access. Full Dashboard access also excludes `controller.losses.payments=application` or `controller.fees.payer=application`. With Dashboard type `none`, Stripe requirements collection and platform payment-loss liability are unsupported together. That specific restriction permits either setting alone, subject to the other rules (lines 308–336).

> [!warning] Contradiction
> The Custom instructions require country and requests for both `card_payments` and `transfers`. Both examples specify country and request only `transfers`. They do not establish that `card_payments` was requested or activated (lines 213, 221–230 and 258–264).

On November 7, 2026, the Accounts v1 guide excluded `controller.fees.payer=account` with `controller.requirement_collection=application` but listed no independent incompatibility with `controller.losses.payments=application` (lines 336–360). On December 29, 2026, Stripe retained those restrictions and explicitly excluded `controller.losses.payments=application` with `controller.fees.payer=account` when creating connected accounts with controller properties, regardless of who collects requirements (lines 308–336). Platforms should check that pair independently. The legacy Express and Custom fee-payer mappings remained unchanged (November 7 lines 164, 243 and 328–334, December 29 lines 136, 215 and 300–306). The earlier omission does not establish prior support, and the edit does not date an enforcement change or establish preview eligibility. The Dashboard acknowledgment link changed from `platform_profile` to `platform-profile` while the obligation stayed the same (November 7 lines 39–41, December 29 line 39).

Evidence — [[raw/stripe-connect-migrate-to-controller-properties-2026-12-29|Migrate your Connect integration to use controller properties instead of account types, December 29]] · December 29, 2026 lines 308–336, especially 323–325, under Unsupported configurations. See lines 11–43 for migration scope and controller values, 45–286 for mappings and examples, and 288–306 for code changes. See the December 29 fee behavior guide, lines 13–21, 63–78 and 101–103, for direct-charge processing fees.

Related December 29 guidance — [[source-stripe-connect-accounts-v2-connected-account-configuration#December 29, 2026 · Fee behavior on connected accounts|Fee behavior on connected accounts]]

Related — [[stripe]] · [[stripe-connect-accounts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe's November 7, 2026 reference describes a registered Connect platform creating a connected account via `POST /v1/accounts`. It supports prefilling account information the platform already collected. The guide says Connect Onboarding skips the prefilled information. The request example uses `Stripe-Version: 2026-10-28.endive`, an Express Dashboard, and application responsibility for fees and payment losses (raw lines 5–21).

- [[raw/stripe-changelog-2014-12-17-creating-accounts-requires-2014-12-17-version-2026-11-07]] — December 2014 archived minimum API version for Accounts v1 creation.

## Controller, capabilities, and field update restrictions

Stripe marks the older `type` parameter deprecated. `controller` configures Dashboard access, fee responsibility, loss liability, and requirements collection. The `capabilities` parameter is required when the controller Dashboard type is `none`, including Custom accounts. A requested capability remains inactive until its requirements are provided and Stripe verifies them. Individual capabilities on an account can be in different states (raw lines 202–211 and 247–252).

After creating an Account Link or Account Session, `business_type`, `company`, `external_account`, and `individual` can be updated only when `controller.requirement_collection=application`. The `tos_acceptance` entry separately limits updates to application-collected accounts (raw lines 192–193, 207–208, 227–236 and 244–245). See [[source-stripe-api-account-links-create]] and [[source-stripe-api-account-sessions]] for those onboarding interfaces.

The reference describes `external_account` as an instrument for payouts and excludes top-ups. By default, supplying it through this parameter sets the default instrument for its currency and deletes the old default if one exists. Stripe points to separate bank-account or card creation operations to add an instrument without replacing the existing default (raw lines 227–230).

- [[source-stripe-api-tokens-create-account]] — Create an Account Token with the documented key and environment scope.

- [[raw/stripe-changelog-2019-02-19-accounts-us-require-specifying-capabilities-creation-2026-11-07]] — 2019-02-19 archived Stripe API reference. Creation-time capabilities for US Accounts.

- [[raw/stripe-changelog-2019-09-09-2019-09-09-1-2026-11-07]] — 2019-09-09 archived Stripe API reference. September 2019 captured Accounts region rule.

- [[raw/stripe-changelog-2019-11-05-adds-requested-capabilities-requirement-custom-account-2026-11-07]] — 2019-11-05 archived Stripe API reference. Requested capabilities for Custom Account creation.

- [[source-stripe-api-accounts-update#October 2023 Account statement descriptor defaults]] — 2023-10-16 reference. October 2023 Account descriptor and card prefix defaulting.

- [[source-stripe-api-accounts-object#October 2024 Acacia Account pricing groups]] — 2024-10-28.acacia reference. Connected Account pricing group assignment and readback.

- [[source-stripe-api-accounts-object#January 2025 Acacia beneficial ownership document]] — 2025-01-27.acacia reference. Accounts v1 proof_of_ultimate_beneficial_ownership request fields.

- [[source-stripe-api-accounts-object#April 2025 Basil Account business ownership designations]] — 2025-04-30.basil reference. Accounts v1 business-profile ownership designation fields.

- [[raw/stripe-changelog-basil-2025-05-28-adds-pix-capability-for-us-sellers-2026-11-07]] — 2025-05-28.basil reference. Historical US Connect Pix capability request for Brazilian buyer coverage.

- [[source-stripe-api-accounts-update#June 2025 Basil Accounts v1 proof of address]] — 2025-06-30.basil reference. Accounts v1 Create and Update proof_of_address input and physical presence scope.

- [[source-stripe-paypay#August 2025 Basil PayPay Accounts v1 onboarding]] — 2025-08-27.basil reference. PayPay merchant settings and capability additions for Accounts v1.

- [[source-stripe-api-accounts-object#September 2025 Clover business type verification error]] — 2025-09-30.clover reference. Dated business type verification error and REST and SDK coverage.

- [[source-stripe-api-accounts-update#December 2025 Clover Accounts v1 digital attestation]] — 2025-12-15.clover reference. Dated digital attestation inputs and response scope for Accounts v1.

- [[source-stripe-api-capabilities#April 2026 Dahlia app distribution capability]] — 2026-04-22.dahlia reference. Dated app distribution capability and exact Account coverage.

- [[source-stripe-api-accounts-object#July 2026 Dahlia Singapore Accounts v1 company addresses]] — 2026-07-29.dahlia reference. Dated Singapore Accounts v1 company address fields and API scopes.

- [[source-stripe-connect-custom-accounts#November 2026 legacy Custom connected accounts]] — Dated Custom account responsibilities and verification.

- [[source-stripe-issuing-integration-guides-fleet]] — November 2026 Stripe guide — Fleet integration guide.

### June 2026 preview Express Accounts v1 pricing and loss responsibility

The June 24, 2026 preview changelog documents two values for the existing Express connected Accounts v1 controller parameters on Account Create. The previously blocked `controller.fees.payer=account` requires `controller.losses.payments=stripe`. The release says `controller.losses.payments=stripe` was previously limited to private preview (changelog raw lines 9–14).

With the account as fee payer, Stripe says it applies standard pricing automatically without platform fee configuration or collection from connected accounts. With Stripe responsible for payment losses, Stripe says it absorbs negative balances when a connected account cannot cover a refund or chargeback. The direct REST upgrade uses `Stripe-Version: 2026-06-24.preview` (changelog raw lines 16–33).

The note leaves existing-account migration and mutability, full eligibility, validation errors and liability outside this configuration unspecified. See [[source-stripe-api-v2-core-accounts-create#Create a configured Account|Accounts v2 Create]] for the separate API path and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]].

### November 2026 legacy account types to controller properties

This Accounts v1 migration is optional and can be incremental. Stripe says it already maps the controller properties for existing and future typed accounts. The platform changes Create requests and replaces type-based code branches with the relevant controller property. It does not need an API-version change or to update existing accounts to adopt the model. The Dashboard type is immutable on an existing connected account and changing it requires a new Account.

| Legacy type | Payment losses | Fee payer returned for typed creation | Requirements collection | Dashboard |
| --- | --- | --- | --- | --- |
| Standard | `stripe` | `account` | `stripe` | `full` |
| Express | `application` | `application_express` | `stripe` | `express` |
| Custom | `application` | `application_custom` | `application` | `none` |

Omitting controller values gives Standard behavior. A controller request can pass `application` or `account` for the fee payer. The typed Express and Custom response values are unavailable as creation inputs and distinguish direct-charge billing. Their controller-based fixtures use `application` and return outer `type=none`. The Custom prose says to supply country and request both `card_payments` and `transfers`. Both shown Custom requests include country and `transfers` and omit `card_payments`. The examples do not establish that the omitted capability was requested or activated.

The guide marks `requirement_collection=application` incompatible with Stripe payment-loss responsibility, `fees.payer=account`, or Express or full Dashboard. Full Dashboard is also incompatible with application losses or fee responsibility. Dashboard `none` rejects the combination of Stripe requirements collection and application losses. The latter rule separately allows either value alone. This dated matrix does not determine eligibility under the separate [[#June 2026 preview Express Accounts v1 pricing and loss responsibility|Express preview]].

See [[source-stripe-api-accounts#November 2026 Accounts v1 legacy Connect guide|legacy Connect accounts]] and [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 Accounts v2 connected account configuration|the separate Accounts v2 model]].

- [[source-stripe-api-account-links-create#November 2026 legacy Standard Connect onboarding]] — Legacy Standard connected account onboarding, account access and redirect behavior.

## Response

Success returns an `Account` object. The Express example has `charges_enabled: false`, `payouts_enabled: false`, and `requirements.disabled_reason: requirements.past_due`. Those example fields distinguish account creation from readiness to charge or receive payouts (raw lines 24–62, 88–103 and 254–256).

## Related Pages

- [[stripe]]
- [[source-stripe-api-accounts]] — Accounts v1 overview and the dated v2 recommendation
- [Prefill account information](https://docs.stripe.com/connect/marketplace/tasks/create.md#prefill-account-information)

- [[source-stripe-connect-additional-verifications-identity-document#November 2026 Connect identity document verification]] — Dated Connect guide to identity document collection and verification.

## Related raw API references

- [[raw/stripe-api-accounts-object-2026-11-07|Accounts v1 object reference]]
- [[raw/stripe-api-accounts-update-2026-11-07|Update an account]]
- [[raw/stripe-api-v2-core-accounts-2026-11-07|Accounts v2 API family]]

## Raw Sources

- [[raw/stripe-connect-migrate-to-controller-properties-2026-12-29|December 29, 2026 · Migrate your Connect integration to use controller properties instead of account types]]

- [[raw/stripe-connect-migrate-to-controller-properties-2026-11-07|Migrate from legacy account types to controller properties]]
- [[raw/stripe-changelog-dahlia-2026-06-24-express-connected-accounts-v1-stripe-owned-pricing-negative-balance-liability-2026-11-07|June 2026 preview Express Accounts v1 pricing and loss responsibility changelog]]
- [[raw/stripe-api-accounts-create-2026-11-07|Create an account API reference, captured 2026-11-07]]
