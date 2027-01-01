---
title: "Stripe — Product tax codes"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/tax-codes"
raw_files:
  - "stripe-tax-tax-codes-2026-12-29.md"
  - "stripe-tax-tax-codes-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Product tax codes

The December 29, 2026 Stripe Tax catalog lists `txcd_50022001` for membership fees that give customers future discounts on taxable goods sold by the membership seller. It classifies the fee as a service with an optional performance location and lists support since November 1, 2026.

- Sellers can set individual product codes or a Tax Settings preset. The preset applies only when the product lacks its own code. Codes requiring `performance_location` cannot be set on Product `tax_code` or Tax Settings `defaults.tax_code` (L19–33).
- Verify the exact identifier and category against the catalog or Tax Codes API. Preview-only codes require the relevant preview documentation. Other unlisted identifiers are unsupported. Use a General category when no specific code fits (L17, L35–47).
- Stripe calculates tax only in jurisdictions where the seller has an active registration. Without registration in the customer’s location, the calculation returns zero tax (L15).

> [!warning] Contradiction
> The leased vehicle extended warranty row `txcd_20091002` describes prepaid routine maintenance, while the maintenance row `txcd_20091003` describes repairs or replacement after the original warranty expires. The purchase rows pair these descriptions with the opposite labels. The December catalog leaves this conflict unresolved (L235–238).

On November 7, 2026, the table went directly from sport instruction fees to cash donations (L722–723). On December 29, 2026, it inserted `txcd_50022001` between them for membership fees granting future discounts on the membership seller’s taxable goods (L722–724). The row lists November 1, 2026 as the support date, which predates the earlier capture. Its addition establishes a newly documented classification without establishing when the service first accepted the code. The clothing and school uniforms example moved from November L17 to December L9 with unchanged wording. Preset precedence and performance location restrictions remained unchanged (both captures L19–33).

Evidence — [[raw/stripe-tax-tax-codes-2026-12-29|Product tax codes, December 29]] · December 29, 2026, L7–24 for classification and registration, L26–33 for performance location restrictions, L35–48 for code verification and general categories, L235–238 for the leased vehicle conflict, and L718–729 for fitness fees, discount memberships, donations, platform fees and shipping.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Tax catalog documented how product tax codes linked goods and services to tax rates, how preset codes applied, and which codes required a performance location. Its classification table covered physical goods, digital products, services and events, with usage conditions and support dates for individual codes.

## Key takeaways and detail locators

- Stripe calculated tax only in jurisdictions with an active tax registration. Without a registration in the customer’s location, the calculation returned zero tax (L13).
- The guide identified the catalog and Tax Codes API as authoritative for active codes, except those available only through a preview. It called for checking the exact identifier and category against the list or relevant preview documentation. Unlisted values outside that exception were unsupported (L15, L35–43).
- A product’s own code took precedence over the preset in Tax Settings. The guide recommended a General category when no specific code fit. General tangible goods used `txcd_99999999`, general services used `txcd_20030000`, and general electronically supplied services used `txcd_10000000`. The general services row described EU B2C taxation at origin and B2B taxation at destination. `txcd_00000000` covered nontaxable goods or services (L17–24, L37, L45–48).

> [!warning] Contradiction
> The concept’s general instruction to set a code on a Product or rely on the Tax Settings default omitted an exception. Codes requiring `performance_location` could be stored in neither Product `tax_code` nor Tax Settings `defaults.tax_code` (L26–31).

- The guide suggested the Events filter for locating required codes. The table also marked EV charging and idling fees as required. Commercial parking listed an optional location for hourly or daily use and a required location for weekly or monthly use, with exclusions for facilities serving only permanent tenants and their guests. Special resident exemptions had separate local conditions (L33, L133–134, L145, L147–149).
- For noncustomized SaaS, the personal and business codes were `txcd_10103000` and `txcd_10103001` without a download, and `txcd_10103100` and `txcd_10103101` with electronic transfer. Cloud-only AI services used `txcd_10105001` and `txcd_10105002`, while hybrid AI services with installed local components used `txcd_10105003` and `txcd_10105004`, respectively. These rows limited the personal versus business distinction to sellers with US sales (L53–61).
- Video game codes distinguished permanent and time-limited downloads, time-limited streaming, and downloaded or streamed access dependent on continued subscription payment. They excluded betting, gambling and lottery games. Permanent, non-subscription game downloads used `txcd_10201000`, while equivalent digital audio downloads used `txcd_10401100` (L15, L62–66, L95).
- Additional classification criteria included software customization and delivery (L67–71), live versus prerecorded instruction (L180–181, L193–197), separately billed optional or mandatory remote business SaaS setup (L242–243), clothing and occupational use (L244–266), prescription and purchaser conditions (L333–343), software maintenance terms (L588–601), and food bundle composition and beverage ingredients (L623–635, L652–701).
- In-person sporting spectators used `txcd_50012001` with a required location, virtual spectators used `txcd_50012002` with no location requirement, and competition participants used `txcd_50012003` with a required location. US-only in-person spectator codes `txcd_50012101` and `txcd_50012102` covered competitions hosted by high schools and colleges or universities respectively, with student-athlete teams at the corresponding level. The venue could be off campus (L709–713). Other admission variants appear at L702–708 and L714–717. The fitness and instruction rows excluded services by nonprofit sports organizations outside the US (L718–722).
- Platform Fee `txcd_90050001` covered marketplace or platform charges to businesses for facilitating distribution, discovery or sales. It excluded payment processing and card network fees. Credit Card Processing Services had its own entry, `txcd_20060051` (L186, L725).
- Combined shipping and handling `txcd_92010000` covered a single delivery and preparation charge. Shipping `txcd_92010001` covered delivery associated with a physical goods sale and excluded standalone transportation. Both rows required that customers have another way to obtain the goods. Handling Charge had a separate entry, `txcd_92010004` (L726–728).

> [!warning] Contradiction
> The leased vehicle rows paired the extended warranty label with prepaid routine maintenance (`txcd_20091002`) and the maintenance label with post-warranty repair or replacement (`txcd_20091003`). The corresponding purchase rows used the opposite pairing. The leased vehicle classifications remained unresolved (L235–238).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-tax-codes-2026-12-29|December 29, 2026 · Product tax codes]]

- [[raw/stripe-tax-tax-codes-2026-11-07|tax/tax-codes · 2026-11-07]]
