---
title: "Connect Risk and Liability Management"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/risk-management"
raw_files:
  - "stripe-connect-risk-management-2026-11-07.md"
tags: [stripe, connect, risk, losses, managed-risk]
---

## November 2026 Connect risk management options

The November 7, 2026 [[stripe|Stripe]] Connect risk guide separates where a negative transaction lands from who bears unrecoverable connected-account losses. Refunds and chargebacks from direct charges affect the connected account balance. Those from indirect charges, including destination charges and separate charges and transfers, affect the platform balance. The platform always covers its own negative balance. The guide advises marketplaces using indirect charges to assign negative-balance responsibility to the platform and explains that assigning Stripe connected-account liability does not shift the platform’s own losses. [Raw lines 9–26.](../../raw/stripe-connect-risk-management-2026-11-07.md#L9-L26)

### Collection and reserves

The risk guide describes an initial attempt to collect a negative balance from the connected account’s external account regardless of ultimate responsibility. In the platform-liable branch, it describes holding platform funds in reserve pending collection and transferring reserve funds to cover a balance that remains negative for 180 days. Use the separate [[source-stripe-connect-account-balances#Loss responsibility and external debit|account-balances guide]] for the documented conditions on external debits and [[source-stripe-connect-account-balances#Platform reserves and collection|reserve collection]]. The general description supplies no observed debit and does not settle the applicability of every debit condition. [Raw lines 18–26.](../../raw/stripe-connect-risk-management-2026-11-07.md#L18-L26)

### Connected-account responsibility matrix

| Decision | Stripe responsible | Platform responsible |
| --- | --- | --- |
| Payment fees and losses | Stripe covers losses from negative connected-account balances and can charge payment fees to the connected account or platform. | The platform can incur connected-account losses and pays Stripe’s payment fees. |
| Payments risk and reserves | Stripe manages connected-account payments risk, can contact or act against accounts, and offers Managed Risk. Stripe holds no platform reserve for these losses. | The platform manages the risk without Managed Risk. Stripe might hold a platform reserve, and the platform can hold reserves on connected-account balances. |
| Dashboard and KYC | Full Stripe Dashboard or Express Dashboard. Stripe collects KYC. | Express is listed and full Stripe Dashboard is excluded. The platform collects KYC except for Express accounts. |
| Platform operations | The platform cannot pause connected-account payments or payouts or directly debit connected-account balances. Treasury and Issuing are unavailable. | The platform can pause payments or payouts, directly debit in certain regions and offer Treasury and Issuing. |

In the Stripe-responsible branch, the guide says Stripe charges no additional negative-balance-liability fee if the platform pays the listed prices for other Stripe fees. It lists no additional fee in the platform-responsible branch. Express Dashboard with Stripe responsible for negative balances is public preview in this capture, with the exact SDK configuration string `2026-10-28.preview` specified for connected-account creation. [Raw lines 28–47.](../../raw/stripe-connect-risk-management-2026-11-07.md#L28-L47)

Check `defaults.responsibilities.losses_collector` on Accounts v2, with `include=defaults`, or `controller.losses.payments` on Accounts v1. Both use `stripe` for Stripe and `application` for the platform. [Raw lines 49–56.](../../raw/stripe-connect-risk-management-2026-11-07.md#L49-L56)

### Transaction risk and account risk

Transaction risk concerns chargebacks and follows the charge pattern. Account risk encompasses credit and fraud risk that can leave connected-account obligations unrecoverable. The guide identifies Radar, Managed Risk for platforms without connected-account negative-balance responsibility, and separate KYC, screening and compliance controls. The matrix provides configuration guidance and no account-specific outcome. [Raw lines 58–89.](../../raw/stripe-connect-risk-management-2026-11-07.md#L58-L89)

## Related Pages

- [[source-stripe-connect-interactive-platform-guide#Charge type and risk|Interactive platform guide for charge type and risk]]
- [[source-stripe-connect-interactive-platform-guide#Dashboard and versioned preview|Dashboard and versioned preview choices]]
- [[source-stripe-connect-account-balances#Loss responsibility and external debit|Account balances and external debits]]
- [[source-stripe-connect-risk-management-managed-risk#November 2026 Connect Managed Risk|Separate Managed Risk product guide]]

## Raw Sources

- [[raw/stripe-connect-risk-management-2026-11-07|November 7, 2026 risk and liability management with Connect capture]]
