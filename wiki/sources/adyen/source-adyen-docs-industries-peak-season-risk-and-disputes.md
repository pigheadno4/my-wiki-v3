---
title: "Peak-season risk and disputes | Adyen Docs"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/industries/peak-season/risk-and-disputes"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/industries/peak-season/risk-and-disputes/2026-12-27.md"
  - "adyen/docs/industries/peak-season/risk-and-disputes/2026-09-15.md"
tags: [adyen, risk-management, protect, disputes, peak-season]
---

## Overview

Adyen recommends Protect, part of Adyen Uplift, to distinguish fraud from legitimate increases in peak-season shopping frequency and value. The guide covers risk settings, attack detection and dispute readiness (2026-12-27, lines 17–21, 33–38, 61–79).

## Key takeaways

Send high-quality payment data, enable fraud data collection, verify team roles and check that every merchant account has a Protect risk profile. Premium features require account configuration and additional risk fees (lines 25–42).

If AVS or CVC post-authorization rules are enabled, consider disabling them because entry errors can increase declines. Adyen recommends Uplift Optimize security field optimizations for low-risk transactions only. Review default and dynamic 3DS rules and any premium Check for 3DS triggers. The optional Liability shift status blocked safeguard blocks transactions without liability shift (lines 43–52).

Monitor Risk & dispute analytics and Uplift fraud rates. If Protect blocks unexpectedly increase, investigate affected transactions and rules in Blocked by risk before changing settings (lines 54–59).

Confirm fraud before responding to issuer refusal spikes or tiny or zero-value attempts. Options include blocking attack BINs, temporarily always requesting a 3DS challenge or adding premium custom rules (lines 65–71).

Review dispute handling, enable Chargeback notices and check the dashboard regularly. If a transaction seems fraudulent, Adyen advises stopping shipment and refunding it to avoid a chargeback (lines 73–79).

> [!info] Documentation changes
> On 2026-09-15, the guide recommended Protect over RevenueProtect in combination with Uplift and separately suggested more lenient seasonal RevenueProtect rules and investigating excessive fraud refusals (lines 21, 31–32, 46–48, 64–67). On 2026-12-27, it describes Protect as part of Uplift and omits the separate RevenueProtect advice. It directs merchants facing an unexpected increase in Protect blocks to investigate affected transactions and rules in the Blocked by risk tab before changing settings (lines 21, 29–34, 40–44, 54–59). The omission does not establish RevenueProtect retirement or justify applying its tuning advice to Protect. The dashboard is now called Risk & dispute analytics in this guide. Conditional AVS/CVC tuning, 3DS safeguards, confirmation before attack responses and dispute precautions remain substantively unchanged (2026-09-15, lines 42–44, 50–62, 75–87 | 2026-12-27, lines 42–59, 67–79).

## Related

- [[adyen]] · [[adyen-risk-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen]] Docs snapshot gives peak-season recommendations for payment-risk settings, fraud monitoring and dispute readiness. It suggests Protect with Adyen Uplift, offers separate Protect/RevenueProtect tuning paths, and routes to dispute monitoring. It is dated operational guidance, not a claim that a merchant has those products enabled or that a risk change will prevent fraud, improve conversion or win a dispute. [[adyen-risk-management]]

### Key takeaways · 2026-09-15

- The guide says legitimate peak-season purchase volume, frequency and value can resemble suspicious patterns. It recommends high-quality payment-request data, fraud-data collection, Protect instead of RevenueProtect and Adyen Uplift. Protect premium features, including risk-based authentication, machine-learning and custom rules and analytics, require account configuration and bring additional risk fees; the page does not make premium access universal or specify every required payment field.
- Review team Customer Area risk/dispute roles and assign merchant accounts to Protect risk profiles. If post-authorization AVS or CVC rules are already enabled, the guide says to **consider** disabling them because shopper entry mismatches may increase declines, and recommends Uplift Optimize settings instead. For RevenueProtect, it suggests considering a temporary lower score or more lenient velocity/consistency/ShopperDNA rules. These are conditional tuning suggestions, not mandates or evidence that relaxing controls is safe for a particular merchant.
- Review default/dynamic 3DS rules; the page proposes a liability-shift-status blocking post-authorization rule and review of premium custom 3DS triggers. It does not establish liability shift, issuer authentication success or payment approval on any transaction. Monitoring dashboards show risk/dispute and fraud-rate signals, while rule changes and their effects require separate account-specific testing and observation.
- For possible scripted attacks, the guide says to investigate anomalous issuer refusals or zero/small-value attempts and **confirm** that activity is suspicious before blocking BINs, adding a temporary always-challenge rule or premium custom rules. An anomaly alone is not proof of fraud; those controls can affect legitimate shoppers.
- For disputes, review the dispute flow, enable Chargeback notices in Notification Center and monitor incoming cases. The page advises blocking shipment and refunding when a transaction seems fraudulent to avoid a chargeback; that is seasonal operational advice, not proof of fraud, a resolved dispute, a successful refund or financial finality. Exact defense windows and stage outcomes remain with the separate dispute guides.

### Detail locators · 2026-09-15

- **Seasonal context, Protect/Uplift and data/roles recommendations:** raw lines 17–36.
- **Protect/RevenueProtect profile and rule tuning:** raw lines 38–48.
- **3DS settings and performance monitoring:** raw lines 50–67.
- **Scripted-attack confirmation and conditional responses:** raw lines 69–79.
- **Dispute readiness and notices:** raw lines 81–93.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-risk-management]]
- [[adyen-3d-secure]] — separate authentication and liability-shift scope
- [[disputes]] — generic dispute lifecycle context

## Raw Sources

- [[raw/adyen/docs/industries/peak-season/risk-and-disputes/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/industries/peak-season/risk-and-disputes/2026-09-15|Adyen peak-season risk and disputes — collected 2026-09-15]]
