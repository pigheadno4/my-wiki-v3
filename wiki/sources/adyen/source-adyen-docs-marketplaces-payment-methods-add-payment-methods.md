---
title: "Adyen Marketplace: Request payment methods"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/payment-methods/add-payment-methods"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/marketplaces/payment-methods/add-payment-methods/2026-12-27.md"
  - "adyen/docs/marketplaces/payment-methods/add-payment-methods/2026-09-15.md"
tags: [adyen, marketplaces, platforms, payment-methods, customer-area]
---

## Overview

The 2026-12-27 Adyen Marketplaces guide explains how a platform requests payment methods for its whole merchant account or selected stores in the test or live Customer Area. Adyen contacts the requester if additional requirements apply before addition (lines 19–21, 40–54).

## Key takeaways

The platform needs an Adyen online payments integration and checkout UI. The requester needs both Change payment methods and View payments. The requirements list a Payment method webhook subscription. Methods must support the currency and integration. Only currencies supported by the method can be configured. The guide directs currency updates to Customer Area settings (lines 29–35).

Switch to the merchant account, open Payments > Payment methods, choose Request payment methods, filter, select methods and choose Add. Choose This merchant account or Store. Store appears only for accounts with stores and applies only to one or more selected stores. Supply prompted details, review and submit (lines 40–58).

Availability typically takes up to a day but can take longer. Adyen recommends requesting at least one day before opening (line 34).

Store addition is asynchronous. Adyen recommends Management webhooks and sends paymentMethod.created after addition. The test Visa example illustrates success (lines 60–83).

Correct immediate errors before resubmitting. For a rare failure after submission, wait 24 hours before retrying. Without webhook subscription there is no automated failure alert (lines 85–89).

> [!info] Documentation changes
> The 2026-09-15 guide listed only Change payment methods, described a method-specific default currency and directed currency changes to Support (lines 27–32). The 2026-12-27 guide requires both Change payment methods and View payments, limits configuration to currencies supported by the method and directs updates to Customer Area currency settings (lines 29–35). The earlier role checklist is incomplete for December. The revised guidance does not establish that defaults or Support assistance disappeared. On 2026-09-15 the request steps specified This merchant account, although the webhook section already described store addition (lines 37–54). On 2026-12-27 the requester can explicitly choose the whole account or one or more selected stores when the account has stores. The guide also points to Management API store automation and method-specific information requirements (lines 40–58). Both captures retain test and live Customer Area requests, integration and currency compatibility, qualified availability timing, asynchronous store notification and distinct immediate-error and later-failure instructions (2026-09-15 lines 19–31, 37–48, 50–79 and 2026-12-27 lines 21–34, 40–58, 60–89). Neither capture establishes when store selection became available.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Marketplace guide explains how a platform requests payment methods that its user can accept for a merchant account in the TEST or LIVE Customer Area. Adyen may contact the requester about additional requirements before adding a method. The guide describes a merchant-account request and later store-level webhook event, not proof that a method is already configured or usable. See [[adyen]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- **Prerequisites and scope:** The guide requires an Adyen online-payments integration and checkout UI, the Customer Area **Change payment methods** role, and a **Payment method webhook** subscription. A method must support the relevant currency and integration. Its currency is set by default for that method type; contact Adyen Support if the implementation needs a different currency (raw lines 21–32).
- **Request path:** In the TEST or LIVE Customer Area, switch to the merchant account, open **Payments > Payment methods**, choose **Request payment methods**, filter by location/type, select methods, apply them to **This merchant account**, provide prompted information, review, and submit. Submission is a request; Adyen says external factors can delay availability and methods typically appear within a day, so it recommends requesting at least one day before opening (raw lines 19, 30–31, 35–48).
- **Asynchronous outcome:** The webhook section recommends Management webhooks because adding a method to the user's store is asynchronous; after addition it says Adyen sends `paymentMethod.created`. Its illustrative TEST Visa payload has `merchantId`, `storeId`, `data.result: SUCCESS`, and `type: visa`. The earlier requirements table calls for a “Payment method webhook,” while this section calls Management-webhook subscription a recommendation; the page does not resolve whether these names specify the same subscription setting (raw lines 28–29, 50–73).
- **Failure and retry boundary:** Correct an immediate submission error before resubmitting. The page separately warns that a rare post-submission failure may have no automated alert without webhook subscription, and says to wait 24 hours before trying again in that case. A submitted request or example success event does not demonstrate a specific account's payment-method availability or payment acceptance (raw lines 75–79).

### Detail locators · 2026-09-15

- Merchant-account purpose, prerequisites, support/currency limits and typical availability: pinned raw lines 17–32.
- TEST/LIVE Customer Area request sequence: pinned raw lines 35–48.
- Asynchronous store-level Management webhook and illustrative Visa payload: pinned raw lines 50–73.
- Immediate error versus later silent failure and 24-hour retry instruction: pinned raw lines 75–79.
- Related management paths: pinned raw lines 81–85.

### Related · 2026-09-15

- [[adyen-platforms]] — main marketplace/platform integration context.
- [[source-adyen-docs-marketplaces-payment-methods-manage-payment-methods-api]] — managing configured methods by Management API; a separate operation.
- [[adyen-webhooks]] — general event-handling route.

## Raw Sources

- [[raw/adyen/docs/marketplaces/payment-methods/add-payment-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/payment-methods/add-payment-methods/2026-09-15|Add payment methods, captured 2026-09-15]]
