---
title: "November 2026 Accounts v2 connected account configuration"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/accounts-v2/connected-account-configuration"
raw_files:
  - "stripe-connect-accounts-v2-connected-account-configuration-2026-11-07.md"
tags: [stripe, connect, accounts-v2, kyc, fees]
---

## November 2026 Accounts v2 connected account configuration

The November 7, 2026 Connect guide configures fees, losses, Dashboard access and KYC for connected Accounts v2. It says to define `defaults.responsibilities` when adding Merchant configuration and says those values cannot be updated afterward (raw lines 9–28).

### Fees and losses

For direct charges, `fees_collector=application` means the platform collects application fees and Stripe collects processing fees from the platform. `fees_collector=stripe` means Stripe collects payment fees directly from the connected account. Stripe collects fees from the platform for destination or separate charges. `losses_collector=application` assigns the connected-account negative balance and risk to the platform. `losses_collector=stripe` assigns the connected-account deficit to Stripe while the platform remains liable for its own account. Application loss collection requires application fee collection. Setting both to `application` is a recommendation for destination charges (lines 19–31).

If using application fees to monetize direct charges, set the amount to the platform fee alone for `fees_collector=stripe`, with Stripe deducting its own fee separately. For `fees_collector=application`, include both the platform and Stripe processing fees. The dated guide cautions that a mismatch between the fee calculation and pricing model or fee collector can overcharge or undercharge the connected account (lines 33–47). Its pricing caution does not establish a way to mutate existing responsibilities.

### Dashboard and KYC

Set `dashboard` when its existing value is null and the integration adds Merchant or requests Recipient `stripe_transfers`. Choose `express`, `full`, or `none`. Connect embedded components are possible with any setting. Use the [[source-stripe-api-v2-core-accounts-create#Platform and token conditions|Create endpoint conditions]] and its separately dated [[source-stripe-api-v2-core-accounts-create#June 2026 preview Express Accounts v2 pricing and loss responsibility|Express preview note]] for exact Express combinations (lines 49–59).

The platform collects KYC requirements only when `losses_collector=application` and `dashboard=none`. Read the derived `defaults.responsibilities.requirements_collector` for the actual assignment. It is calculated by Stripe and cannot be set directly (lines 61–76).

| Accounts v1 controller property | Accounts v2 counterpart |
| --- | --- |
| `controller.fees.payer` | `defaults.responsibilities.fees_collector` |
| `controller.losses.payments` | `defaults.responsibilities.losses_collector` |
| `controller.requirement_collection` | `defaults.responsibilities.requirements_collector` |
| `controller.stripe_dashboard.type` | `dashboard` |

This is the guide's correspondence (lines 67–76), with no specific v2 API request version or complete configuration matrix supplied.

## Related Pages

- [[stripe]] and [[stripe-accounts-v2#Accounts and configurations]] — provider and configuration model.
- [[stripe-accounts-v2#Requirements and events]] — KYC requirement routing.
- [[source-stripe-api-v2-core-accounts-create#Related Pages]] — Create API and related operation authorities.

## Raw Sources

- [[raw/stripe-connect-accounts-v2-connected-account-configuration-2026-11-07|Accounts v2 connected account configuration, 2026-11-07]]
