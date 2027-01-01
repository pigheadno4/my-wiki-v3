---
title: "Stripe Terminal: BBPOS WisePad 3"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/readers/bbpos-wisepad3"
raw_files:
  - "stripe-terminal-readers-bbpos-wisepad3-2026-12-29.md"
  - "stripe-terminal-readers-bbpos-wisepad3-2026-11-07.md"
  - "stripe-terminal-bbpos-wisepad3-2025.md"
tags: [stripe, stripe-terminal, wisepad3, mobile-readers, firmware, bluetooth]
---

## December 29, 2026 · BBPOS WisePad 3

The 2026-12-29 Stripe Terminal reference lists firmware `4.01.09.00` for every BBPOS WisePad 3 country group. The changelog records its 2026-11-16 release for general bug fixes and code improvements.

- Connect the handheld reader to the iOS, Android or React Native Terminal SDK over Bluetooth Low Energy. USB is limited to Android.
- Check `deviceSoftwareVersion` on iOS or `softwareVersion` on Android. The version joins firmware, configuration name and key identifier with underscores. DE and CH each appear in two country rows without a selection rule. The CZ suffix is printed as `51001`.
- Review and accept the Terminal Design File License Agreement before downloading the `.STP` accessory files. Downloading indicates agreement.

> [!note] Unresolved availability and key identifier questions
> The 2026-12-29 availability banner omits Mexico. The software, configuration and key tables list MX, but those entries do not establish reader availability there. The AUMYNZ and SG software rows end in `491001`, while the key table lists `490001` as the initial identifier for AUMYNZSG and associates `491001` with HK. The reference does not explain how the APAC software suffixes relate to the initial identifier.

On 2026-11-07, all 19 country rows used `4.01.07.00`, while the newest changelog entry was `4.01.08.01` dated 2026-10-21 (lines 21–41, 51–54). On 2026-12-29, both the country rows and newest changelog entry show `4.01.09.00` (lines 21–41, 51–55). The 37-country banner, SDK and connection options, regional configuration names and key suffixes stayed the same (both captures, lines 8–19 and 23–41). Neither capture establishes installed firmware or rollout.

Evidence — [[raw/stripe-terminal-readers-bbpos-wisepad3-2026-12-29|BBPOS WisePad 3, December 29]] · 2026-12-29 lines 8–19 cover markets, connectivity and SDK fields. Reader software releases lines 21–41 list regional versions. Firmware versions lines 45–55 cover PCI identifiers and recent releases. Configurations and Key identifiers span lines 93–148. Accessories for the reader lines 150–154 give the license condition.

