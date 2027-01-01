---
title: "November 2026 Connect embedded tax threshold monitoring"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/tax-threshold-monitoring"
raw_files:
  - "stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-11-07.md"
tags: [stripe, connect, embedded-components, tax]
---

## December 29, 2026 · Tax threshold monitoring

Stripe’s private-preview Connect component lets connected accounts monitor potential sales tax obligations using sales volume and totals for Stripe-processed payments across monitored tax locations. It omits Dashboard information such as unattributed revenue.

- Follow the Tax on Connect software platforms guide, under which connected accounts are liable for tax collection. They must register with the relevant authorities before adding registrations to the platform. Collect those registrations and render both Tax settings and Tax registrations for compliance controls.
- Enable `components.tax_threshold_monitoring.enabled` when creating the Account Session, then initialize ConnectJS and render the component. Optional `setDisplayCountries` or React `displayCountries` filters visible locations by two-letter country codes. The default permits all countries.

> [!warning] Contradiction
> The Account Sessions v2 creation link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview`. The guide does not resolve which preview version to use.

On 2026-11-07 the guide showed only `/v1/account_sessions` (lines 22–31). On 2026-12-29 it retained that route and added a separate private-preview `/v2/core/account_sessions` example and access request (lines 24–53). The software-platform requirements, ConnectJS rendering, country filters and component preview access instructions stayed the same (2026-11-07 lines 17–20, 33–71 and 2026-12-29 lines 17–20, 55–93).

Evidence — [[raw/stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-12-29|Tax threshold monitoring, December 29]] · Lines 9–20 cover monitoring scope, demo limitations and requirements. Lines 24–53 show Account Sessions v1 and v2, especially the differing versions at lines 39 and 44. Lines 55–93 cover rendering, country filters and component access.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect embedded tax threshold monitoring

This private-preview [[stripe|Stripe]] component lets connected accounts view payment volume and total sales at the tax locations Stripe monitors, for payments processed through Stripe. It omits Dashboard information such as unattributed revenue. The described software-platform integration assigns tax collection liability to connected accounts. They register with the relevant tax authorities before the platform records those registrations. The guide requires Tax settings and Tax registrations to provide the separate compliance controls. [Monitoring scope and prerequisites](../../raw/stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-11-07.md#L5-L20)

Enable `components.tax_threshold_monitoring` in the connected account’s Account Session and render the component after ConnectJS initialization. The JavaScript `setDisplayCountries` setter and React `displayCountries` prop use two-letter country codes to limit which monitored locations users see. When omitted, this option applies no country filter to the locations shown by the component. [Account Session and client setup](../../raw/stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-11-07.md#L22-L55) · [Country visibility](../../raw/stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-11-07.md#L57-L67)

Sign in or register to request private-preview access. The demo differs from production and gives connected Custom accounts without Stripe Dashboard access as a production example that needs no user authentication. The capture supplies no observed grant, complete jurisdiction list, or actual tax obligation or collection result. [Demo scope](../../raw/stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-11-07.md#L13-L15) · [Access request](../../raw/stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-11-07.md#L69-L71)

## Related Pages

- [[stripe-tax#Key Concepts]]
- [[source-stripe-api-account-sessions-object#September 2024 Acacia tax embedded components]]
- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded tax settings]]
- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded tax registrations]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-12-29|December 29, 2026 · Tax threshold monitoring]]

- [[raw/stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-11-07|Connect embedded Tax threshold monitoring]]
