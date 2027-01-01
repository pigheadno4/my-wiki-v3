---
title: "Adyen Risk and Dispute Analytics Monitoring"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/risk-management/dispute-and-fraud-monitoring"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/risk-management/dispute-and-fraud-monitoring/2026-12-27.md"
  - "adyen/docs/risk-management/dispute-and-fraud-monitoring/2026-09-15.md"
tags: [adyen, risk-management, fraud, disputes, analytics]
---

## Overview

Adyen’s December 27, 2026 guide describes the Customer Area Risk & dispute analytics dashboard for online and in-person payments. Under Analytics, users can examine risk decisions, issuer responses, chargebacks, scheme monitoring, dispute handling and refund trends. Access depends on the tab (lines 19–52).

## Key takeaways

Allowed by risk shows transactions that passed the merchant’s risk settings and rules, including issuer authorization or refusal and later chargebacks. Blocked by risk covers risk-engine blocks before or after authorization. Dashboard filters apply to both tabs, Overview, Disputes and Refund activity (lines 54–61, 93–104).

Card monitoring programs shows projected performance for Visa VAMP and Mastercard ECP and EFM only at company-account level. Schemes assess monthly performance against program-specific criteria. Entry can bring fines and processing consequences (lines 106–143). Visa thresholds and exceptions appear at lines 153–206, Mastercard at 208–240 and other schemes at 242–331.

Disputes excludes RFIs. Pending means the issuer’s decision is outstanding after defense (lines 46, 350–362). Refund activity includes referenced and unreferenced in-person refunds. Users can exclude the latter. Shopper DNA requires Protect premium and the listed user roles. Shopper attributes are masked by default (lines 43–45, 396–406, 432–436).

> [!warning] Contradiction
> Conflict between the documented Refund activity routes. On 2026-09-15 the general dashboard instructions used Analytics > Risk & dispute analytics, but the refund section directed users to Insights > Risk & dispute management (lines 47–49, 382–386). On 2026-12-27 both sections use Analytics > Risk & dispute analytics (lines 50–52, 398–402). This resolves the discrepancy in the guide without establishing when the interface changed or whether the earlier route still works.
>
> The 2026-09-15 guide gave one general role list and applied dashboard filters to Overview, Disputes and Refund activity (lines 37–43, 51–58). The 2026-12-27 guide separates permissions by tab and adds Allowed by risk and Blocked by risk to the filter scope. It distinguishes issuer decisions and later chargebacks from risk-engine blocks before or after authorization (lines 38–46, 54–61, 93–104). The new requirements do not specify a general Refund activity role.
>
> The wiki summary dated 2026-10-12 understated shopper DNA permissions by mentioning Merchant View PII only for unmasking. The 2026-09-15 requirements already listed View Payments, Merchant View PII and Merchant View Oil Splash together for page access (lines 40–42, 420). The 2026-12-27 guide retains all three, Protect premium and default masking (lines 43–45, 436). Both captures retain company-only Visa and Mastercard monitoring, the RFI exclusion and the same scheme criteria (2026-09-15 lines 43, 90–315 and 2026-12-27 lines 46, 106–331).

## Related

- [[adyen]] · [[adyen-risk-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen documentation snapshot describes the Customer Area **Risk & dispute analytics** dashboard for reviewing risk performance, chargeback and fraud trends, dispute handling, and refunds across online and/or in-person payments. Its Overview, Card monitoring programs, Disputes, and Refund activity tabs serve different purposes. See [[adyen]] and [[adyen-risk-management]].

### Key takeaways · 2026-09-15

- The dashboard requires an eligible Customer Area role. Dashboard filters such as date range, merchant account, issuer region, and payment method apply to Overview, Disputes, and Refund activity; the risk-performance section has additional filters.
- The **Card monitoring programs** tab is limited to Visa and Mastercard scheme programs at the **company account** level. The page separately documents monitoring criteria for other schemes, including Cartes Bancaires, Elo, Pulse, and UnionPay; those entries do not expand the tab's stated coverage. The **Disputes** tab excludes Requests for Information (RFIs).
- Scheme program calculations and thresholds differ by network, region, metric, and effective date. This snapshot describes monthly monitoring and dated Visa VAMP thresholds, plus Mastercard and other scheme criteria. Reaching a scheme threshold can place a merchant in a monitoring program, with possible fines and, in the worst case, consequences for payment processing. Treat the listed thresholds as snapshot evidence, not current scheme-policy or account-status verification.
- The US-specific Visa Secure Excessive Fraud Program concerns fraudulent transactions successfully authenticated with 3D Secure 2, issued in the US and processed through Visa US acquiring. The page says program entry makes Visa reason-code `10.5` fraud disputes non-defendable by the merchant, with a 120-calendar-day issuer filing window from identification. This consequence is conditional on that program, not a general result of using 3D Secure 2.
- The Disputes tab groups metrics by chargeback type, defense method, status, issuer, and reason code, with Amount or Count views. Its status and defense-method labels have specific definitions in the raw; do not equate a pending dispute with a loss or an automatically defended dispute with a win.
- Refund activity covers online and in-person payments, including referenced and unreferenced point-of-sale refunds. **Top refund contributors** can route to shopper DNA, but shopper DNA requires Protect premium and role-gated access; shopper attributes are masked by default, with **Merchant View PII** needed to see unmasked details.

### Detail locators · 2026-09-15

- Dashboard purpose, tabs, integration types, roles, and limitations: lines 15–43.
- Navigation and filter scope: `## Risk & dispute analytics dashboard`, lines 45–59; Overview and risk-performance drill-down at lines 60–89.
- Company-account Card monitoring tab and Visa/Mastercard program list: lines 90–104. Scheme metric definitions and monthly consequences: lines 106–127.
- Visa VAMP definitions, dated thresholds, count/region criteria, and RDR/CDRN treatment: lines 129–170; US-only Visa Secure Excessive Fraud Program and reason-code `10.5` consequence: lines 171–190.
- Mastercard ECP/EFM criteria, including Australian distinction: lines 192–225. Other scheme sections: Cartes Bancaires lines 226–243, Elo lines 244–277, Pulse lines 278–292, UnionPay lines 293–316.
- Disputes filters, defense/status definitions, and breakdown: `## Disputes`, lines 317–379.
- Refund coverage, metrics, shopper DNA access, and industry context: `## Refund activity`, lines 380–431.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-risk-management]] — provider risk-management concept and reciprocal source route.
- [[disputes]] — cross-provider dispute concept.

## Raw Sources

- [[raw/adyen/docs/risk-management/dispute-and-fraud-monitoring/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/risk-management/dispute-and-fraud-monitoring/2026-09-15|Adyen monitor risk performance (2026-09-15)]]