Related — [[stripe]] · [[stripe-terminal]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

[[stripe]]'s [[stripe-terminal|Terminal]] reference describes the BBPOS WisePad 3, a handheld reader with a display and PIN pad for PIN-authenticated payments. It connects to the iOS, Android, or React Native Terminal SDK by Bluetooth Low Energy, with USB limited to Android.

## Availability

The 2026-05-01 reference banner contains 24 country codes. The 2026-11-07 banner contains 37 codes, adding HK, BG, HR, CY, EE, HU, LV, LI, LT, MT, RO, SK, and SI. The 2026-11-07 [[raw/stripe-terminal-payments-setup-reader-bbpos-wisepad3-2026-11-07|WisePad 3 setup capture]] (line 8) and [[raw/stripe-terminal-mobile-readers-2026-11-07|mobile-reader overview capture]] (line 16) display the same 37 codes. The country lists describe this reader and do not establish feature-specific eligibility such as on-reader tipping.

> [!note] Mexico configuration and reader availability
> November lists Mexico in its country-version, configuration-history, and key-identifier tables. The November reader banner and both linked November availability lists omit Mexico. Reader availability for Mexico remains unresolved from these documents. For setup and integration navigation, see [[source-stripe-terminal-setup-wisepad3|WisePad 3 setup]] and [[source-stripe-terminal-mobile-readers|mobile-reader overview]].

## Software Version Format

The reader software version joins three components with underscores: `{firmware_version}_{config_name}_{key_identifier}`. Both captures route to `deviceSoftwareVersion` for iOS and `softwareVersion` for Android.

**Versions by region as printed in the captures**:

| Country group | 2026-05-01 | 2026-11-07 |
| --- | --- | --- |
| AUMYNZ | `4.01.03.00_Prod_APAC1_on_v28_491001` | `4.01.07.00_Prod_APAC1_on_v28_491001` |
| HK | — | `4.01.07.00_SZZZ_HK_v1_491001` |
| SG | `4.01.03.00_Prod_APAC1_off_v17_491001` | `4.01.07.00_Prod_APAC1_off_v17_491001` |
| ATBEDEITLUNLCH | `4.01.03.00_Prod_EU_W1_on_v28_510001` | `4.01.07.00_Prod_EU_W1_on_v28_510001` |
| FR | `4.01.03.00_FR_v26_511001` | `4.01.07.00_FR_v26_511001` |
| DE | `4.01.03.00_DE_v31_511001` | `4.01.07.00_DE_v31_511001` |
| DKNOSE | `4.01.03.00_Prod_EU_W2_on_v21_510001` | `4.01.07.00_Prod_EU_W2_on_v21_510001` |
| ESPT | `4.01.03.00_Prod_EU_W3_on_v13_510001` | `4.01.07.00_Prod_EU_W3_on_v13_510001` |
| CZ | `4.01.03.00_Prod_EU_E1_on_v9_51001` | `4.01.07.00_Prod_EU_E1_on_v9_51001` |
| BGHRRO | — | `4.01.07.00_SZZZ_EU_BG_HR_RO_v3_511001` |
| CYMT | — | `4.01.07.00_SZZZ_EU_CY_MT_v2_511001` |
| EELV | — | `4.01.07.00_SZZZ_EU_EE_LV_v3_511001` |
| CHHULI | — | `4.01.07.00_SZZZ_EU_CH_HU_LI_v4_511001` |
| LT | — | `4.01.07.00_SZZZ_EU_LT_v2_511001` |
| SK | — | `4.01.07.00_SZZZ_EU_RU_SK_v3_511001` |
| SI | — | `4.01.07.00_SZZZ_EU_SI_v2_511001` |
| IEGBFI | `4.01.03.00_Prod_EU_W1_off_v23_510001` | `4.01.07.00_Prod_EU_W1_off_v23_510001` |
| CA | `4.01.03.00_Prod_NA_off_v30_480001` | `4.01.07.00_Prod_NA_off_v30_480001` |
| MX | — | `4.01.07.00_SZZZ_MX_v6_481001` |

> [!note] Firmware table and changelog
> May lists firmware `4.01.03.00` in both the country-version table and the newest changelog entry. November's country-version rows all use `4.01.07.00`, while its newest firmware changelog entry is `4.01.08.01` dated 2026-10-21. Country rollout for the changelog release and installed firmware remain unresolved.

The country-version table lists DE both individually and in `ATBEDEITLUNLCH`. November lists CH both in `ATBEDEITLUNLCH` and `CHHULI`. The documents give no rule for picking a row. Both captures print the CZ suffix as `51001`. The APAC version rows for `AUMYNZ` and `SG` end in `491001`, while the separate key table lists `490001` as the initial identifier for `AUMYNZSG` and November also lists `491001` for HK. The relationship between those version suffixes and the separately labelled identifiers is unresolved.

## Firmware Changelog

| Firmware | Release date | Change |
| --- | --- | --- |
| `4.01.08.01` | 2026-10-21 | General bug fixes and code improvements |
| `4.01.07.00` | 2026-09-08 | General bug fixes and code improvements |
| `4.01.06.00` | 2026-08-03 | General bug fixes and code improvements |
| `4.01.05.00` | 2026-06-30 | General bug fixes and code improvements |
| `4.01.04.00` | 2026-05-26 | General fixes and support for Croatian, Turkish, Estonian, Hungarian, Latvian, Lithuanian, Maltese, Slovak, Slovenian, Romanian, and Bulgarian |
| `4.01.03.00` | 2026-04-21 | Fix for Cartes Bancaires manual network switching during PIN entry with an inserted card, allowing the payment flow to continue |

**PCI note**: PCI firmware ID `ABCDD` maps to version `AA.BB.CC.DD`. The published example `WPC3x.01-41041` maps to `4.01.00.41`.

## Configuration and Key History

The November configuration history adds initial entries for HK (`SZZZ_HK_v1`, 2026-10-12) and MX (`SZZZ_MX_v6`, 2026-10-02). See the captures' Configurations sections for historical PIN-type and country labels.

| Identifier | Country group as printed | Scope in key table |
| --- | --- | --- |
| `490001` | AUMYNZSG | Initial APAC identifier in both captures |
| `491001` | HK | Hong Kong identifier added in November |
| `510001` | ATBEDKFRDEIENLNOSEESCHGB | Initial European identifier in both captures |
| `480001` | CA | Initial North American identifier in both captures |
| `481001` | MX | Mexico identifier added in November |

## Accessories

For mechanical design files (.STP), Stripe requires reviewing and accepting the Terminal Design File License Agreement before downloading. The guide states that downloading indicates agreement to its terms.

## Raw Sources

- [[raw/stripe-terminal-readers-bbpos-wisepad3-2026-12-29|December 29, 2026 · BBPOS WisePad 3]]

- [[raw/stripe-terminal-readers-bbpos-wisepad3-2026-11-07|2026-11-07 reader reference]]
- [[raw/stripe-terminal-bbpos-wisepad3-2025|2026-05-01 reader reference]]
