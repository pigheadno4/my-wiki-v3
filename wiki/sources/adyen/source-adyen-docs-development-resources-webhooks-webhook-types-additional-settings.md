---
title: "Adyen Standard Webhook Additional Settings"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/development-resources/webhooks/webhook-types/additional-settings"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/development-resources/webhooks/webhook-types/additional-settings/2026-12-27.md"
  - "adyen/docs/development-resources/webhooks/webhook-types/additional-settings/2026-09-15.md"
tags: [adyen, webhooks, standard-webhooks, additional-data, configuration]
---

## Overview

Adyen’s Standard webhook guide explains how to receive optional shopper and transaction information in additionalData. In the Customer Area, go to Developers > Webhooks, select and edit the webhook, check the desired options under Additional Settings if available, then save the configuration (2026-12-27, lines 17–27).

## Key takeaways

The settings and field inventory spans lines 31–230 of the 2026-12-27 capture. Include ESD Validation Result reports Adyen’s validation of level 2/3 data you submitted for an online payment, only in AUTHORISATION or CAPTURE webhooks. The listed fields are enhancedSchemeDataReceived, enhancedSchemeDataSubmitted, enhancedSchemeDataRefusalReasons and enhancedSchemeDataWarningReasons (lines 112–118).

For point-of-sale transactions, receiving the Payment Account Reference or contactless wallet token variant also requires enabling the corresponding option under Developers > Additional data (lines 40 and 94–96). ARN appears only in CAPTURE and REFUND events. The guide describes ARN for reconciliation when Adyen Acquiring does not handle settlement and acquirerReference when it does (lines 49–51).

Enabling payment-request metadata for 3D Secure payment webhooks may slightly delay receipt (line 141). The example shows captureDelayHours and alias for a test AUTHORISATION with those options enabled. The selected settings determine the fields, and the example establishes no default capture delay (lines 232–253).

> [!info] Documentation changes
> On 2026-09-15, the inventory went directly from device and browser information to extra costs (lines 109–114). On 2026-12-27, Include ESD Validation Result appears between those entries (lines 109–121), documenting four validation fields for AUTHORISATION or CAPTURE webhooks only when the merchant submitted level 2/3 data for an online payment. This addition establishes no rollout date or merchant eligibility. Both captures retain the same optional per-webhook setup (lines 19–27 in each) and capture-delay and alias example (2026-09-15, lines 225–262 and 2026-12-27, lines 232–269). Moto remains a shopper interaction value in both captures (2026-09-15, lines 194–202 and 2026-12-27, lines 201–209). Neither passage establishes an authentication exemption or a rule for non-exempt transactions.

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] documentation page explains how to configure optional additional shopper and transaction information for Standard webhooks. Enabled information is delivered in the webhook's `additionalData` object; the complete setting and field inventory remains in the pinned raw snapshot.

### Key takeaways · 2026-09-15

- Additional information is optional and configured per webhook in the Customer Area under **Developers > Webhooks**. The page says only some webhooks expose optional additional settings, so availability must not be assumed for every webhook.
- The fields included in `additionalData` depend on the settings selected. The example enables capture-delay and alias settings only; it illustrates the resulting shape rather than guaranteeing those fields for all events.
- Several entries have narrower conditions. For example, the Payment Account Reference and contactless-wallet token settings require a separate **Developers > Additional data** enablement for point-of-sale transactions; ARN is limited to `CAPTURE` and `REFUND` events and is described for reconciliation when Adyen Acquiring is not used for settlement.
- Some entries are payment-, acquirer-, event-, or channel-specific. Use the raw inventory to verify each setting's exact condition and emitted field names instead of treating the catalog as a universal Standard-webhook schema.
- Enabling metadata for 3D Secure payment webhooks may cause a slight delay in webhook receipt.

> [!warning] Configuration and snapshot boundary
> This page documents selectable settings in the captured Customer Area documentation. It does not prove that every setting is available to a particular merchant, webhook, payment method, region, or environment, nor that a configured field will be present on every event.

### Detail locators · 2026-09-15

- Purpose, `additionalData` delivery, and Customer Area enablement steps: `# Additional settings`, raw lines 17-29.
- Complete setting descriptions and emitted-field inventory: table under `# Additional settings`, raw lines 31-223.
- Point-of-sale secondary-enable conditions: raw lines 40 and 94-96.
- ARN settlement and event qualifications: raw line 49; payment-, acquirer-, and event-specific examples continue throughout raw lines 112-175.
- Metadata webhook-delay warning: raw line 134.
- Example Standard webhook and the statement that emitted fields depend on selected settings: `### Example`, raw lines 225-262.

### Related · 2026-09-15

- Company: [[adyen]]
- Concept: [[adyen-webhooks]]

## Raw Sources

- [[raw/adyen/docs/development-resources/webhooks/webhook-types/additional-settings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/development-resources/webhooks/webhook-types/additional-settings/2026-09-15|2026-09-15 snapshot — Standard webhook additional settings and emitted-field inventory]]
