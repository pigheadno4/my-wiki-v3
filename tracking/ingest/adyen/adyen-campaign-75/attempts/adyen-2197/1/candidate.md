---
title: "Adyen Docs: Cellular failover for payment terminals"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/design-your-integration/network-and-connectivity/cellular-failover"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/cellular-failover/2026-12-27.md"
  - "adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/cellular-failover/2026-09-15.md"
tags: [adyen, point-of-sale, cellular-failover, terminals, connectivity]
---

## Overview

Adyen’s 2026-12-27 guide covers Terminal API and standalone payment terminals. When primary internet access fails, terminals can switch to cellular and return when the primary connection recovers. Failover covers Adyen services and excludes other installed apps’ network requests. Built-in cellular hardware or a cellular router can provide connectivity. The 3G sunset affects 3G-only terminals (lines 21–31, 49–65).

## Key takeaways

Cloud payments still require POS app internet access. Local requests require both endpoints on the LAN. The 36-second wait applies after the terminal receives a local request but cannot reach the internet through its primary connection (lines 76–110).

For standalone backup or standalone fallback on an integrated terminal, the alternatives section requires a built-in printer and configured offline payments. The local network-loss scenario only recommends considering offline payments. Merchants bear the full risk of offline failed captures, chargebacks and disputes (lines 42–47, 94–105).

The Management API controls one terminal’s SIM at a time. Deactivation disables cellular access. After reactivation, follow the non-Android cellular toggle instructions or restart Android terminals (lines 114–127, 599–619). Third-party SIMs have model, firmware and installation restrictions (lines 30, 621–638). Brazil has a separate Android operator-selection procedure (lines 640–663). Cellular pricing and anticipated Android data bundles are dated statements (line 57).

> [!warning] Contradiction
> Conflict between the standalone backup requirements in the two captures. On 2026-09-15, lines 60–65 required a built-in printer and either cellular connectivity or offline payments. On 2026-12-27, lines 42–47 require a built-in printer and configured offline payments for both standalone backup and the newly documented standalone fallback on an integrated terminal. The wiki flags a further tension within December because line 105 merely suggests considering offline payments for those local network-loss alternatives. Cellular access alone cannot be assumed sufficient under the December requirements.
>
> The earlier wiki summary of the 2026-09-15 guide overstated offline-payment eligibility by saying offline payments were available only for local communications. September lines 62–63 describe local integration eligibility and separately allow offline payments on a standalone backup. December lines 44–45 retain the local option and explicitly require offline configuration for both standalone alternatives. The earlier summary also compressed SIM recovery into an apparent choice between re-enabling cellular and rebooting. September lines 349–367 and December lines 601–619 specifically require an Android restart after a SIM status change.
>
> December lines 94–105 add integrated standalone fallback and explicitly cover loss of the POS app’s LAN connection alongside terminal disconnection. September lines 94–106 covered standalone backup and illustrated terminal disconnection. The cloud internet dependency and local 36-second scenario remain unchanged (2026-09-15 lines 79–92, 108–111 and 2026-12-27 lines 79–92, 107–110).
>
> The general manual operator-selection model list, firmware 1.134 minimum, Support enablement and automatic-selection recovery appeared on 2026-09-15 at lines 29–31 and 369–381. The 2026-12-27 requirements and management sections omit that procedure (lines 25–31, 599–623). Omission establishes neither withdrawal nor unrestricted availability. Both captures retain the separate Brazilian Android procedure and describe a regulatory roaming limit of up to 90 days without naming a regulator (2026-09-15 lines 402–425 and 2026-12-27 lines 640–663).
>
> December separates newer and earlier test SDK examples (lines 129–597), where September presented one set (lines 130–345). The per-terminal SIM status operation remains unchanged (2026-09-15 lines 115–128 and 2026-12-27 lines 114–127). Both captures retain the same third-party SIM restrictions and prospective Android pricing language (2026-09-15 lines 28, 48–52, 383–400 and 2026-12-27 lines 30, 55–59, 621–638).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen documentation page describes cellular failover for payment terminals in Terminal API or standalone point-of-sale setups. A terminal with usable cellular access can switch from a primary Wi-Fi or Ethernet path when it cannot reach the internet and return when the primary path recovers. The page distinguishes terminal connectivity from the POS app's connectivity, explains local and cloud failure scenarios, and gives SIM-management and terminal-model qualifications. This 2026-09-15 snapshot does not prove current cellular coverage, fees, account enablement, or successful payment processing.

