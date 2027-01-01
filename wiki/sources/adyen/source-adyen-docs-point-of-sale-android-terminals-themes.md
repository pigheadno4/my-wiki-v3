---
title: "Customize your Android payment terminals with themes | Adyen Docs"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/android-terminals/themes"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/android-terminals/themes/2026-12-27.md"
  - "adyen/docs/point-of-sale/android-terminals/themes/2026-09-15.md"
tags: [adyen, point-of-sale, android-terminals, terminal-themes, branding]
---

## Overview

The 2026-12-27 guide covers Android payment terminal themes for Terminal API and standalone integrations on terminal software 1.120 or later. Creating and managing themes requires Merchant POS Terminal Management Admin in the Customer Area or an API credential with an API key and the Management API - Terminal themes read and write role for API calls (lines 31–36).

## Key takeaways

Create a named light or dark theme at company or merchant account level. Apply it separately at company, merchant, store or terminal level. Company-level application requires a company theme. Lower assignments override inherited themes. With none defined anywhere, terminals use Adyen dark mode. Customer Area users can also explicitly select Adyen (lines 23, 49–72, 216–231).

SVG is the only listed logo format. GIF is for non-logo use except on SFO1 and M450. Those models allow 100 MB, others 10 MB. Check screen and resolution limits by model. The wiki flags conflicting P630 idle-screen guidance (lines 59, 165, 475–500).

Live API asset additions and replacements are rate-limited. Follow Retry-After on HTTP 429. HTTP 200 confirms API application, with terminal pickup timing addressed separately. Unapply an in-use theme before deleting it (lines 36, 208, 251–256, 407, 429–473).

> [!warning] Contradiction
> Conflict between the 2026-09-15 and 2026-12-27 media rules. September listed JPG, PNG and GIF for all terminals, MP4 and MOV only for SFO1 and M450, and a general 100 MB maximum with video resolution limits (2026-09-15 lines 34–39). December lists SVG as the only logo format. For non-logo assets, it lists MP4 or QuickTime, JPEG/JPG and PNG across models, and GIF on all models except SFO1 and M450. Those two models retain a 100 MB maximum, while other models have a 10 MB maximum. Image and video resolution limits now vary by model and screen (2026-12-27 lines 475–500). Both captures give P630 as an idle-screen example (2026-09-15 lines 76–78, 2026-12-27 line 59). The wiki flags an internal conflict in December because the API instructions limit idle screens to SFO1 and M450 and the P630 table row marks idle unsupported (2026-12-27 lines 165, 493–500).
>
> The earlier wiki’s 2026-09-15 summary was too broad in describing the Adyen dark default without spelling out the distinction between local selection and inherited settings. It correctly acknowledged that September supplied no inheritance rule. September described the default and allowed explicit selection of Adyen in the Customer Area (2026-09-15 lines 21, 92–102). December retains explicit Adyen selection and explains that lower assignments override higher ones. Removing a lower assignment restores inheritance. An absent local assignment alone does not establish the default. Adyen dark mode is the automatic fallback when no theme is defined anywhere in the hierarchy (2026-12-27 lines 23, 216–231, 429).
>
> Both captures cover Terminal API and standalone integrations, Android terminal software 1.120 or later, company or merchant creation and four application levels (2026-09-15 lines 29–32, 45–50, 2026-12-27 lines 31–34, 49–72). December explicitly extends the Customer Area role requirement to management, adds Management API workflows and permissions, restricts company-level application to company-created themes, and documents logo precedence, logo permissions and live asset upload limits (2026-12-27 lines 32–36, 40–55, 72, 111–210, 356, 407–414). September’s general deletion instructions did not establish successful deletion while a theme was in use (2026-09-15 lines 108–115). December requires unapplying an in-use theme before deletion and distinguishes unapplication from deletion (2026-12-27 lines 429–473).
>
> September explicitly restricted customization to the new UI, described bypassing after-payment content upon another payment request and specified maintenance-call, WebSocket and manual configuration update behavior (2026-09-15 lines 32, 80–82, 104–106). December retains the warning that after-payment content increases transaction time and refers readers elsewhere for configuration timing (2026-12-27 lines 34–36, 61–65, 251–256). The omitted details do not establish older-UI support or changed terminal behavior.

## Related

- [[adyen]] · [[adyen-android-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 webpage snapshot describes Customer Area creation, application and management of visual themes for the new payment-flow UI on Android payment terminals. It covers Terminal API and standalone integrations. Route through [[adyen-android-terminals]] for the Android-device context; [[adyen-terminal-management]] is related for device-configuration timing. The page does not establish that a specific terminal has eligible software, a theme has downloaded, or a payment UI has rendered successfully.

### Key takeaways · 2026-09-15

- Creating themes requires the **Merchant POS Terminal Management Admin** Customer Area role. The guide limits customization to Android payment terminals on terminal software **1.120 or later** and the new UI introduced in that version. It does not establish current model availability or merchant eligibility.
- A theme can set light/dark appearance and model-specific media, with previews for each model and screen type. JPG, PNG and GIF images are listed for all terminals; MP4 and MOV video is limited to SFO1 and M450. The listed upload maximum is 100 MB, and the listed video resolution limit is 1280 × 800, or 574 × 634 for shopper-engagement screens.
- The documented surfaces are Home, Idle, After payment and Shopper engagement. Idle content is only for countertop terminals without battery power; shopper-engagement content is only for larger screens. After-payment content lengthens transaction time, but a new payment request bypasses it. This guide does not document altering cardholder/PIN entry or other security-sensitive payment screens.
- Creation occurs at company or merchant account level; applying a created theme is a separate Customer Area action at company, merchant, store or terminal level. The page does not state an inheritance or conflict-precedence rule between levels. Without a custom theme applied, Adyen's dark-mode theme remains the default.
- Applied changes take effect when the terminal downloads configuration during a maintenance call. With WebSockets enabled, the page says changes apply almost immediately; a manual terminal configuration update is another option. Theme creation or saving alone is not proof of applied device state. The page permits modifying or deleting themes, without describing the device-state result of deleting one that is in use.

### Detail locators · 2026-09-15

- [[raw/adyen/docs/point-of-sale/android-terminals/themes/2026-09-15#Requirements|Requirements]] — integration type, role, 1.120/new-UI hardware condition and media formats, model and size limits (lines 23–39).
- [[raw/adyen/docs/point-of-sale/android-terminals/themes/2026-09-15#How it works|How it works]] — company/merchant theme creation and separate multi-level application (lines 41–50).
- [[raw/adyen/docs/point-of-sale/android-terminals/themes/2026-09-15#Create a theme|Create a theme]] — appearance, model previews and Home/Idle/After payment/Shopper engagement screen conditions (lines 52–92).
- [[raw/adyen/docs/point-of-sale/android-terminals/themes/2026-09-15#Apply a theme|Apply a theme]] — level selection, default theme and maintenance/WebSocket/manual-update timing (lines 94–106).
- [[raw/adyen/docs/point-of-sale/android-terminals/themes/2026-09-15#Manage themes|Manage themes]] — modification and deletion controls (lines 108–115).

### Related · 2026-09-15

- [[adyen]] — provider context and dated website-source catalog.
- [[adyen-android-terminals]] — primary Android terminal and app context.
- [[adyen-terminal-management]] — related terminal configuration and maintenance route.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/android-terminals/themes/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/android-terminals/themes/2026-09-15|Android terminal themes (fetched 2026-09-15)]]
