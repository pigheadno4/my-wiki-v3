<!-- Source URL: https://docs.stripe.com/localization -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Localization

Learn how to provide translations for Stripe APIs that support localization.

You can display information to users in their preferred language by providing localized content for supported APIs.

1. Stripe provides the translatable fields for an API Group in *XLIFF 2.0 format* (XLIFF (XML Localization Interchange File Format) is a standardized format used to store and transfer localizable content between different translation and localization systems).
2. You download and translate the content for your target languages.
3. Your application serves the translated content to users according to their location.

## Localizable API format

Endpoints that support localization expose a format within the API specifically to allow self-localized strings:

```json
{
 "localization_key": "payout_methods.bank_account.account_number",
 "content": "Account Number"
}
```

This format consists of two keys:

- **localization\_key**: identifies a language specific piece of content that integrators can use in their own localization back end to display the corresponding translation.
- **content**: is the translated copy that corresponds to the key.

## Supported APIs

The [PayoutMethodsBankAccountSpec](https://docs.stripe.com/api/v2/money-management/payout-methods-bank-account-spec.md?api-version=2025-04-30.preview) endpoint allows you to localize form labels when onboarding users’ bank accounts.

## Download the XLIFF file

Stripe provides a list of translatable fields in *XLIFF 2.0 format* (XLIFF (XML Localization Interchange File Format) is a standardized format used to store and transfer localizable content between different translation and localization systems). Each field contains a stable identifier key (unit id in the XLIFF file), an English translation, as well as a contextual description.

The following example shows a translatable field in the XLIFF file:

```xml
<unit id="payout.methods_bank.account_account.number">
  <notes>
    <note id="n1">Form field label for bank account number.</note>
  </notes>
  <segment id="s1">
    <source>Account Number</source>
  </segment>
</unit>
```

Integrate the following file into your localization pipeline so translators can accurately translate the content based on the context provided in the description.

**Money management localization file:** [stripe_api_localizations-money_movement.xlf](https://docs.stripecdn.com/a5c1f9ef04530fda8d4a3c0b1e2464d9f609214558d4b7b76c7739d3326308ca.xlf)

Translate every field provided in the file for all countries your business serves or plans to serve to avoid a Mixed Language Experience (MLX). An MLX is when users see only a subset of fields in their preferred language. This might happen if you translate only a subset of fields for a given country, but Stripe requires your users to submit their information for all fields. Seeing only a few fields in their preferred language and the other fields in US English (the Stripe default language and locale) can confuse users and degrade their trust in your business.

## Changes to Localizable APIs

Stripe protects your localized APIs from introducing an MLX. If we add new fields to a localized API during a minor release, we require you to resubmit the current translation file version you support for the API. We don’t return the new fields in the API response until you provide an updated translation file version.
