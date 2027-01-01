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

Adyen terminals use Oracle Payment Interface (OPI) 6.2 to integrate with Oracle Opera. The plugin supports OPI-compatible Opera workstations in on-premise, hosted and cloud setups. After creating a test account, contact Support to enable OPI in Customer Area. OPI sends transaction messages directly from the workstation to the terminal (2026-12-27, lines 25–46).

## Key takeaways

Check-in preauthorization temporarily holds funds. An optional end-of-day top-up increases the hold. Authorization Release returns the held amount to the guest’s account. Sales Completion charges the final amount at checkout. Sale/Purchase charges directly without preauthorization. Refund returns the authorized amount. Void reverses the original Sale/Purchase or Sales Completion only within the same settlement day. OPI reverses a transaction if the Oracle Hospitality POS-to-OPI connection ends before financial completion or the transaction times out (lines 54–68).

Terminal tokens support top-ups or final settlement. Bulk exchange covers migration and reservation workflows (lines 70–76).

Before requesting ecommerce OPI tokens, have Support activate the retrieval settings on your merchant account. Checkout v71 or later offers transaction tokens and issuer IDs through /payments or /storedPaymentMethods. V70 or earlier offers only the transaction token through /payments. Store the token in your Oracle database (lines 82–118).

For an unreachable replacement terminal, check network connectivity, run a PSP connection test on the terminal and update its IP address in Opera’s PMS configuration. A static IP or DHCP reservation helps prevent recurrence (lines 174–183).

> [!info] Documentation changes
> The 2026-09-15 guide described an ecommerce /payments request without specifying a Checkout API version. It instructed merchants to set additionalData.opi.includeTransToken=true and shopperReference=not_provided. Its example showed opi.transToken inside additionalData (lines 80–94 and 115–132). The 2026-12-27 guide places those settings under Checkout v70 or earlier, where the issuer ID is unavailable. For v71 or later, it documents an opi request object and offers transaction tokens and issuer IDs through /payments or /storedPaymentMethods. It says token timing depends on the endpoint but gives no timing breakdown (lines 86–118 and 142–159). The September wiki’s request instructions cannot safely be applied across Checkout versions. Both guides instruct merchants to contact Support to activate the ecommerce OPI-token retrieval settings on their merchant account, wait until those settings are active before requesting the token and store the returned token in their Oracle database (2026-09-15, lines 80–82 and 2026-12-27, lines 82–84).
>
> The wiki summary of the 2026-09-15 capture overstated Reversal by referring generally to connection loss or timeout. Both captures say OPI reverses the transaction if the Oracle Hospitality POS-to-OPI connection ends before financial completion or the transaction times out. The earlier wiki also gave the Void time limit without identifying the eligible transactions. Both captures restrict Void to the original Sale/Purchase or Sales Completion within the same settlement day. Both describe Refund as returning the authorized amount to the guest’s account (2026-09-15, lines 62–66 and 2026-12-27, lines 64–68).
>
> OPI 6.2 remains the terminal integration version. Workstation eligibility still depends on OPI compatibility. Test setup, hold and charge distinctions and terminal token uses remain unchanged (2026-09-15, lines 25–44, 52–60 and 68–74 and 2026-12-27, lines 27–46, 54–62 and 70–76). December adds troubleshooting for an unreachable replacement terminal, including checking connectivity and correcting the terminal’s IP address in Opera’s PMS configuration (2026-12-27, lines 172–183). Neither capture establishes when the documented capabilities became available.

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
