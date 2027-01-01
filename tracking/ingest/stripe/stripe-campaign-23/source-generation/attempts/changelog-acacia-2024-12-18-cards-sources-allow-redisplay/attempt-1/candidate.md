---
title: "Stripe API: Card Object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/cards/object"
raw_files:
  - "stripe-changelog-acacia-2024-12-18-cards-sources-allow-redisplay-2026-11-07.md"
  - "stripe-changelog-2018-01-23-connect-platforms-identify-reused-cards-bank-accounts-2026-11-07.md"
  - "stripe-api-external-account-cards-delete-2026-11-07.md"
  - "stripe-api-external-account-cards-update-2026-11-07.md"
  - "stripe-api-cards-object-2026-11-07.md"
tags: [stripe, cards, legacy, connect, payouts]
---

## Overview

The November 7, 2026 [[stripe]] API reference describes the `card` object and illustrates a Card attached to a Customer. The `customer` field is omitted for Account- or Recipient-owned cards (raw lines 9–36 and 100–101). See [[source-stripe-legacy-apis|Stripe Legacy APIs]] for legacy Cards migration.

- [[raw/stripe-changelog-2014-06-13-renames-type-field-cards-brand-2026-11-07]] — 2014-06-13 historical Stripe API change. Renames the type field on cards to brand.

- [[raw/stripe-changelog-2014-12-22-cards-use-unchecked-unavailable-address-cvc-checks-2026-11-07]] — 2014-12-22 historical Stripe API note. Cards now use both the unchecked and unavailable values to describe address and CVC checks by issuing banks.

- [[source-stripe-disputes-verification#CVC Check]] — Separate November card-verification guidance for issuer CVC checks.

## External-account cards

- The `account` and `currency` fields are available for Account-owned cards returned as External Accounts where `controller.is_controller=true`. `default_for_currency` is available for Accounts where `controller.requirement_collection=application`, including Custom Accounts (raw lines 46–47, 97–98 and 106–107).
- The reference directs callers creating a payout to choose its `method` from the card's `available_payout_methods`. External-account card status can be `new` or `errored`. A failed payout sets the status to `errored` and stops scheduled payouts until account details are updated (raw lines 85–89 and 147–148). See [[stripe-payouts#Supported Bank Account Types|Stripe Payouts]] for destination context.

### Delete an external-account card

The [November 7, 2026 Delete a card reference](https://docs.stripe.com/api/external_account_cards/delete) documents `DELETE /v1/accounts/{account_id}/external_accounts/{id}` for a connected account with `controller.requirement_collection=application`, including Custom accounts. Both the connected Account ID and the external card ID are required (delete raw lines 5–7, 16–22 and 34–38).

When the card has `default_for_currency=true`, deletion is blocked if its currency matches the connected account's `default_currency` or if another external card or bank account has that currency. Stripe directs callers to designate another external account in the same currency as default before deleting the protected card (delete raw lines 9–14). See the separate [[source-stripe-api-accounts-update#Payout destinations and validation|Account update reference]] for Account-level replacement.

The operation returns the deleted Card object. The request uses a secret-key placeholder and example `Stripe-Version: 2026-10-28.endive`. The response illustrates `deleted: true`; it provides no payout-continuity evidence or specific error code (delete raw lines 18–32 and 40–42).

### Update an external-account card

The [November 7, 2026 Update a card reference](https://docs.stripe.com/api/external_account_cards/update) shows `POST /v1/accounts/{account_id}/external_accounts/{id}` for editing an existing external card. It requires the Account and card IDs and documents updating address, expiration, cardholder name and metadata without re-entering full card details. Setting `default_for_currency=true` makes the card the default external account for its currency (update raw lines 5–16 and 51–86).

The example sets metadata with `Stripe-Version: 2026-10-28.endive` and returns a Card object. The update capture does not specify whether setting a new default deletes the previous one, whether the controller limits from other operations apply, or what happens to scheduled payouts (update raw lines 11–49 and 88–90). See the separate [[source-stripe-api-accounts-update#Payout destinations and validation|Account update route]] for Account-level attachment.

## Fingerprint and saved checkout display

The fingerprint identifies a card number. Tokenized wallets may supply the tokenized number. Since May 1, 2021, India Connect can have separate India and rest-of-world fingerprints for the same card (raw lines 118–121). The `allow_redisplay` field concerns showing a saved method in Checkout or Elements and defaults to `unspecified` (raw lines 73–83). See [[stripe-payment-methods|Stripe Payment Methods]].

### December 2024 Acacia Card and Source redisplay controls

The `2024-12-18.acacia` changelog describes `allow_redisplay` support for Cards and Sources through PaymentMethod Update. It says Checkout and Elements use the field when deciding whether to show the method as saved. The REST table lists `allow_redisplay` on Card and Source. Its Card link goes to the Issuing Card object, while the prose links the legacy Cards API and PaymentMethod Update. This mismatch leaves the scope of the Card link unresolved (changelog raw lines 5–21, 65–72).

See [[source-stripe-legacy-apis#Sources API Concepts|legacy Sources]] and [[stripe-saved-payment-methods#Displaying Saved PMs|saved payment method display]] for their separate scopes. The release does not give an Issuing or External Account Card update contract, accepted legacy ID types, or a guarantee that the method renders (changelog raw lines 9–21).

## January 2018 Connect fingerprint scope

The [January 23, 2018 change note](https://docs.stripe.com/changelog/2018-01-23/connect-platforms-identify-reused-cards-bank-accounts), captured November 7, 2026, describes Card and Bank Account fingerprints in a Connect platform's view. For a card or bank account created on behalf of a connected account, the platform sees a fingerprint consistent across its connected accounts. The note says the change leaves accounts that are outside the Connect platform role unaffected (raw lines 9–13). The historical REST upgrade section uses `Stripe-Version: 2018-01-23` (raw line 21).

The November Card reference separately documents wallet tokenization and the May 1, 2021 India Connect boundary described above (Card raw lines 118–121). The November [[source-stripe-api-customer-bank-accounts-object|Bank Account object reference]] describes its nullable fingerprint as identifying that bank account (Bank Account raw lines 69–70). The May 2026 [[source-stripe-terminal-save-payment-details#Key Takeaways|Terminal guide]] separately describes uniform fingerprints across connected accounts for Connect platforms viewing `card_present` and `card` PaymentMethods from API version `2018-01-23` (Terminal raw lines 73–77). See [[stripe-terminal-save-payment-details#Card Fingerprints|Terminal Card Fingerprints]] for that scope and [[source-stripe-api-changelog#Historical release references|Stripe API Changelog archive]] for release navigation.

- [[source-stripe-api-payment-methods-object#August 2023 platform-scoped bank PaymentMethod fingerprints]] — 2023-08-16 reference. August 2023 platform-viewer fingerprint scope for five bank PaymentMethods.

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-12-18-cards-sources-allow-redisplay-2026-11-07|Card and Source redisplay controls, 2024-12-18.acacia]]
- [[raw/stripe-changelog-2018-01-23-connect-platforms-identify-reused-cards-bank-accounts-2026-11-07|January 23, 2018 Connect Card and Bank Account fingerprint change note, captured November 7, 2026]]
- [[raw/stripe-api-external-account-cards-delete-2026-11-07|Delete a connected account card, captured 2026-11-07]]
- [[raw/stripe-api-external-account-cards-update-2026-11-07|Update a connected account card, captured 2026-11-07]]
- [[raw/stripe-api-cards-object-2026-11-07|Card object reference, 2026-11-07]]
