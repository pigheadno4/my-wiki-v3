---
title: "November 2026 Connect embedded tax threshold monitoring"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/tax-threshold-monitoring"
raw_files:
  - "stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-11-07.md"
tags: [stripe, connect, embedded-components, tax]
---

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

- [[raw/stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-11-07|Connect embedded Tax threshold monitoring]]
