---
title: "Adyen Surcharge Compliance Guide"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/development-resources/surcharge-compliance"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/development-resources/surcharge-compliance/2026-12-27.md"
  - "adyen/docs/development-resources/surcharge-compliance/2026-09-15.md"
tags: [adyen, surcharging, compliance, cards, ecommerce, in-person]
---

## Overview

Adyen’s 2026-12-27 guide covers ecommerce and in-person surcharge compliance. The Adyen surcharge feature does not enforce card-network requirements or local regulations. Merchants and platforms remain responsible for applicable rules, including those affecting platform users. Local regulations generally take precedence. The guide recommends consulting legal advisers and checking current network rules (lines 19–23).

## Key takeaways

Discover and, in Canada and the US, Visa require notice to Adyen at least 30 days before first surcharging. Platforms must include their policy and procedures. Mastercard’s credit-card intent form is described as unnecessary pending revised rules (lines 25–62).

Adyen reports surcharges to schemes. Ecommerce support requires an API-only integration. When applying a surcharge, specify its amount in the `surcharge` object of `/payments` and set `amount.value` to the original transaction amount plus the surcharge. For configured in-person surcharges, the terminal or Mobile SDK calculates the surcharge and the Terminal API request needs only the original transaction amount (lines 64–70).

Disclose charges beforehand, post signs identifying affected methods and costs, allow cancellation or another payment method before application, and itemize the surcharge on receipts. Platforms bear users’ fines (lines 72–127).

See Australia’s restrictions (lines 129–133), Canadian and US prohibitions and caps without automatic rejection (lines 135–164, 201–231), EEA restrictions and New Zealand’s cost limits (lines 166–199).

> [!info] Documentation changes
> The 2026-09-15 guide attributed Australia’s announced surcharge ban to the main card networks following the Reserve Bank of Australia’s recommendation (lines 129–131). The 2026-12-27 guide identifies AusPayNet as announcing the no-surcharge rules and adds references for covered schemes, local payment methods and business implications (lines 129–131). Both captures retain 1 October 2026 and the same seven named networks for debit, credit and prepaid transactions (2026-09-15, line 133 and 2026-12-27, line 133). That date had passed by the December capture, but the unchanged prospective wording does not establish implementation or automatic enforcement. Relative links became absolute without changing instructions (2026-09-15 and 2026-12-27, lines 31, 81 and 235–236). Notification, reporting, disclosure, fines and other regional guidance remain substantively unchanged (both captures, lines 19–127 and 135–231). Both still anticipate revised Mastercard rules later in 2026 (line 35).

## Related

- [[adyen]] · [[adyen-surcharging]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen development-resources snapshot gives general and regional surcharge-compliance guidance for merchants and platforms. It covers scheme notification, reporting, customer disclosure, cancellation choice, receipts, potential fines, and country or region examples across ecommerce and in-person payments. The page expressly says it is not legal advice and that the Adyen surcharge feature does not enforce card-network or local-law compliance. See [[adyen]] and [[adyen-surcharging]].

### Key takeaways · 2026-09-15

- Responsibility for applicable surcharge rules remains with the merchant or platform, including rules applying to platform users. Adyen directs readers to current network rules and legal advisers; local regulations may override network requirements. This 2026-09-15 snapshot does not establish today's legal permission, caps, notification status, or account enablement.
- Scheme notification is conditional: the captured page says Discover requires notice to Adyen at least 30 days before first surcharging, and Visa requires the same for Canada and the United States. It says Mastercard was updating its rules later in 2026 and, at capture time, its surcharge disclosure form was not required for credit-card intent registration. Treat that Mastercard status as dated, not current.
- The reporting path differs by integration. For ecommerce, the page limits the surcharge feature to API-only integration: `/payments` carries the surcharge in `surcharge`, while `amount.value` is original transaction amount plus surcharge. For in-person payments, the terminal or Mobile SDK calculates the surcharge from configuration, and the Terminal API payment request contains the original transaction amount. Do not transfer the ecommerce request arithmetic to Terminal API.
- Before applying a surcharge, the page calls for customer disclosure of its amount or rate, appropriate signage, and a choice to cancel or use an alternative payment method. Receipts need a separate surcharge line item. Adyen provides no signage template through the surcharge feature. The page says network non-compliance fines are passed through to the merchant or platform; platforms are liable for fines incurred by their users.
- Regional restrictions and caps are network-, card-type-, location-, and date-dependent. The snapshot says Canada and the United States prohibit debit/prepaid surcharging and that Adyen does not automatically reject such attempts or over-cap surcharges. It describes EEA-issued consumer cards in the EEA and SEPA transactions as non-surchargeable, with country-specific treatment for commercial cards. The Australia section says listed card-network debit, credit, and prepaid surcharging would cease from 1 October 2026; this future-at-capture date now requires current source verification before operational use.

### Detail locators · 2026-09-15

- Scope, legal-advice caveat, merchant/platform ownership, and local-rule priority: lines 15–23.
- Scheme notification and dated Mastercard status: `## Notification requirements`, lines 25–62; Discover lines 29–31 and Visa Canada/US lines 37–62.
- Ecommerce API-only versus in-person terminal/Mobile SDK surcharge reporting: `## Reporting the surcharge amount`, lines 64–70.
- Customer disclosure, signage, cancellation choice, and receipt line: lines 72–110. Fines, examples, and platform-user liability: lines 112–127.
- Region-specific snapshot sections: Australia lines 129–133; Canada lines 135–164; Europe lines 166–177; New Zealand lines 179–199; United States lines 201–231. Check exact card types, caps, and jurisdictional qualifications at these locators before use.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-surcharging]] — online surcharge feature and reciprocal compliance-guide route.
- [[source-adyen-docs-online-payments-surcharge]] — API-only online feature flow and payment lifecycle.

## Raw Sources

- [[raw/adyen/docs/development-resources/surcharge-compliance/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/development-resources/surcharge-compliance/2026-09-15|Adyen surcharge compliance guide (2026-09-15)]]
