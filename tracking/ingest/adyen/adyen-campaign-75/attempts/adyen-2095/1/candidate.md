---
title: "Oracle Opera | Adyen Docs"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/plugins/oracle-opera"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/plugins/oracle-opera/2026-12-27.md"
  - "adyen/docs/plugins/oracle-opera/2026-09-15.md"
tags: [adyen, oracle-opera, hospitality, opi, terminals, tokenization]
---

## Overview

Adyen’s Oracle Opera hospitality plugin uses Oracle Payment Interface (OPI) 6.2 to send transaction messages directly from compatible Opera workstations to Adyen terminals. It supports on-premise, hosted and cloud setups. After creating a test account, contact Support to enable OPI in Customer Area (2026-12-27, lines 25–46).

## Key takeaways

Check-in preauthorization places a temporary hold. An end-of-day top-up can increase it, and Authorization Release returns it. Sales Completion charges the final amount at checkout. Sale/Purchase charges directly without preauthorization. Refund returns the authorized amount. Void reverses only a Sale/Purchase or Sales Completion within the same settlement day. OPI reverses a transaction if the POS-to-OPI connection ends before completion or the transaction times out (lines 54–68).

Get Token exchanges terminal-entered card data for a token usable for top-ups or final settlement. Get Token Bulk covers migration, third-party reservations and manual entry for phone bookings (lines 70–76).

For ecommerce, first have Support activate merchant-account settings. Checkout v71 or later offers transaction tokens and issuer IDs through /payments or /storedPaymentMethods. V70 or earlier offers only the transaction token through /payments. Store the token in Oracle (lines 82–118).

For an unreachable replacement terminal, run a PSP connection test and update Opera’s configured IP address. A static address or DHCP reservation can prevent address changes (lines 174–183).

> [!info] Documentation changes
> On 2026-09-15, lines 80–94 and 115–132 documented an unversioned ecommerce /payments flow. The earlier wiki’s unqualified Checkout instructions should be read as specific to that documented flow. On 2026-12-27, lines 86–118 and 142–159 place those settings under v70 or earlier and document a separate opi object, two endpoints and an optional issuer ID for v71 or later. The earlier wiki also summarized Reversal too broadly as connection loss or timeout. Both captures specify loss of the Oracle Hospitality POS-to-OPI connection before financial completion, or a transaction timeout (2026-09-15, line 66 and 2026-12-27, line 68). Both limit Void to the original Sale/Purchase or Sales Completion within the same settlement day (2026-09-15, line 64 and 2026-12-27, line 66). OPI 6.2, workstation compatibility, test enablement and terminal token uses remain unchanged (2026-09-15, lines 25–44 and 68–74 and 2026-12-27, lines 27–46 and 70–76). December adds replacement-terminal IP troubleshooting (2026-12-27, lines 172–183). The captures do not establish when these capabilities became available.

## Related

- [[adyen]] · [[adyen-oracle-opera]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen]] Docs snapshot describes the Oracle Opera hospitality/property-management integration using Oracle Payment Interface (OPI) 6.2 to connect Opera workstations to Adyen terminals. It also describes merchant-account-enabled OPI tokens for ecommerce payments. Its transaction-type list and example `/payments` payload are capabilities and instructions, not evidence that an individual guest payment, token migration or settlement succeeded. [[adyen-oracle-opera]]

### Key takeaways · 2026-09-15

- Adyen says its plugin supports Opera workstations compatible with OPI across on-premise, hosted and cloud setups; it does not provide an exact Opera release matrix. After creating a test account, the merchant must contact Support to enable OPI in Customer Area. OPI sends workstation transaction messages directly to the Adyen terminal; this route should not be merged with a separate Oracle retail/Xstore integration.
- Listed hospitality transaction types include preauthorization at check-in, optional daily top-up, authorization release, sales completion at checkout, direct Sale/Purchase, refund, same-settlement-day Void, connection-loss/timeout Reversal, and Get Token / Get Token Bulk. A preauthorized amount is a temporary hold, not a charge; Sales Completion or Sale/Purchase is the charging step described here. Void has the stated settlement-day limit. The page's labels do not verify the final state of any actual operation.
- Terminal-entered data can be exchanged for an OPI token kept in the Oracle database for later top-ups or final settlement. Get Token Bulk is also described for token migration, third-party reservations and manually entered phone reservations; it is not evidence that a bulk migration has been performed or is safe without its detailed controls.
- For ecommerce OPI tokens, Support must enable settings for the merchant account first. The guide instructs a Checkout `/payments` request with `additionalData.opi.includeTransToken=true`, `shopperInteraction=Ecommerce`, `shopperReference=not_provided`, `recurringProcessingModel=CardOnFile` and `storePaymentMethod=true`. The flag requests an OPI token; `opi.transToken` is returned in the response and is distinct from a recurring detail reference. The `not_provided` value is this guide's stated OPI-flow input, not a universal stored-credential rule; the sample `Authorised` response is not proof of any actual payment or permission.

### Detail locators · 2026-09-15

- **OPI architecture, workstation/platform scope and test enablement:** raw lines 23–44.
- **Hospitality transaction types, hold/charge distinction and void limit:** raw lines 48–74.
- **Ecommerce OPI-token enablement, request settings and illustrative response:** raw lines 76–143.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-oracle-opera]]
- [[adyen-terminal-api]] — separate terminal-message architecture context; OPI is the named Opera interface here
- [[adyen-tokenization]] — separate online stored-credential context

## Raw Sources

- [[raw/adyen/docs/plugins/oracle-opera/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/plugins/oracle-opera/2026-09-15|Adyen Oracle Opera integration — collected 2026-09-15]]
