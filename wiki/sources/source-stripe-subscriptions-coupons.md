---
title: "Stripe — Coupons and Promotion Codes for Subscriptions"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/coupons"
raw_files:
  - "stripe-api-promotion-codes-create-2026-12-29.md"
  - "stripe-api-coupons-create-2026-12-29.md"
  - "stripe-billing-subscriptions-coupons-2026-12-29.md"
  - "stripe-changelog-clover-2026-01-28-reintroduce-forever-amount-off-coupon-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-polymorphic-coupon-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-deprecate-singular-coupon-promotion-code-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-restrict-coupon-duration-2026-11-07.md"
  - "stripe-api-promotion-codes-create-2026-11-07.md"
  - "stripe-api-promotion-codes-list-2026-11-07.md"
  - "stripe-api-promotion-codes-update-2026-11-07.md"
  - "stripe-api-coupons-create-2026-11-07.md"
  - "stripe-api-coupons-update-2026-11-07.md"
  - "stripe-api-discounts-delete-2026-11-07.md"
  - "stripe-billing-subscriptions-coupons-2026-11-07.md"
  - "stripe-subscriptions-coupons-2026.md"
tags: [stripe, subscriptions, coupons, promotion-codes, discounts, stackable]
---

## December 29, 2026 · Create a promotion code

The December 29 reference lists underscores among the characters an API caller can use in a customer-facing promotion code. It also identifies the underlying coupon’s `redeem_by` as the upper bound for the code’s `expires_at` when the coupon has a deadline.

- Send the required `promotion` object to `POST /v1/promotion_codes`. The example supplies `promotion[type]=coupon` and a Coupon ID. The operation returns a Promotion Code object (lines 11–44, 48–49, 79–81).
- A supplied `code` accepts ASCII letters, digits, dashes and underscores up to 500 characters. It must be unique regardless of case across active codes for a specific customer. Stripe generates a code if left blank (lines 54–59).
- `customer` identifies an eligible customer and `customer_account` identifies the account representing one. Each field description allows all customers when that field is unset. The reference does not explain how the two fields interact (lines 61–65).
- Optional `max_redemptions` must be a positive integer no greater than the coupon’s cap when set. Optional `expires_at` cannot fall after the coupon’s `redeem_by` when set (lines 67–71).

On 2026-11-07, `code` listed letters, digits and dashes. On 2026-12-29, it also lists underscores. Both retain case-insensitive uniqueness across active codes for a specific customer, automatic generation when blank and the 500-character maximum (both dates, lines 54–59). The December `expires_at` description corrects November’s `redeems_by` to `redeem_by` while retaining the same deadline comparison and redemption cap (both dates, lines 67–71). The curl example moves from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument. The coupon inputs and response showing `livemode=false` remain unchanged (both dates, lines 11–44). These edits do not establish when runtime validation changed or a minimum API version for underscores.

Evidence — [[raw/stripe-api-promotion-codes-create-2026-12-29|Create a promotion code, December 29]] · Create a promotion code, line 7. Request and Response, lines 9–44. Parameters, lines 46–77, especially 48–49, 54–59 and 61–71. Returns, lines 79–81.

