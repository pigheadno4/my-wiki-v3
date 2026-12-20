---
title: "November 2026 Stripe Global Payouts to Link"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/send-money/link"
raw_files:
  - "stripe-global-payouts-send-money-link-2026-11-07.md"
tags: [stripe, global-payouts, stablecoins, link]
---

## November 2026 Stripe Global Payouts to Link

The November 7, 2026 guide describes an early-access route for select businesses and countries to send USD payouts that recipients receive as USD stablecoins in their Link accounts. For live requests the guide calls for a restricted API key with the required permissions. The illustrated Accounts, Connection Sessions, Payout Methods and PayoutIntent requests use `Stripe-Version: 2026-10-28.preview` (raw lines 5–31, 37–41, 78–82, 128–132 and 139–143).

### Recipient setup and Link permission

1. Create or retrieve a recipient-configured v2 Account for the end user and request `configuration.recipient.capabilities.link` (raw lines 33–71).
2. Create a v2 Connection Session for that recipient Account, with `link` in `allowed_connection_types` and `payout_methods` in `requested_access`. Pass the session's `client_secret` to `stripe.initLinkConnection()` in the front end to launch the hosted Link onboarding webview (raw lines 74–102).
3. The example stops on error and proceeds only if the session returns a connection whose `granted_access` includes `payout_methods`. Closing the webview can leave the setup incomplete. The hosted flow lets recipients create or connect a Link account. New users provide their name, date of birth and residential address (raw lines 104–120).
4. Stripe automatically creates a payout method with `type: link` after onboarding completes. Retrieve the method server-side through the v2 Payout Methods API with the recipient's Account ID in the `Stripe-Context` header (raw lines 122–133).

### Submit and manage the payout

Set `to.payout_method` to the Link payout method ID when creating a PayoutIntent and omit `to.currency` and `to.payout_method_options`. The PayoutIntent example identifies the sender's financial account and the recipient, with both funding and amount currencies set to USD. The guide points to the usual PayoutIntent handling for states such as `requires_action`. It separately permits an OutboundPayment using the same Link method ID as `to.payout_method` (raw lines 135–162).

The guide's instant-receipt statement applies to funds credited and held as USD stablecoins inside Link. Recipients can subsequently withdraw to a local bank account or a crypto wallet. This capture leaves the full preview eligibility list, token or network, and external withdrawal timing open (raw lines 7–29 and 164–166).

## Related Pages

- [[stripe]] and the [[stripe-index#Money Management Outbound Payments API (v2)|Money Management v2 Outbound Payments index]]
- [[source-stripe-api-v2-money-management-outbound-payments-create#Required request objects and destination defaults|Outbound Payment Create request reference]]
- [[source-stripe-connect-stablecoin-payouts#Connected-account transfer and wallet payout|Connect stablecoin wallet payout flow]]

## Raw Sources

- [[raw/stripe-global-payouts-send-money-link-2026-11-07|November 2026 Global Payouts to Link capture]]