### Key takeaways · 2026-09-15

- Failover carries Adyen-related terminal services such as payments and diagnostics; it does not carry network requests from other apps installed on the terminal. A terminal may use built-in cellular hardware and an Adyen-supplied SIM, or a cellular router where hardware is absent. 3G-only terminals face the linked 3G-coverage sunset. See **Requirements** and **Cellular connection and alternatives**.
- In cloud communications, terminal failover can help if the POS app still has internet access to send its request through Adyen. If the POS app itself has no internet, terminal failover does not restore its send/receive path. In local communications, failover does not help when the terminal loses the LAN connection needed to receive the POS request; it can help when the LAN remains connected but the terminal's internet path fails, with the page describing a 36-second wait before cellular use. See **Understanding cellular failover scenarios**.
- The page suggests standalone backup terminals or offline payments for some failed-path scenarios. Offline payments are available as an alternative only for local communications in this page, and the merchant is fully liable for failed captures, chargebacks, and disputes related to offline payments. A standalone backup must have a built-in printer plus cellular connectivity or offline payments enabled. See **Using a cellular router** and the scenario sections.
- Adyen says SIMs are activated and cellular is enabled by default. Management API GET/PATCH terminal-settings calls can inspect or change one terminal's `simcardStatus` (`ACTIVATED` or `INVENTORY`); deactivation removes cellular access. After reactivation, the terminal needs cellular re-enabled or a reboot, with different non-Android and Android steps. The response returns all terminal settings at the requested level. See **Manage cellular connectivity on the terminal**.
- Third-party SIM use is limited here to AMS1, S1U2, S1F2, S1F2L, and S1E2L on firmware 1.93 or later; it requires account-manager activation details and the second SIM slot, without removing the pre-installed SIM. Manual operator selection has a different model list, firmware 1.134 or later, and prior Support enablement. Brazil's local-operator steps have a separate Android-terminal firmware 1.96 or later condition. See **Requirements**, **Select a network operator manually**, **Activating a third-party SIM card**, and **Switch to a local network operator in Brazil**.
- At the snapshot, the page says Adyen did not charge for cellular connection use, while forecasting Android app-traffic data bundles and continued no-fee payment/terminal-update traffic. This is dated future-looking pricing language, not current commercial terms. See **Using terminals with cellular connectivity**.

### Detail locators · 2026-09-15

- **Requirements** — Terminal API/standalone scope; third-party SIM and manual-selection model/firmware gates; Adyen-service-only traffic; Support enablement.
- **Cellular connection and alternatives → Using terminals with cellular connectivity** — built-in hardware, pre-installed SIM, primary/cellular return behavior, dated fee language, and 3G sunset.
- **Cellular connection and alternatives → Using a cellular router** — router option, standalone/offline alternatives, printer and connectivity requirements, and offline-payment liability.
- **Understanding cellular failover scenarios** — four distinct cloud/local and no-network/no-internet cases, including the local 36-second example.
- **Manage cellular connectivity on the terminal** — Management API GET/PATCH `simcardStatus`, one-terminal-at-a-time scope, return payload, and platform-specific re-enablement/reboot. Code examples name older SDK versions and do not establish current library behavior.
- **Select a network operator manually** — Support enablement, menu steps, and automatic-selection fallback.
- **Activating a third-party SIM card** — account-manager, APN/serial, firmware, second-slot, and SIM-priority steps.
- **Switch to a local network operator in Brazil** — Brazil-specific regulatory and terminal/firmware/menu qualifications.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-terminal-api]]

## Raw Sources

- [[raw/adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/cellular-failover/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/design-your-integration/network-and-connectivity/cellular-failover/2026-09-15|Adyen Docs — Cellular failover (2026-09-15)]]