Related December 29 guidance — [[source-stripe-api-promotion-codes-object#December 29, 2026 · The Promotion Code object|The Promotion Code object]]

## December 29, 2026 · Create a coupon

When creating a coupon through `POST /v1/coupons`, an API caller who supplies the optional `custom` calculation configuration must set `type=custom`. The reference retains its percentage and fixed-amount requirements without explaining whether custom calculations can replace those inputs.

- Supply `percent_off` greater than 0 and at most 100, or a positive integer `amount_off` with a three-letter ISO `currency`. Only amount-based coupons support `currency_options`, whose keys must be supported three-letter ISO currency codes (lines 9, 44–54, 88–89).
- Subscription duration defaults to `once` for the first charge. `forever` covers all charges and `repeating` requires a positive integer `duration_in_months` (lines 59–72).
- `max_redemptions` sets a positive redemption count after which the coupon becomes invalid. `redeem_by` can be at most five years in the future and prevents application to new customers after that time (lines 77–78, 91–92).

On 2026-11-07, the request parameters listed neither `custom` nor `type` (lines 42–93). On 2026-12-29, the reference adds optional `custom` configuration and requires `type=custom` when that configuration is supplied (lines 56–57, 94–95). Both captures retain the conditional requirements for `amount_off`, `currency` and `percent_off` (November lines 44–54, 85–86 and December lines 44–54, 88–89). The curl example changes from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument. Both examples request 25.5% off forever and show the same test-mode Coupon (both dates, lines 13–40). The edit establishes neither a minimum API version nor account eligibility for custom calculations.

Evidence — [[raw/stripe-api-coupons-create-2026-12-29|Create a coupon, December 29]] · Create a coupon, lines 7–9. Request and Response, lines 11–40. Parameters, lines 42–95, especially 56–57 and 94–95. Returns, lines 97–99.

## December 29, 2026 · Coupons and promotion codes

You can restrict a subscription coupon to up to 100 products. Associated promotion codes inherit the list, and a subscription with no matching product receives no discount.

- Select eligible products in the Dashboard or supply their IDs in `applies_to`. The Dashboard lists fixed amounts, percentages and script-calculated amounts. The guide’s API parameter table lists `percent_off` and `amount_off` and directs readers to separate script guides for custom calculations (lines 53–60, 76–107).
- The 20-discount limit on a subscription, subscription item or invoice includes both coupons and promotion codes. Direct applications and code redemptions also share the parent coupon’s `max_redemptions` across customers (lines 24, 207–213).

On 2026-11-07, the Dashboard Type row listed fixed amounts and percentages, and the product instructions gave no numeric cap. On 2026-12-29, the row also lists script-calculated amounts and the guide specifies up to 100 products. Both captures already linked to Stripe-authored and self-authored scripts and retained the same product matching rules (November lines 59–62, 91–107 and December lines 59–60, 89–107). December adds Global Payouts alongside Connect in the Accounts v2 general availability statement. Other users remain in public preview and preview participants still need a preview version (both dates, lines 126–132).

Evidence — [[raw/stripe-billing-subscriptions-coupons-2026-12-29|Coupons and promotion codes, December 29]] · Create a coupon and Customize discount calculations, lines 53–91. Set eligible products, lines 93–109. Apply coupons to subscriptions, lines 111–154.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe's subscription-discount guide distinguishes coupons, which define a discount and can be applied by a backend, from customer-facing promotion codes that reference a coupon and inherit its product restrictions. Redeeming creates a Stripe `Discount` object. The guide covers duration, redemption and eligibility, Checkout and customer-portal paths, stacking, and subscription updates (old lines 8–25, 474–587; new lines 9–39, 430–503).

The 2026-11-07 capture explicitly states up to **20 discounts on a subscription, subscription item, or invoice**, shared between coupon and promotion-code applications (new line 24). The May stacking section said up to 20 entries in a `discounts` parameter (old lines 563–571). Neither passage establishes one combined 20-discount budget across all three objects.

## Coupon creation, scope, and duration

Only a coupon's **name** can be edited after creation. `applies_to` can restrict eligible products; associated promotion codes inherit those product restrictions. If no subscription product matches, adding the coupon yields no discount. Existing discounts are reflected in subscription-change prorations, but proration line items cannot be further discounted on the generated invoice (old lines 39–95; new lines 53–109).

The name-only statement above is the subscription guide's wording. The separate [2026-11-07 Update Coupon API reference](https://docs.stripe.com/api/coupons/update) documents additional request fields.

- `duration=once` applies to the first invoice and is the stated **default** in the November capture. After that invoice finalizes, the subscription's `discounts` array no longer includes the consumed discount, while the invoice retains it (new lines 193–205).
- `duration=repeating` uses `duration_in_months`; `duration=forever` continues indefinitely. A backdated subscription counts coupon duration from the backdated start, so an elapsed backdated period can consume repeating duration (old lines 215–229; new lines 193–207).

The May capture already described `once` consumption at finalization and also used “finalized or paid” in a later explanatory bullet (old lines 221–227). The November finalization wording does not itself prove a changed runtime transition. The slightly different yearly repeating examples (old line 217; new line 197) do not establish a semantic change.

Deleting a coupon prevents new application to subscriptions or invoices, but does not remove discounts already present (old line 195; new line 176). November's coupon-versus-code table adds that deletion archives associated promotion codes (new line 33). A code whose underlying coupon becomes invalid is permanently inactive, as are codes that expire or reach their own max redemption count (old lines 398–402; new lines 378–382).

### March 2025 Basil coupon duration restriction and reversal

The March 31 release with `Stripe-Version: 2025-03-31.basil` restricted creating new fixed-amount coupons that combine `amount_off` with `duration=forever`. It also restricted newly applying existing coupons with that combination or related promotion codes to Subscriptions, Subscription Items, Subscription Schedules, Invoices, Invoice Items and Quotes (changelog raw lines 9–24, 35–42).

- Checkout Sessions: applies to Sessions created with `2025-03-31.basil` or later in the historical change.
- Payment Links: applies to links created in Dashboard or with `2025-03-31.basil` or later.
- Pricing tables: applies to those created in Dashboard.

The Impact section advises attaching amount-off coupons directly to target invoices instead of using indefinite fixed discounts on a Subscription. It lists the Invoices API, Dashboard and acting in response to a webhook event. This workaround does not specify that the target invoice accepts the restricted `forever` combination (changelog raw lines 25–31).

The Basil note says Stripe reversed the deprecation in [`2026-01-28.clover`](https://docs.stripe.com/changelog/clover/2026-01-28/reintroduce-forever-amount-off-coupon) (changelog raw line 11). It leaves already-applied discounts, error responses and the operation-by-operation post-reversal scope unspecified. See [[source-stripe-checkout-discounts|Checkout discounts]] and [[source-stripe-api-changelog#Named release families and preview companions|release navigation]].

#### January 2026 Clover amount-off forever coupon restoration

The January 28, 2026 Clover changelog says Stripe again supports creating amount-off coupons or promotion codes with `duration=forever` and applying them to Subscriptions, Subscription Items, Subscription Schedules, Invoices, Invoice Items, Quotes, and Checkout Sessions.

The Impact section explicitly says amount-off `forever` coupons are supported again across all API versions. The separate REST upgrade instructions supply `Stripe-Version: 2026-01-28.clover`. The restoration list omits Payment Links and Pricing Tables, both described in the earlier restriction above. The January note leaves their restoration, the effect on existing discounts, and operation-level payloads unspecified.

See [[source-stripe-checkout-discounts#Coupon API|Checkout discounts Coupon API]], [[stripe-subscriptions-coupons#Coupons|Stripe subscription coupons]], and [[source-stripe-api-changelog#Named release families and preview companions|API changelog Clover navigation]].

### Create a coupon API

The [2026-11-07 Create API capture](https://docs.stripe.com/api/coupons/create) documents `POST /v1/coupons` and returns the Coupon object. Choose `percent_off` or `amount_off` with `currency`. A percentage must be greater than zero and at most 100. A fixed discount uses a positive integer amount and supports `currency_options` only when `amount_off` is passed. Currency option keys must be supported three-letter ISO codes. The fixed-amount example applies a USD 200 coupon and shows invoice totals of zero on a USD 100 subtotal and USD 100 on a USD 300 subtotal (API lines 7–9, 42–54, 85–93).

- [[raw/stripe-changelog-2013-10-29-coupons-apply-invoice-total-balance-2026-11-07]] — 2013-10-29 historical Stripe API change. Coupons only apply to an invoice's total balance, no longer applying to zero-cost invoices.

- [[raw/stripe-changelog-2013-10-29-2026-11-07]] — Historical 2013-10-29 release navigator and linked change notes.

The API defaults subscription duration to `once`. `repeating` requires a positive `duration_in_months`. The optional `redeem_by` timestamp cannot be more than five years in the future and bars application to new customers after that date. See API lines 56–83 for duration, ID, redemption count, metadata and name. The `2026-10-28.endive` curl example explicitly sets `forever` and returns one test-mode coupon (API lines 11–40).

- [[raw/stripe-changelog-2018-07-27-coupons-use-floats-specify-percent-off-2026-11-07]] — 2018-07-27 archived Stripe API reference. Coupon percent_off representation.

### Update a coupon API

Use `POST /v1/coupons/:id` with the required Coupon ID. The API prose identifies base `currency`, `duration`, and `amount_off` as immutable. Its parameter list exposes `name`, `metadata`, and [`currency_options`](https://docs.stripe.com/api/coupons/update.md?query=currency_options) for amount-based coupons. The currency-option keys must be supported three-letter ISO currency codes (API lines 7, 11–16, 42–56).

Post an empty value for a metadata key to clear that key or an empty value for `metadata` to clear all keys. A successful call returns the updated Coupon. A deleted Coupon is one documented example of an error. The `2026-10-28.endive` example updates one metadata key in test mode (API lines 11–39, 50–60).

## Redemption limits

`max_redemptions` caps coupon redemptions across all customers. The November guide explicitly says both direct coupon application and customer redemption of a promotion code consume the **same underlying coupon** counter (new lines 209–215). The May guide described the aggregate coupon limit without that explicit code-counting sentence (old lines 231–235). A coupon's expiration blocks new applications, but does not end an already-applied `forever` discount (old line 235; new line 215).

## Promotion-code controls

A promotion code is a customer-facing wrapper around a coupon; multiple codes may reference one coupon. Code strings are case-insensitive. **Distinct customer-restricted active codes may reuse the same string**, but an active code redeemable by any customer cannot share that string with another active code. An inactivated code string can be reused (old lines 265–281; new lines 245–261).

The November comparison table makes restriction to a specific customer, first-time eligibility, and minimum spend promotion-code-only controls (new lines 26–33). Coupons themselves can set `redeem_by` and `max_redemptions` (new lines 64–65, 87–88); promotion codes can set their own `expires_at` and `max_redemptions`, bounded by the parent coupon's limits (new lines 338–364). The first-time restriction excludes customers who initiated a PaymentIntent even if it failed, or subscribed to a trial even if canceled (old lines 329–342; new lines 309–322). Minimum amount is checked **at redemption**, so for a subscription it applies to the initial payment, not every renewal (old lines 344–356; new lines 324–336). Do not generalize customer, first-time, or minimum-spend code restrictions to directly applied coupons.

A promotion code with amount restrictions cannot be applied to subscription items, invoice items, subscription updates, or future subscription-schedule phases (old lines 249–257; new lines 229–237). A code's expiration cannot be later than its parent coupon's expiration, and its max redemption limit cannot exceed the parent's (old lines 358–384; new lines 338–364).

- [[raw/stripe-api-promotion-codes-object-2026-11-07]] — Promotion Code object, Customer versus Account association, and redemption count.

- [[raw/stripe-api-promotion-codes-retrieve-2026-11-07]] — Retrieve a Promotion Code by its ID. Use List to find a customer-facing code.

### Create a promotion code API

The [2026-11-07 Promotion Code Create reference](https://docs.stripe.com/api/promotion_codes/create) documents `POST /v1/promotion_codes`. The required `promotion` object identifies the underlying promotion. The `2026-10-28.endive` example supplies `promotion[type]=coupon` and a Coupon ID and returns a non-live Promotion Code (lines 11–44 and 46–52).

- A caller-supplied `code` is case-insensitive and must be unique across active promotion codes for a specific customer. It accepts letters, digits, and dashes, up to 500 characters. Stripe generates it when left blank. See the guide above for the separately documented global and customer-restricted code rules (lines 54–59).
- The reference describes `customer` and `customer_account` in separate fields. Each field identifies who can use the code and is described as unrestricted if that field is unset. The reference leaves their interaction unspecified when one or both are passed (lines 61–65).
- Optional `max_redemptions` is a positive integer bounded by the underlying Coupon’s cap when set. `expires_at` cannot exceed its redemption deadline when set. The Promotion Code reference calls that Coupon field `redeems_by`. The separate Coupon Create reference above documents the request parameter `redeem_by` (Promotion Code API lines 67–71, Coupon Create API lines 88–89).

See [[source-stripe-checkout-discounts|Checkout discounts]] for applying the resulting code in Checkout.

### September 2025 Clover promotion code coupon migration

The September 30, 2025 Clover release replaces the top-level `coupon` with the polymorphic `promotion` hash on [[#Create a promotion code API|Promotion Code Create]] and the Promotion Code object. Use `promotion.coupon` for the Coupon reference and specify `promotion.type=coupon`. Retrieving a Promotion Code does not auto-expand `promotion.coupon`.

The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`. The note gives no obsolete-input error response or example of another supported promotion type. The List `coupon` filter below and Checkout discount application are separate operations. The related [[source-stripe-api-discounts-object|Discount object]] has its own Coupon response shape.

### List promotion codes API

The [2026-11-07 Promotion Code List reference](https://docs.stripe.com/api/promotion_codes/list) documents `GET /v1/promotion_codes`. To resolve entered text, the `code` filter matches case-insensitively. Other selectors include `active`, `coupon`, and `created`. Filtering by `customer` returns only codes restricted to that Customer, and filtering by `customer_account` returns only codes restricted to the account representing the customer. A recipient filter therefore excludes unrestricted codes. The reference leaves multiple-selector behavior unspecified (lines 52–70).

The response contains a paginated `data` array of Promotion Code objects. `limit` ranges from 1 to 100 and defaults to 10. The `2026-10-28.endive` example shows one active, non-live code backed by a Coupon (lines 11–50 and 72–83). See [[source-stripe-checkout-discounts|Checkout discounts]] for code entry and application.

### Update a promotion code API

The [2026-11-07 Promotion Code Update reference](https://docs.stripe.com/api/promotion_codes/update) documents `POST /v1/promotion_codes/{id}` with a required Promotion Code ID. The optional inputs listed are `active`, `metadata`, and `restrictions`. Most fields are uneditable by design, and the reference gives only the top-level description of `restrictions` (lines 5–7 and 54–66).

Reactivation requires both a still-valid underlying Coupon and an otherwise redeemable Promotion Code. For metadata, post an empty value for a single key to clear it or for `metadata` to clear all keys. Success returns the updated Promotion Code. Otherwise, the call raises an error (lines 59–70).

The `2026-10-28.endive` example sets one metadata key and shows an active non-live Promotion Code. The fixture demonstrates a metadata update (lines 9–52). See [[#Update a coupon API]] for the underlying Coupon’s separate update contract.

## Applying discounts and account variants

Coupons can be applied to a subscription on creation or update; Checkout subscription mode accepts a coupon in `discounts`. Promotion codes can be applied on subscription creation or update by first resolving the entered code to a PromotionCode ID; Checkout can show a code-entry box with `allow_promotion_codes` (old lines 97–189, 404–469; new lines 111–170, 384–425).

Accounts v2 examples use `customer_account`; Customers v1 examples use `customer`. The guide says Accounts v2 is generally available for Connect users and in public preview for other users, with a preview version needed by preview participants. November adds a Dashboard preview-enablement instruction. These are documented paths, not proof that a particular account has access (old lines 112–162, 285–303; new lines 126–152, 265–283).

The May capture renders coupon, subscription, and Checkout examples in Node SDK form (old lines 56–66, 112–189, 423–465). November renders corresponding examples in curl (new lines 70–76, 126–170, 403–421). The rendering change is not evidence of Node SDK deprecation.

- [[raw/stripe-changelog-2015-03-24-coupons-no-longer-apply-negative-invoice-items-2026-11-07]] — 2015-03-24 historical Stripe API note. By default, coupons no longer apply to invoice items with negative amounts.

- [[source-stripe-api-discounts-object#September 2025 Clover Discount source migration]] — 2025-09-30.clover reference. Discount source hash and coupon expansion migration.

### March 2025 Basil stackable discount migration

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. It directs integrations to send one or more entries in `discounts` for Subscriptions, Subscription Schedules and Preview Invoices, and to read `discounts` in responses. Customer Create and Update appear in the REST removals. The replacement instructions name only the three other surfaces (raw lines 9–17, 81–88).

| Removed REST field | Documented scope |
| --- | --- |
| `coupon` request | Invoice Create Preview at the top level and in `schedule_details.phases[]`; Subscription Create and Update; Subscription Schedule Create and Update in `phases[]`; Customer Create and Update. |
| `coupon` response | Subscription Schedule object in `phases[]`. |
| `promotion_code` request | Subscription and Customer Create and Update. |
| `discount` response | Invoice and Subscription objects. |

The field map follows the REST table (raw lines 21–27). The SDK change sections differ, including a no-impact row for Ruby and a `discount`-only PHP listing. The separate upgrade block still names Ruby v15.0.0 (raw lines 29–77 and 92–99). The release gives no error contract for removed inputs. See [[stripe-subscriptions-coupons#Stackable Discounts|Stackable Discounts]] and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## Customer portal and stacking

With promotion codes enabled in the customer portal, customers can apply codes while changing subscriptions. **A promotion-code update can succeed even if an associated price upgrade fails due to a payment failure**, because the updates are applied separately (old lines 241–245; new lines 221–225).

Discounts can be stacked on subscriptions and subscription items. Order matters when `percent_off` and `amount_off` are mixed (old lines 474–483; new lines 430–439). Stacking restrictions include unique entries, no coupon paired with its derived promotion code or derived Discount, and redeemed Discount objects already attached to the updated customer or subscription (old lines 563–571; new lines 479–487).

When updating `discounts`, include all existing coupon, code, and Discount entries to keep; omit an existing entry to remove it. `discounts=""` clears all subscription discounts, after which a customer-level discount can apply to invoices. After multiple discounts are set, the deprecated scalar `coupon` or `promotion_code` update parameters cannot be used as described for subscriptions or schedule phases (old lines 573–581; new lines 489–497).

**Discount-only updates do not create prorations or an invoice.** A separate billable current-cycle change can trigger prorations; when combined in one call, Stripe calculates that proration using the updated pricing and discount state (old lines 583–587; new lines 499–503). The discount update is not itself the proration trigger.

- [[source-stripe-billing-subscriptions-service-period-coupons]] — Separate private-preview service-period Coupon guide with its overlapping-service proration rule.

- [[raw/stripe-api-promotion-codes-2026-11-07]] — Promotion Codes v1 endpoint and event map. See the portal guidance for customer redemption.

- [[source-stripe-api-subscription-items-object]] — Subscription Item object’s item-before-subscription discount scope. The guide separately documents discount stacking order.

### Delete a Customer's applied discount

The separate [2026-11-07 Delete Customer Discount API](https://docs.stripe.com/api/discounts/delete) removes the currently applied discount through `DELETE /v1/customers/:customer_id/discount`. Pass the Customer ID. Success returns a discount object with `deleted: true`; the reference documents an error if no discount exists on that Customer. The `2026-10-28.endive` fixture creates a Customer but does not show attaching a discount before deletion (Delete Customer Discount API lines 5–21, 24–40).

This operation targets the applied Customer discount. The [[raw/stripe-api-discounts-2026-11-07|Discounts API family]] lists a separate [subscription discount removal endpoint](https://docs.stripe.com/api/discounts/subscription_delete.md) at lines 13–15. See the coupon lifecycle above for deleting the underlying Coupon.

## Other discount routes and scripts

The guide also lists negative customer balance, negative invoice items, and a cheaper second Price as alternative discount methods (old lines 589–597; new lines 505–513).

The November page links to [Stripe-authored discount calculation scripts](https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation.md) and [self-authored discount calculation scripts](https://docs.stripe.com/billing/scripts/discount-calculation.md) (new lines 91–93). Those links are navigation to separate authority; this capture does not specify script rules, account eligibility, or execution outcomes.

- [[source-stripe-billing-scripts-discount-calculation]] — Early-access self-authored Billing discount scripts, including the distinct Quote-level and direct line-item paths.

- [[source-stripe-billing-scripts-stripe-authored-discount-calculation]] — Billing scripts stripe authored discount calculation.

- [[source-stripe-billing-subscriptions-script-coupons]] — Separate November custom Coupons configuration and extension scope.

## Related pages

- [[stripe-subscriptions-coupons]] — concept route
- [[stripe-subscriptions]] — subscription context
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-api-promotion-codes-create-2026-12-29|December 29, 2026 · Create a promotion code]]

- [[raw/stripe-api-coupons-create-2026-12-29|December 29, 2026 · Create a coupon]]

- [[raw/stripe-billing-subscriptions-coupons-2026-12-29|December 29, 2026 · Coupons and promotion codes]]

- [[raw/stripe-changelog-clover-2026-01-28-reintroduce-forever-amount-off-coupon-2026-11-07|January 2026 Clover amount-off forever coupon restoration changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-polymorphic-coupon-2026-11-07|September 30, 2025 Clover promotion code coupon migration changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-deprecate-singular-coupon-promotion-code-2026-11-07|March 31, 2025 Basil stackable discount changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-restrict-coupon-duration-2026-11-07|March 31, 2025 Basil coupon duration restriction changelog]]
- [[raw/stripe-api-promotion-codes-create-2026-11-07|November Create a promotion code API, 2026-11-07]]
- [[raw/stripe-api-promotion-codes-list-2026-11-07|November List promotion codes API, 2026-11-07]]
- [[raw/stripe-api-promotion-codes-update-2026-11-07|November Update a promotion code API, 2026-11-07]]
- [[raw/stripe-api-coupons-create-2026-11-07|2026-11-07 Create a coupon API reference]]
- [[raw/stripe-api-coupons-update-2026-11-07|2026-11-07 Update a coupon API reference]]
- [[raw/stripe-api-discounts-delete-2026-11-07|2026-11-07 Delete a customer discount API reference]]
- [[raw/stripe-billing-subscriptions-coupons-2026-11-07|2026-11-07 coupons guide capture]]
- [[raw/stripe-subscriptions-coupons-2026|2026-05-13 coupons guide capture]]
