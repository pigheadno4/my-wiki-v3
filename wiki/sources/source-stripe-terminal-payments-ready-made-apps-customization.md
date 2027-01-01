---
title: "Stripe — Terminal ready-made app customization"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/ready-made-apps/customization"
raw_files:
  - "stripe-terminal-payments-ready-made-apps-customization-2026-12-29.md"
  - "stripe-terminal-payments-ready-made-apps-customization-2026-11-07.md"
tags: [stripe, terminal]
---

## December 29, 2026 · Customization

Configure payments, statement descriptors, transaction visibility and refund permissions for standalone readers and the Stripe Terminal app at the default or location-specific scope. Shared settings affect both experiences at the same Location after you restart the reader or close and reopen the app.

- Under **Ready-made apps**, choose **Ready-made payments**, **Refunds and transaction history** or **Payment descriptors**. Use **Add settings** for missing custom settings. Click **Apply changes** for defaults or **Apply customizations** followed by **Apply custom settings** for custom settings. The Terminal Configuration API’s `standalone` hash requires preview access (L9–15, L40–45).
- Payment methods depend on amount and Location country and may require Dashboard activation. Select **Card-present payments** and **Manual preferred** to expose incremental and extended authorization options. With `manual_preferred`, supported methods require later capture through the Dashboard or API. Unsupported methods capture automatically. Increasing an authorization requires the API (L51–55, L66–91).
- Enable transaction history before configuring reader refunds. Refunds default to enabled without a passcode. To require one, enable **Require PIN** and enter a five-digit **Refund PIN**. Only Super Administrators, Administrators and Terminal Specialists can modify passcodes. Developers can also view them but cannot modify them. Avoid sequential or repeated digits. The app’s Terminal Operator role blocks refunds and Dashboard access. For standalone reader tipping, use **Payment** > **Tipping**, choose the same option for all currencies, save each currency’s values and then apply the settings (L126–155).

On November 7, 2026, the Dashboard instructions used **Manage locations**, an app or standalone filter, **Done** and **Apply changes**. They listed descriptor API fields and described optional reader passcodes and separate tipping settings (L20–21, L36–46, L125–146). On December 29, 2026, the guide distinguishes default and custom confirmation steps, explains descriptor editing and fallback, specifies the refund history prerequisite and five-digit PIN, and separates saving each currency’s tips from applying them (L40–45, L93–99, L140–155). Capture behavior, the API requirement for increases and passcode management permissions remain unchanged (November 7 L66–77, L121–123, December 29 L66–78, L134–136).

Evidence — [[raw/stripe-terminal-payments-ready-made-apps-customization-2026-12-29|Customization, December 29]] · Update a configuration L36–45, Payment settings L47–99, Transaction history and refunds L101–143, Tipping L145–155.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how to configure standalone mode readers and the Stripe Terminal app through the Dashboard or, with preview access, the Terminal Configuration API. It covered shared location settings, payment capture, transaction visibility, refund permissions and reader-only features.

## Key takeaways and detail locators

- **Configuration changes.** Shared settings applied to both experiences at the same Location. Changes took effect after restarting the reader or closing and reopening the app. The API used the `standalone` hash on a Terminal Configuration object and required preview access. The guide listed the Connect account, settlement merchant and transfer destination fields as standalone mode only. See L9–34 for fields and L36–46 for Dashboard steps.
- **Payment methods.** Both experiences supported Terminal card brands and additional methods such as Affirm, WeChat Pay and PayNow. Some methods required Dashboard activation. Availability depended on the transaction amount and the Location’s country. See L48–60.
- **Capture.** `payment_settings.capture_method` accepted `automatic_async` (default), `automatic` or `manual`. The separate `payment_settings.payment_method_options.card_present.capture_method` accepted `manual_preferred`. The default captured shortly after authorization. With `manual_preferred`, supported methods required later capture through the Dashboard or API, while methods without manual capture support were captured automatically. See L22–25 and L62–71.
- **Authorization adjustments.** With `manual_preferred` for card-present payments, incremental and extended authorization requests were optional. Each request field accepted `if_available` or `never`. Increasing an authorization required the API. After an increase, or when using extended authorization alone, capture was available through the Dashboard or API. See L24–25 and L73–87.
- **Transaction history.** History was enabled by default and could be disabled. Visibility defaulted to the same Location (`location`) and could expand to all in-person account transactions (`all_in_person`) or all account transactions including online payments (`all`). The list covered seven days. Search covered all dates within the configured scope and matched only the beginning of an internal note. See L89–109.
- **Refunds.** Standalone readers allowed refunds from transaction history without a passcode by default. Refunds could be disabled or set to `enabled_with_passcode`, which required a passcode. In the app, assigning the Terminal Operator role prevented users from creating refunds or accessing the Stripe Dashboard. See L31–32 and L111–119.
- **Passcode security.** Only Super Administrators, Administrators, Terminal Specialists and Developers could view passcodes. Only the first three roles could modify them. The guide advised against easily guessed admin passcodes, including sequential or repeated digits. See L121–128.
- **Tipping.** Only standalone readers supported tipping in this guide. The separate Dashboard tipping configuration allowed percentages, fixed amounts or custom entry. See L130–146.

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-payments-ready-made-apps-customization-2026-12-29|December 29, 2026 · Customization]]

- [[raw/stripe-terminal-payments-ready-made-apps-customization-2026-11-07|terminal/payments/ready-made-apps/customization · 2026-11-07]]
