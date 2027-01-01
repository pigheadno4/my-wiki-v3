---
title: "Adyen · Account Configuration report"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/reporting/account-configuration-report"
raw_files:
  - "adyen/docs/reporting/account-configuration-report/2026-12-27.md"
tags: [adyen, reporting, docs]
---

## Overview

Adyen’s Account Configuration Report lets you compare payment method settings across merchant accounts and stores, identify missing payment methods or currencies, and look up acquirer account details and merchant IDs (MIDs) in bulk. You can generate a CSV at company or merchant account level (lines 17–31, 47–52, 119).

## Key takeaways

Any Adyen integration is eligible. To generate and download the report, you need Merchant admin, Merchant report or Generate reports. Download reports also lets you download an already generated report. Generation can take longer for accounts with many payment methods. The report uses your account’s time zone and supports manual or scheduled generation (lines 27–43, 116–119).

For all merchant accounts under your company, select the company account. For one merchant account and its stores and payment methods, select that merchant account. In Customer Area, go to Reports → Reports overview → Accounts → Account Configuration Report. Select Generate → Generate report, then download the CSV from Generated reports when ready (lines 47–52, 95–119).

Acquirer BIN is optional. If you need it, add it through Column configuration and save your selection before generating the report. You can also exclude or reorder columns. Configuring columns requires Merchant admin, Merchant report role, Merchant financial or Merchant POS Report role. Column changes can affect automated systems that consume the report (lines 105–116, 129, 178–206, 210–216).

Filter Payment Method Type in the CSV, for example on mc for Mastercard, then check the account, store, acquirer, MID and merchant category code fields. Payment Method MID Number shows `<internal>` for MIDs you do not own. For a single payment method, the guide also points to Customer Area → Settings → Payment methods with the View Acquiring Details role, or Management API GET /merchants/{merchantId}/paymentMethodSettings/{paymentMethodId} (lines 148, 208–234).

A configuration can occupy multiple rows by store, POS entry mode, application ID, custom routing flag, cardholder verification method or routing BIN configuration. An empty Store Code means the configuration is not store-specific. Empty Payment Method Currency Codes means any currency is accepted, and empty Payment Method Shopper Interaction means all sales channels apply (lines 125, 140, 153–159, 164–172, 176).

Among eligible configurations, Adyen first uses the lowest priority value. For equal priorities, selection is random in proportion to weight. A configured custom routing flag must match the value you send in additionalData.customRoutingFlag. If either delivery limit is set, the payment must include a delivery date for that configuration to apply (lines 149–150, 171, 174–175).

> [!info] Scope and limitations
> Company-level generation covers every merchant account under the company, but Adyen discloses only MIDs you own. Other MIDs appear as `<internal>` (lines 51–52, 148). Acquirer BIN is optional. If you need it, add it through Column configuration before generating the report. Column changes can affect automated systems that use the report (lines 105–116, 178–188, 210–216).

## Related

- [[adyen]] · [[adyen-reporting]]

## Raw Sources

- [[raw/adyen/docs/reporting/account-configuration-report/2026-12-27|December 27, 2026 snapshot]]
