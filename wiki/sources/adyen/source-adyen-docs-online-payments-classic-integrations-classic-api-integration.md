---
title: "Adyen Classic API integration"
type: source
date_ingested: 2026-10-15
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/classic-integrations/classic-api-integration"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/classic-integrations/classic-api-integration/2026-12-27.md"
  - "adyen/docs/online-payments/classic-integrations/classic-api-integration/2026-09-15.md"
tags: [adyen, online-payments, classic-api, card-payments, authorization]
---

## Overview

The 2026-12-27 guide covers existing Adyen Classic Payment API integrations that collect raw card data on websites or mobile apps. The endpoint is inactive and unsupported for new integrations. Adyen directs new integrations to Checkout API and existing users to contact Adyen about migration. The raw-card flow requires PCI compliance at Level 1 or 2. Adyen recommends Client-Side Encryption to reduce PCI requirements (lines 16–27).

## Key takeaways

After creating a test account, obtain an API key or basic authentication credentials. From the merchant server, POST card details, merchantAccount, reference and amount with its value in minor units to /authorise (lines 29–36, 46–76).

After validation passes, risk analysis determines whether Adyen attempts authorization. The response includes a unique PSP reference. Authorised is an example. Set up webhooks for authorization or failure confirmation and capture an approved authorization when necessary to complete payment (lines 78–90, 122–134).

Where regional co-badging rules apply, present all supported brands. If the shopper chooses one, send it as selectedBrand in /authorise and complete payment with that brand (lines 92–102).

Eligible businesses may send enhanced scheme data for US domestic transactions in Classic additionalData at /authorise or, with manual capture, at /capture. Field paths depend on the operation and data type. Checkout API uses enhancedSchemeData instead (lines 104–120).

> [!info] Documentation changes
> On 2026-09-15, the guide referred readers to Directory Lookup for local payment methods (lines 23–27) and went directly from co-badged cards to next steps (lines 94–118). On 2026-12-27, the local payment methods label remains without that referral (lines 23–27). The guide adds optional enhanced scheme data instructions for eligible businesses processing US domestic transactions, with separate Classic /authorise and manual /capture field mappings and Checkout API migration guidance (lines 104–120). Neither edit establishes a change in service availability. The inactive status, migration advice, raw-card PCI condition, conditional authorization, regional brand choice and capture and webhook instructions remain unchanged (2026-09-15 lines 16–29, 48–118 and 2026-12-27 lines 16–27, 46–102, 122–134).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen webpage explains the legacy Classic API integration for accepting card payments on a merchant website or mobile application by collecting shoppers' raw card data and sending it in a server-side Payment API `/authorise` request. It says the endpoint is inactive and no longer supported for new integrations. Adyen directs new integrations to Checkout API and existing integrations to contact Adyen about migration. The raw-card route presumes PCI compliance at Level 1 or 2; the page recommends Client-Side Encryption if the merchant wants to reduce PCI requirements. This is documentation for an existing Classic flow, not evidence that an account can start a new integration.

### Key takeaways · 2026-09-15

- After test-account setup, the page tells the merchant to obtain an API key or basic-authentication credentials for calls to Adyen. From the merchant server, the example sends merchant account, reference, minor-unit amount, and card information to `/authorise`. See `Requirements` and `Authorise request` in the raw snapshot.
- For a request that passes validation, Adyen describes risk analysis followed, depending on the outcome, by an authorization attempt and payment response. The response includes a unique PSP reference usable later for cancel/refund. The shown `Authorised` result is an example, not a promised outcome. See `Authorise response`. Authorization and its response are separate from the capture and webhook steps linked under `Next steps`.
- For co-badged cards in regions covered by the cited regulatory guidance, the shopper must be able to select a preferred brand, and a selected brand must be used to complete the payment. The page instructs the merchant to present supported brands and pass a shopper-selected brand as `selectedBrand` in `/authorise`. See `Requirements for co-badged cards`.

### Detail locators · 2026-09-15

- `Authorise request`: test-card route, exact request example, minor-unit example, and link to the PaymentRequest API reference for further required fields.
- `Authorise response`: conditional processing sequence, sample PSP reference/result, and link to possible PaymentResult codes and fields.
- `Next steps`: capture approved authorization when necessary to complete payment, and set up webhooks for confirmation of authorization or failure.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[adyen-pci-dss-compliance]]
- [[adyen-payment-capture]]
- [[adyen-webhooks]]

## Raw Sources

- [[raw/adyen/docs/online-payments/classic-integrations/classic-api-integration/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/classic-integrations/classic-api-integration/2026-09-15|Adyen Classic API integration, 2026-09-15 snapshot]]
