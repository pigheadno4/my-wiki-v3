---
title: "Adyen Platforms manage stores"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/manage-stores"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/manage-stores/2026-12-27.md"
  - "adyen/docs/platforms/manage-stores/2026-09-15.md"
tags: [adyen, platforms, stores, payment-routing]
---

## Overview

The December 27, 2026 Adyen for Platforms guide covers creating, viewing, updating and permanently closing users’ stores through the Customer Area or Management API. Stores and business lines have a many-to-many relationship linking stores to the user’s legal entity. Platforms can split funds per payment or attach an automatic split profile to a store (lines 21–30).

## Key takeaways

Customer Area permissions and feature activation depend on the operation. API management requires a key and the listed Stores roles (lines 38–43). Customer Area creation requires an existing account-holder country or region association. A different country or region requires another account holder (lines 80–90).

Use the Adyen-wide store ID for updates and the merchant-scoped reference for Checkout routing. POST and PATCH require businessLineIds when the merchant account has multiple business lines. Each line must share the merchant account’s legal entity and have service set to paymentProcessing. PATCH cannot change the country (lines 47, 124–136, 216–238).

Inactive stores reject new transactions but allow outstanding captures. Closure is irreversible. Before closing a POS store with terminals through either channel, stop using them and verify that every terminal reports unconfirmedBatchCount of zero. Unsent store-and-forward payments are lost at closure (lines 53–57, 554–575, 592–599).

> [!warning] Contradiction
> Conflict. On 2026-09-15, the POST and PATCH tables allowed only one business line ID per store (lines 118, 249). On 2026-12-27, stores and business lines can each have multiple associations. Both tables require each line to belong to the merchant account’s legal entity and have service set to paymentProcessing. The merchant account’s business line remains the default when omitted, and businessLineIds remains required when the merchant account has multiple lines (lines 21, 124, 238).
>
> The 2026-09-15 guide required inactivity before closure generally (lines 39–41, 214–218, 252). The 2026-12-27 guide explicitly requires separate inactive and closed API requests. The account-holder status control still describes closing an inactive store, while the Devices > Stores procedure describes single or bulk closure with confirmation without specifying a separate deactivation step. This does not establish that active stores can bypass deactivation (lines 55–57, 208–212, 241, 579–599). Closure remains permanent. December adds terminal checks, loss of unsent payments, terminal reassignment and boarding requirements, and retention of reports and past data for POS stores with terminals (lines 554–575, 592–595).
>
> On 2026-09-15, API roles appeared by operation and the viewing tab listed prerequisites only (lines 94–98, 152–157, 222–225). On 2026-12-27, requirements are consolidated and the guide specifies GET routes for one store and all stores accessible to the key, plus a Devices > Stores editing route for in-person stores (lines 38–43, 156, 182). The optional Change payment methods role still concerns transaction descriptions, while Edit payment methods remains a separate creation step for reviewing country-based defaults (2026-09-15 lines 88, 187–188 and 2026-12-27 lines 40, 98).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2025-06-19-modified Adyen for Platforms guide, captured 2026-09-15, covers creating, viewing and updating a platform user's **store** through Customer Area or Management API. A store is linked to the user's **legal entity through business lines** and is associated with a merchant account; its own ID, merchant-account-scoped reference, status, shopper statement and optional split configuration have separate roles. A store resource or active status does not establish a verified account holder, enabled payment methods, live eligibility or successful transaction. See [[adyen]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- The guide says a payment processed through the user's store can be split across platform balance accounts, including the liable balance account, either per payment or through an optional store-linked split configuration profile. This describes routing/configuration choices, not proof that a split or payout occurred. The store ID is Adyen-wide unique, while an optional store reference is unique only within its merchant account; the ID is needed for updates, and the reference is used to route Checkout payment/payment-method requests to a store.
- Store status is **active** on creation under the guide's model. **Inactive** blocks new transactions but still permits capture of outstanding ones; reactivation reverses that restriction. **Closed** requires first changing to inactive and cannot be reopened. These are consequential store-state rules, distinct from account-holder capability or KYC verification status.
- Customer Area creation is available by default for platforms using **onboarding on invite**; others must contact an Adyen representative to activate that feature. It requires **Merchant POS terminal management admin**. A new store's country/region must already be associated with the account holder; otherwise the guide says create another account holder. Use a business line for the industry-code/sales-channel combination. eCommerce needs a contact phone; POS needs address and phone. The Customer Area presents country/region-based default payment methods for review and edit, not an assurance every method is enabled or usable.
- Management API creation needs credentials with **Management API-Stores read and write**, the merchant account ID and business-line context, plus store address/phone and shopper-statement details. Its POST table marks address, description, merchantId, phoneNumber and shopperStatement as required; businessLineIds becomes required when the merchant account has multiple business lines and only one is permitted. The merchant-scoped POST alternative omits merchantId from the body. These are the page's captured API-guide conditions, not proof of current schema or account authorization.
- Viewing in Customer Area requires **Balance platform base role**; the API route requires **Management API-Stores read**. Updates require the Customer Area admin role or API read/write role. The optional **Change payment methods** role is described for access to transaction descriptions. PATCH is partial; an empty address line can remove that line, but the **country cannot be changed**. The guide lists updateable business line, split configuration, contact/location and status fields; permanent closure remains irreversible.
- The examples use test endpoints and dated SDK versions. Linked payment-method and route-payment pages are next-step navigation; this page is no live operation, seller-of-record determination, region-eligibility decision or payment outcome evidence.

### Detail locators · 2026-09-15

- Store/legal-entity/business-line relationship, splits, identity and statuses: pinned raw lines 15–41.
- Customer Area creation enablement, roles, country/sales-channel conditions and default payment methods: pinned raw lines 43–90.
- Management API creation roles, merchant/business-line IDs and parameter table: pinned raw lines 92–130.
- View roles and Customer Area/API differences: pinned raw lines 132–157.
- Update roles, partial PATCH, country immutability and closure: pinned raw lines 159–254.
- Illustrative test SDK/address response and linked next steps: pinned raw lines 254–540.

### Related · 2026-09-15

- [[adyen-platforms]] — provider Platforms hub for distinct platform-user, legal-entity, account-holder and store resources.
- [[adyen-account-structure]] — company/merchant account hierarchy; this store is linked through a platform user's business line and merchant account.

## Raw Sources

- [[raw/adyen/docs/platforms/manage-stores/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/manage-stores/2026-09-15|Adyen Manage stores, captured 2026-09-15]]
