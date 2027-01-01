---
title: "Adyen payment links through Customer Area"
type: source
date_ingested: 2026-10-15
original_format: webpage
canonical_url: "https://docs.adyen.com/unified-commerce/pay-by-link/create-payment-links/customer-area"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/unified-commerce/pay-by-link/create-payment-links/customer-area/2026-12-27.md"
  - "adyen/docs/unified-commerce/pay-by-link/create-payment-links/customer-area/2026-09-15.md"
tags: [adyen, unified-commerce, pay-by-link, customer-area, hosted-checkout]
---

## Overview

The 2026-12-27 guide explains how a merchant user with Pay by Link Interface creates a payment link in Customer Area without development work. First add terms, configure supported methods on the merchant account and set creation options. The guide excludes buy now, pay later methods. The user sends the link to the shopper, who opens an Adyen-hosted form with methods tailored to the specified country or region (lines 23–29, 42–49, 55–61, 94–108).

## Key takeaways

Single use and 24 hours are the defaults. Validity cannot exceed 70 days from creation. The merchant can manually expire a link (lines 75–76, 158–163).

Check payment results under Payments > Payment list. Merchant email updates are configurable. Optional server webhooks require development. Completed indicates authorization. If manual capture is enabled on the merchant account, the merchant must also capture the payment. Payment pending leaves the result unknown. Reusable links show only Active or Expired (lines 112–116, 122–124, 133–140).

Link details are retained for three months. The list covers 90 days. Unmasking shopper details requires Merchant view PII (lines 118, 128, 142).

Theme creation requires Merchant admin or Hosted Checkout and Pay by Link Settings. Changing method visibility or order requires Change payment methods (lines 174–182, 198–201).

> [!warning] Contradiction
> Conflict in the wiki’s 2026-09-15 summary, line 23, which said manual capture “may still be required.” Both the 2026-09-15 and 2026-12-27 guides, line 136, require the merchant to capture the authorized payment when manual capture is enabled on the merchant account. Completed alone establishes authorization. Reusable links never show Completed in either guide (both line 140).
>
> The 2026-09-15 guide listed Merchant admin or Pay by Link Settings for themes (lines 43–45, 192–195). The 2026-12-27 guide lists Merchant admin or Hosted Checkout and Pay by Link Settings (lines 43–45, 198–201). The earlier role label cannot establish current access, and the wording does not establish a permissions migration or effective date. December explicitly lists display name, favicon and brand logo as theme elements (lines 186–190). September already included all three in creation steps (lines 203–205). Company and merchant theme limits are unchanged (September line 188, December line 194).
>
> Both guides exclude buy now, pay later methods (line 23 in each). The earlier wiki flagged a possible discrepancy with the September supported-methods matrix. Neither capture of this guide resolves individual method eligibility.

## Related

- [[adyen]] · [[adyen-unified-commerce]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen webpage snapshot explains how an authorized merchant user creates a Pay by Link payment link in Customer Area, sends it to a shopper, and checks payment updates. Link creation in Customer Area requires no development work and supports most configured payment methods except buy now, pay later methods. The link takes the shopper to an Adyen-hosted payment form; creating, sending, or opening a link is not evidence of an authorized, captured, or finally successful payment. Optional server webhooks require development work.

> [!warning] Contradiction
> The supported-methods matrix captured 2026-09-15 marks Affirm, Alma, and Atome in the Customer Area column, while the Customer Area creation guide says these links exclude buy now, pay later methods. The difference is unresolved in these snapshots; verify applicable method, account, and product conditions before claiming Customer Area availability. [[source-adyen-docs-unified-commerce-pay-by-link-supported-payment-methods]]

### Key takeaways · 2026-09-15

- The user needs the **Pay by Link Interface** role to create links; **Change payment methods** is needed to customize shown methods, and **Merchant admin** or **Pay by Link Settings** is needed to customize themes. Before creation, the guide calls for Pay by Link terms, supported methods on the merchant account, and creation settings. See `Requirements` and `Customize the payment page`.
- In Customer Area, the user switches to a merchant account, opens **Payments > Payment links**, enters the configured form details, creates the link, and copies/sends it to the shopper. Fields and requiredness depend on creation settings. The form includes merchant reference, amount, shopper country/region, theme, optional/configured shopper reference and link type. The default is single use; the configured validity defaults to 24 hours and can be at most 70 days from link creation. If enabled, an email service can send the link or a successful-and-completed payment confirmation. See `1. Create a payment link` and `2. Send the payment link to your shopper`.
- After payment, Customer Area **Payments > Payment list** shows the result. Email updates can be configured, and optional webhooks can send updates to a server. In the link list, **Completed** means the payment was authorized; manual capture may still be required. **Payment pending** means the final result is unknown. Reusable links show only **Active** or **Expired**, never Completed. Link details are kept for three months, while the Customer Area link list displays links created within the last 90 days. See `3. Get updates about the payment` and `View payment links in your Customer Area`.
- Shopper reference must not contain personally identifiable information such as name or email. Shopper details are masked by default in the link list/details, and unmasking requires the **Merchant view PII** role. The guide requires shopper consent before tokenization; Customer Area link creation supports saving details for recurring payments, while saving for later one-off payments is directed to the Pay by Link API. See `1. Create a payment link`, `View payment links in your Customer Area`, and `Tokenize payment details`.
- The user can manually expire a link through Customer Area. Method visibility/order and payment-page theme have role and account-level settings. The `Test and go live` section lists testing, live-account configuration, live payment-method request, and live terms steps; the snapshot alone does not establish live readiness.

### Detail locators · 2026-09-15

- `Requirements`: account/user-role matrix, optional webhook setup, terms, supported-method and creation-settings links.
- `1. Create a payment link`: form field table, setting-dependent requiredness, single-use/reusable choice, 70-day maximum, and optional email-service actions.
- `View payment links in your Customer Area`: status definitions, reusable-link exception, 90-day list window, and masked shopper data.
- `Customize the payment page` and `Test and go live`: method ordering, themes, role gates, and live preparation.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-unified-commerce]]
- [[adyen-webhooks]]

## Raw Sources

- [[raw/adyen/docs/unified-commerce/pay-by-link/create-payment-links/customer-area/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/unified-commerce/pay-by-link/create-payment-links/customer-area/2026-09-15|Adyen Customer Area payment-link guide, 2026-09-15 snapshot]]
