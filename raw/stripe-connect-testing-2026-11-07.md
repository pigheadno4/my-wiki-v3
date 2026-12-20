<!-- Source URL: https://docs.stripe.com/connect/testing -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Testing Stripe Connect

Before going live, test your Connect integration for account creation, identity verification, and payouts.

Use testing to make sure your *Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) integration handles different flows correctly. You can use [Sandboxes](https://docs.stripe.com/sandboxes.md) to simulate live mode while taking advantage of Stripe-provided special tokens to use in your tests. See the [payments testing guide](https://docs.stripe.com/testing.md) for more information on testing charges, disputes, and so on.

> #### Testing capabilities
> 
> Sandboxes might not enforce some capabilities. In certain cases, they can allow an account to perform capability-dependent actions even when the associated capability’s `status` isn’t `active`.

## Create test accounts 

You can create multiple test accounts with different [account types](https://docs.stripe.com/connect/accounts.md) or [controller properties](https://docs.stripe.com/connect/migrate-to-controller-properties.md) that you want to test.

You can create test accounts using the [Accounts API](https://docs.stripe.com/api/accounts/create.md) or in the [Stripe Dashboard](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md#creating-accounts).

Use `000-000` as the SMS code when prompted for test accounts.

## Test the OAuth flow 

You can test your OAuth integration with connected accounts that use a Stripe-hosted Dashboard using your test `client_id`.

Your test `client_id` is `ca_FkyHCg7X8mlvCUdMDao4mMxagUfhIwXb`. You can find this in your [Connect OAuth settings](https://dashboard.stripe.com/settings/connect/onboarding-options/oauth).

Your test `client_id` allows you to:

- Set your `redirect_uri` to a non-HTTPS URL
- Set your `redirect_uri` to **localhost**
- Force-skip the account form instead of having to fill out an entire account application (Stripe Dashboard accounts only)
- Get test access tokens for connected accounts

To test the [OAuth](https://docs.stripe.com/connect/oauth-standard-accounts.md) flow, create a new account after clicking the OAuth link. You can also test connecting an existing Stripe account only if the email is different from your platform account.

## Identity verification 

Verification is a crucial component for onboarding accounts. Use our dedicated [guide to testing verification](https://docs.stripe.com/connect/testing-verification.md).

After creating a test connected account, you can use tokens to test different verification statuses to make sure you’re handling different requirements and account states. You can use the following tokens to test verification with test accounts.

### Test dates of birth 

Use these dates of birth (DOB) for the [individual.dob](https://docs.stripe.com/api/accounts/create.md#create_account-individual-dob) attribute on the `Account` object to trigger certain verification conditions.

| DOB | Type |
| --- | --- |
| `1901-01-01` | Successful date of birth match. Any other DOB results in a no-match. |
| `1902-01-01` | Successful, immediate date of birth match. The verification result is returned directly in the response, not as part of a *webhook* (A webhook is a real-time push notification sent to your application as a JSON payload through HTTPS requests) event. |
| `1900-01-01` | This DOB triggers an Office of Foreign Assets Control (OFAC) alert. |

### Test addresses 

Use these addresses for [individual.address.line1](https://docs.stripe.com/api/accounts/create.md#create_account-individual-address-line1) on the `Account` object to trigger certain verification conditions. You must pass in legitimate values for the `city`, `state`, and `postal_code` arguments.

| Token | Type |
| --- | --- |
| `address_full_match`​ | Successful address match. |
| `address_no_match` | Unsuccessful address match likely to trigger requirements in `currently_due`. |
| `address_line1_no_match` | Unsuccessful address match likely to trigger requirements in `currently_due` |
| `address_zip_no_match` | Unsuccessful address match likely to trigger requirements in `currently_due`. |
| `address_line1_zip_no_match` | Unsuccessful address match likely to trigger requirements in `currently_due`. |

### Test personal ID numbers

Use these personal ID numbers for the [individual.id_number](https://docs.stripe.com/api/accounts/create.md#create_account-individual-id_number) attribute on the `Account` object to trigger certain verification conditions.

| Number | Type |
| --- | --- |
| `000000000` | Successful ID number match. **0000** also works for SSN last 4 verification. |
| `111111111` | Unsuccessful ID number match (identity mismatch) likely to trigger requirements in `currently_due`. |
| `111111113` | Unsuccessful ID number match (inactive ID number) likely to trigger requirements in `currently_due`. |
| `222222222` | Successful, immediate ID number match. The verification result is returned directly in the response, not as part of a *webhook* (A webhook is a real-time push notification sent to your application as a JSON payload through HTTPS requests) event. |

### Test government-issued ID documents 

For testing, use test images or file tokens instead of uploading your own test IDs. For details, refer to [Uploading a file](https://docs.stripe.com/connect/handling-api-verification.md#upload-a-file).

### Test document images

You can use a [verified image](https://d37ugbyn3rpeym.cloudfront.net/docs/identity/success.png) that causes the ID number to match successfully. You can use an [unverified image](https://d37ugbyn3rpeym.cloudfront.net/docs/identity/failed.png) that causes a mismatch on the ID number, leading to `currently_due` requirements.

> Test images take precedence over test ID numbers. If you upload a verified image, the ID number matching succeeds, even if you also provide an unsuccessful test ID value. Similarly, an unverified image automatically fails ID matching regardless of the value of other test artifacts.

### Test file tokens 

Use these file tokens to trigger certain identity verification conditions. Document tokens simulate the review process in production, so fields might appear in `pending_verification` before the result is applied.

| Token | Type |
| --- | --- |
| `file_identity_document_success` | Uses the verified image and marks that document requirement as satisfied. |
| `file_identity_document_failure` | Uses the unverified image and marks that document requirement as not satisfied. |

### Test relationship document tokens 

Use these file tokens to trigger certain relationship document verification conditions. Document tokens simulate the review process in production, so fields might appear in `pending_verification` before the result is applied.

| Token | Type |
| --- | --- |
| `file_relationship_document_success` | Uses the verified document and marks the relationship document requirement as satisfied. |
| `file_relationship_document_invalid` | Uses an invalid document and marks the relationship document requirement as not satisfied. |
| `file_relationship_document_mismatch` | Marks the relationship document requirement as not satisfied due to a name mismatch. |
| `file_relationship_document_invalid_signer` | Marks the relationship document requirement as not satisfied due to an invalid signer. |

### Test with high-risk accounts 

For testing scenarios that apply only to high-risk accounts, force the business risk rating to high by appending `_high_risk` to the [company.name](https://docs.stripe.com/api/accounts/create.md#create_account-company-name).

## Business information verification

### Business address validation 

In some countries, the business address associated with your connected account must be validated before charges, *payouts* (A payout is the transfer of funds to an external account, usually a bank account, in the form of a deposit), or both can be enabled on the connected account.

### Test business addresses 

Use these addresses for [company.address.line1](https://docs.stripe.com/api/accounts/create.md#create_account-company-address-line1) to trigger certain validation conditions. You must pass in legitimate values for the `city`, `state`, and `postal_code` arguments.

Make sure you start with an address token that has the least permissive validation condition you want to test for. This is because you can’t use an address token that has a more restrictive validation condition than the previous token used. For example, if you provided `address_full_match` to have both charges and payouts enabled, you can’t disable payouts or charges afterward by changing the token to an invalid one. You can work around this by creating a new account with the relevant token.

| Token | Type |
| --- | --- |
| `address_full_match`​ | Both charges and payouts are enabled on the account. |
| `address_no_match`​ | Only charges are enabled on the account. Since validation failed on the `line1` attribute, it becomes listed again in the [requirements](https://docs.stripe.com/api/accounts/object.md#account_object-requirements) hash. |
| `address_line1_no_match` | Neither charges nor payouts are enabled on the account. Since validation failed, the address attributes become listed again in the [requirements](https://docs.stripe.com/api/accounts/object.md#account_object-requirements) hash. |
| `address_zip_no_match` | Only charges are enabled on the account. Since validation failed on the `postal_code` attribute, it becomes listed again in the [requirements](https://docs.stripe.com/api/accounts/object.md#account_object-requirements) hash. |
| `address_line1_zip_no_match` | Neither charges nor payouts are enabled on the account. Since validation failed, the address attributes become listed again in the [requirements](https://docs.stripe.com/api/accounts/object.md#account_object-requirements) hash. |

### Test business tax IDs

Use these business tax ID numbers for [company.tax_id](https://docs.stripe.com/api/accounts/create.md#create_account-company-tax_id) to trigger certain verification conditions. The test behavior might change depending on the Connected Account countries and the regulations in those countries. Depending on the country’s regulation, a valid tax document can mark tax ID verified in these countries.

| Number | Type |
| --- | --- |
| `000000000` | Successful business ID number match. |
| `000000001` | Successful business ID number match as a non-profit. |
| `000000004` | Unsuccessful business ID number match (inactive business status). |
| `111111111` | Unsuccessful business ID number match (identity mismatch). |
| `111111112` | Unsuccessful business ID number match (tax ID not issued). |
| `222222222` | Successful, immediate business ID number match. The verification result is returned directly in the response, not as part of a *webhook* (A webhook is a real-time push notification sent to your application as a JSON payload through HTTPS requests) event. |
| `222221000` | Company not found in registry. |
| `222221001` | Owners not found in registry. |
| `222221002` | Directors not found in registry. |
| `222221003` | Missing owners on account compared to registry for legal entity types subject to owner verification. |
| `222221004` | Missing directors on account compared to registry. |
| `222221005` | Pending response from registry. |

### Test directorship verification

Stripe performs directorship verification by comparing the list of directors on the `Account` object against a list retrieved from local registries. If the country requires it, you can trigger verification for an `Account` object by using these tokens for the [first_name](https://docs.stripe.com/api/persons/object.md#person_object-first_name) attribute on the associated `Person` and setting the [relationship.director](https://docs.stripe.com/api/persons/object.md#person_object-relationship-director) attribute on the `Person` to true.

| Token | Type |
| --- | --- |
| `mismatch_director` | Unsuccessful match due to a mismatched name. This can trigger a `verification_directors_mismatch` verification error. |
| `missing_director` | Unsuccessful match due to directors missing on the account. This can trigger a `verification_missing_directors` verification error. |
| `extraneous_director` | Unsuccessful match due to too many directors on the account. This can trigger a `verification_extraneous_directors` verification error. |

The verification errors can trigger if multiple directors on the `Account` object use these magic tokens.

### Test ownership verification 

Stripe performs ownership verification by comparing the list of owners on the `Account` object against a list retrieved from local registries. If the country requires it, you can trigger verification for an `Account` object by using these tokens for the [first_name](https://docs.stripe.com/api/persons/object.md#person_object-first_name) attribute on the associated `Person` and setting the [relationship.owner](https://docs.stripe.com/api/persons/object.md#person_object-relationship-owner) attribute on the `Person` to true.

| Token | Type |
| --- | --- |
| `mismatch_owner` | Unsuccessful match due to a mismatched name. This can trigger a `verification_missing_owners` verification error. |
| `extraneous_owner` | Unsuccessful match due to too many owners on the account. This can trigger a `verification_missing_owners` verification error. |

The verification errors can trigger if multiple owners on the `Account` object use these magic tokens.

### Test company name verification

Trigger company name verification for an `Account` object by using this token for the [company.name](https://docs.stripe.com/api/accounts/object.md#account_object-company-name) attribute.

| Token | Type |
| --- | --- |
| `mismatch_business_name` | Unsuccessful business name match (name mismatch). |
| `disallowed_name` | Unsuccessful match due to a generic or well-known business name. |
| `match_name_relationships` | Successful match of the business name and its relationships(if provided). |
| `match_name_only` | Unsuccessful match due to a business name discrepancy. |

### Test statement descriptor verification

Trigger statement descriptor verification for an `Account` object by using this token for the [settings.payments.statement_descriptor](https://docs.stripe.com/api/accounts/object.md#account_object-settings-payments-statement_descriptor) attribute.

| Token | Type |
| --- | --- |
| `mismatch` | Trigger an `invalid_statement_descriptor_business_mismatch` verification error. |
| `disallowed` | Trigger an `invalid_statement_descriptor_denylisted` verification error. |

Trigger statement descriptor prefix verification for an `Account` object by using this token for the [settings.card_payments.statement_descriptor_prefix](https://docs.stripe.com/api/accounts/object.md#account_object-settings-card_payments-statement_descriptor_prefix) attribute.

| Token | Type |
| --- | --- |
| `mismatch` | Trigger an `invalid_statement_descriptor_prefix_mismatch` verification error. |
| `disallowed` | Trigger an `invalid_statement_descriptor_prefix_denylisted` verification error. |

### Test business URL verification

Trigger URL verification for an `Account` object by using this token for the [business_profile.url](https://docs.stripe.com/api/accounts/object.md#account_object-business_profile-url) attribute.

| Token | Type |
| --- | --- |
| `https://disallowed.stripe.com` | Trigger an `invalid_url_denylisted` verification error. |
| `https://geoblocked.stripe.com` | Trigger an `invalid_url_website_inaccessible_geoblocked` verification error. |
| `https://problem.stripe.com` | Trigger an `invalid_url_website_other` verification error. |
| `https://missing.stripe.com` | Trigger an `invalid_url_website_incomplete` verification error. |
| `https://mismatch.stripe.com` | Trigger an `invalid_url_website_business_information_mismatch` verification error. |
| `https://passwordprotected.stripe.com` | Trigger an `invalid_url_website_inaccessible_password_protected` verification error. |
| `https://accessible.stripe.com` | Trigger a successful validation of the URL. |
| `https://underconstruction.stripe.com` | Trigger an `invalid_url_website_incomplete_under_construction` verification error. |
| `https://inaccessible.stripe.com` | Trigger an `invalid_url_website_inaccessible` verification error. |

### Test capability disabled reasons

Trigger assignment of a specific [requirements.disabled_reason](https://docs.stripe.com/api/capabilities/object.md#capability_object-requirements-disabled_reason) to all of an `Account` object’s inactive `Capability` objects by using this token for the account’s [business_profile.url](https://docs.stripe.com/api/accounts/object.md#account_object-business_profile-url) attribute.

| Token | Type |
| --- | --- |
| `https://inactivity.stripe.com` | Set an account as inactive and pause all verifications for it. Set the disabled reason for any inactive capabilities to `paused.inactivity` (`rejected.other` for API versions prior to `2024-06-20`). |

### Test Doing Business As (DBA) verification

Trigger DBA verification for an `Account` object by using this token for the [business_profile.name](https://docs.stripe.com/api/accounts/object.md#account_object-business_profile-name) attribute.

| Token | Type |
| --- | --- |
| `disallowed_dba` | Trigger an `invalid_business_profile_name_denylisted` verification error. |
| `invalid_dba` | Trigger an `invalid_business_profile_name` verification error. |

### Test product description verification

Trigger product description verification for an `Account` object by using this token for the [business_profile.product_description](https://docs.stripe.com/api/accounts/object.md#account_object-business_profile-product_description) attribute.

| Token | Type |
| --- | --- |
| `require_url` | Trigger an `invalid_url_web_presence_detected` verification error. |

### Test phone number validation

Clear phone number validation for an `Account` object by using this token for the following attributes:

- [business_profile.support_phone](https://docs.stripe.com/api/accounts/object.md#account_object-business_profile-support_phone)
- [company.phone](https://docs.stripe.com/api/accounts/object.md#account_object-company-phone)
- [individual.phone](https://docs.stripe.com/api/accounts/object.md#account_object-individual-phone)

Clear phone number validation for a `Person` object by using this token for the [phone](https://docs.stripe.com/api/persons/object.md#person_object-phone) attribute.

| Token | Type |
| --- | --- |
| `0000000000` | Successful validation |

## Trigger or advance verification

### Trigger cards

Use these card numbers to trigger various conditions when you’re testing both requirements and tiered verification. For the trigger actions to work, you must use these cards with a Connect charge by setting [on_behalf_of](https://docs.stripe.com/connect/separate-charges-and-transfers.md#settlement-merchant) or creating a [direct charge on the connected account](https://docs.stripe.com/connect/direct-charges.md). The connected account must have an [eventually_due requirement](https://docs.stripe.com/connect/testing-verification.md#testing-thresholds).

| Number | Token | Type |
| --- | --- | --- |
| 4000000000004202 | `tok_visa_triggerNextRequirements` | Changes the next set of eventually due requirements to currently due. |
| 4000000000004210 | `tok_visa_triggerChargeBlock` | Triggers a charge block. |
| 4000000000004236 | `tok_visa_triggerPayoutBlock` | Triggers a payout block. |

#### Trigger next requirements

Live mode can require additional verification information when a connected account processes a certain amount of volume. This card sets any additional verification information to be required immediately. If no additional information is required, nothing appears.

#### Trigger a charge or payout block

If required information isn’t provided by the deadline, Stripe disables the connected account’s charges or payouts. These cards disable the connected account and move any currently due requirements to overdue. These cards have no effect until an account provides the initial information that’s required to enable charges and payouts.

### Trigger bank account ownership verification

Connected accounts in the United States and India are subject to [Bank account ownership verification](https://support.stripe.com/questions/bank-account-ownership-verification). You can complete this verification by uploading supporting documents with the Connect Dashboard or with the API through the [documents[bank_account_ownership_verification]](https://docs.stripe.com/api/accounts/update.md#update_account-documents-bank_account_ownership_verification-files) hash.

While you’re testing, you can simulate the US bank account ownership verification process. Use the following test bank account numbers to trigger the verification process. One number presumes successful verification and the other prompts you to upload test images or file tokens to complete the verification process. These test accounts are only available for US accounts.

| Routing | Account | Type |
| --- | --- | --- |
| `110000000` | `000999999991` | Triggers and completes the bank account ownership verification process after a short delay |
| `110000000` | `000999999992` | Triggers the bank account ownership verification process after a short delay and requests for document upload |

## Add funds to Stripe balance 

To test [adding funds](https://docs.stripe.com/connect/top-ups.md) to your Stripe balance from a bank account in the Dashboard, [create a sandbox](https://docs.stripe.com/sandboxes/dashboard/manage.md#create-a-sandbox) and select the desired test bank account in the dropdown menu within the **Add to balance** dialog. You can simulate success or failure due to insufficient funds.

To test adding funds in the API, use the following test bank tokens as the source while you’re testing. Each token simulates a specific kind of event.

| Token | Type |
| --- | --- |
| `btok_us_verified` | Successful |
| `btok_us_verified_noAccount` | Unsuccessful with a `no_account` code |
| `btok_us_verified_accountClosed` | Unsuccessful with an `account_closed` code |
| `btok_us_verified_insufficientFunds` | Unsuccessful with an `insufficient_funds` code |
| `btok_us_verified_debitNotAuthorized` | Unsuccessful with a `debit_not_authorized` code |
| `btok_us_verified_invalidCurrency` | Unsuccessful with an `invalid_currency` code |

## Payouts 

Use the following test bank and debit card numbers to trigger certain events when testing [payouts](https://docs.stripe.com/connect/manage-connected-account-payouts.md). You can only use these values while testing with test API keys.

Test payouts simulate a live payout but aren’t processed with the bank. Test accounts with Stripe Dashboard access always have payouts enabled, as long as valid external bank information and other relevant conditions are met, and never requires real identity verification.

> You can’t use test bank and debit card numbers in the Stripe Dashboard on a live mode connected account. If you’ve entered your bank account information on a live mode account, you can still use a sandbox, and test payouts will simulate a live payout without processing actual money.

### Bank numbers 

Use these test bank account numbers to test payouts. You can only use them with test API keys.

#### United Arab Emirates

| IBAN | Type |
| --- | --- |
| `AE070331234567890123456` | Payout succeeds. |
| `AE62370400440532013001` | Payout fails with a no_account code. |
| `AE89370400440532013002` | Payout fails with a account_closed code. |
| `AE89370400440532013003` | Payout fails with a insufficient_funds code. |
| `AE89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AE89370400440532013005` | Payout fails with a invalid_currency code. |

#### Antigua & Barbuda

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAAGAGXYZ` | `000123456789` | Payout succeeds. |
| `AAAAAGAGXYZ` | `001111111116` | Payout fails with a no_account code. |
| `AAAAAGAGXYZ` | `001111111113` | Payout fails with a account_closed code. |
| `AAAAAGAGXYZ` | `002222222227` | Payout fails with a insufficient_funds code. |
| `AAAAAGAGXYZ` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAAAGAGXYZ` | `004444444440` | Payout fails with a invalid_currency code. |

#### Albania

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAALTXXXX` | `AL35202111090000000001234567` | Payout succeeds. |
| `AAAAALTXXXX` | `AL00000062370400440532013001` | Payout fails with a no_account code. |
| `AAAAALTXXXX` | `AL00000089370400440532013002` | Payout fails with a account_closed code. |
| `AAAAALTXXXX` | `AL00000089370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAALTXXXX` | `AL00000089370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAALTXXXX` | `AL00000089370400440532013005` | Payout fails with a invalid_currency code. |

#### Armenia

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAAMNNXXX` | `00001234567` | Payout succeeds. |
| `AAAAAMNNXXX` | `11111111116` | Payout fails with a no_account code. |
| `AAAAAMNNXXX` | `11111111113` | Payout fails with a account_closed code. |
| `AAAAAMNNXXX` | `22222222227` | Payout fails with a insufficient_funds code. |
| `AAAAAMNNXXX` | `33333333335` | Payout fails with a debit_not_authorized code. |
| `AAAAAMNNXXX` | `44444444440` | Payout fails with a invalid_currency code. |

#### Angola

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAAOAOXXX` | `AO06004400006729503010102` | Payout succeeds. |
| `AAAAAOAOXXX` | `AO00062370400440532013001` | Payout fails with a no_account code. |
| `AAAAAOAOXXX` | `AO00089370400440532013002` | Payout fails with a account_closed code. |
| `AAAAAOAOXXX` | `AO00089370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAAOAOXXX` | `AO00089370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAAOAOXXX` | `AO00089370400440532013005` | Payout fails with a invalid_currency code. |

#### Argentina

| Account | Type |
| --- | --- |
| `0110000600000000000000` | Payout succeeds. |
| `0110000600000000000017` | Payout fails with a no_account code. |
| `0110000600000000000024` | Payout fails with a account_closed code. |
| `0110000600000000000031` | Payout fails with a insufficient_funds code. |
| `0110000600000000000048` | Payout fails with a debit_not_authorized code. |
| `0110000600000000000055` | Payout fails with a invalid_currency code. |

#### Austria

| IBAN | Type |
| --- | --- |
| `AT611904300234573201` | Payout succeeds. |
| `AT861904300235473202` | Payout fails with a no_account code. |
| `AT89370400440532013002` | Payout fails with a account_closed code. |
| `AT981904300002222227` | Payout fails with a insufficient_funds code. |
| `AT201904300000454545` | Payout fails with a debit_not_authorized code. |
| `AT89370400440532013005` | Payout fails with a invalid_currency code. |

#### Australia

| Routing | Account | Type |
| --- | --- | --- |
| `110000` | `000123456` | Payout succeeds. |
| `110000` | `111111116` | Payout fails with a no_account code. |
| `110000` | `111111113` | Payout fails with a account_closed code. |
| `110000` | `222222227` | Payout fails with a insufficient_funds code. |
| `110000` | `333333335` | Payout fails with a debit_not_authorized code. |
| `110000` | `444444440` | Payout fails with a invalid_currency code. |
| `110000` | `888888883` | Payout fails if method is instant. Bank account is not eligible for Instant Payouts. |

#### Azerbaijan

| Routing | IBAN | Type |
| --- | --- | --- |
| `123456-123456` | `AZ77ADJE12345678901234567890` | Payout succeeds. |
| `123456-123456` | `AZ00000062370400440532013001` | Payout fails with a no_account code. |
| `123456-123456` | `AZ00000089370400440532013002` | Payout fails with a account_closed code. |
| `123456-123456` | `AZ00000089370400440532013003` | Payout fails with a insufficient_funds code. |
| `123456-123456` | `AZ00000089370400440532013004` | Payout fails with a debit_not_authorized code. |
| `123456-123456` | `AZ00000089370400440532013005` | Payout fails with a invalid_currency code. |

#### Bosnia & Herzegovina

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAABABAXXX` | `BA095520001234567812` | Payout succeeds. |
| `AAAABABAXXX` | `BA370400440532013001` | Payout fails with a no_account code. |
| `AAAABABAXXX` | `BA370400440532013002` | Payout fails with a account_closed code. |
| `AAAABABAXXX` | `BA370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAABABAXXX` | `BA370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAABABAXXX` | `BA370400440532013005` | Payout fails with a invalid_currency code. |

#### Bangladesh

| Routing | Account | Type |
| --- | --- | --- |
| `110000000` | `0000123456789` | Payout succeeds. |
| `110000000` | `0000000011116` | Payout fails with a no_account code. |
| `110000000` | `0000000011113` | Payout fails with a account_closed code. |
| `110000000` | `0000000022227` | Payout fails with a insufficient_funds code. |
| `110000000` | `0000000033335` | Payout fails with a debit_not_authorized code. |
| `110000000` | `0000000044440` | Payout fails with a invalid_currency code. |

#### Belgium

| IBAN | Type |
| --- | --- |
| `BE62510007547061` | Payout succeeds. |
| `BE68539007547034` | Payout fails with a no_account code. |
| `BE89370400440532013002` | Payout fails with a account_closed code. |
| `BE90510002222227` | Payout fails with a insufficient_funds code. |
| `BE12510000454545` | Payout fails with a debit_not_authorized code. |
| `BE89370400440532013005` | Payout fails with a invalid_currency code. |

#### Bulgaria

| IBAN | Type |
| --- | --- |
| `BG80BNBG96611020345678` | Payout succeeds. |
| `BG62370400440532013001` | Payout fails with a no_account code. |
| `BG89370400440532013002` | Payout fails with a account_closed code. |
| `BG89370400440532013003` | Payout fails with a insufficient_funds code. |
| `BG89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `BG89370400440532013005` | Payout fails with a invalid_currency code. |

#### Bahrain

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAABHBMXYZ` | `BH29BMAG1299123456BH00` | Payout succeeds. |
| `AAAABHBMXYZ` | `BH62370400440532013001` | Payout fails with a no_account code. |
| `AAAABHBMXYZ` | `BH89370400440532013002` | Payout fails with a account_closed code. |
| `AAAABHBMXYZ` | `BH89370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAABHBMXYZ` | `BH89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAABHBMXYZ` | `BH89370400440532013005` | Payout fails with a invalid_currency code. |

#### Benin

| IBAN | Type |
| --- | --- |
| `BJ66BJ0610100100144390000769` | Payout succeeds. |
| `BJ62370400440532013001` | Payout fails with a no_account code. |
| `BJ89370400440532013002` | Payout fails with a account_closed code. |
| `BJ89370400440532013003` | Payout fails with a insufficient_funds code. |
| `BJ89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `BJ89370400440532013005` | Payout fails with a invalid_currency code. |

#### Brunei

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAABNBBXXX` | `0000123456789` | Payout succeeds. |
| `AAAABNBBXXX` | `0000000011116` | Payout fails with a no_account code. |
| `AAAABNBBXXX` | `0000000011113` | Payout fails with a account_closed code. |
| `AAAABNBBXXX` | `0000000022227` | Payout fails with a insufficient_funds code. |
| `AAAABNBBXXX` | `0000000033335` | Payout fails with a debit_not_authorized code. |
| `AAAABNBBXXX` | `0000000044440` | Payout fails with a invalid_currency code. |

#### Bolivia

| Account | Type |
| --- | --- |
| `000123456789` | Payout succeeds. |
| `001111111116` | Payout fails with a no_account code. |
| `001111111113` | Payout fails with a account_closed code. |
| `002222222227` | Payout fails with a insufficient_funds code. |
| `003333333335` | Payout fails with a debit_not_authorized code. |
| `004444444440` | Payout fails with a invalid_currency code. |

#### Brazil

| Routing | Account | Type |
| --- | --- | --- |
| `110-0000` | `0001234` | Payout succeeds. |
| `110-0000` | `1111116` | Payout fails with a no_account code. |
| `110-0000` | `1111113` | Payout fails with a account_closed code. |
| `110-0000` | `2222227` | Payout fails with a insufficient_funds code. |
| `110-0000` | `3333335` | Payout fails with a debit_not_authorized code. |
| `110-0000` | `4444440` | Payout fails with a invalid_currency code. |

#### Bahamas

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAABSNSXXX` | `0001234` | Payout succeeds. |
| `AAAABSNSXXX` | `1111116` | Payout fails with a no_account code. |
| `AAAABSNSXXX` | `1111113` | Payout fails with a account_closed code. |
| `AAAABSNSXXX` | `2222227` | Payout fails with a insufficient_funds code. |
| `AAAABSNSXXX` | `3333335` | Payout fails with a debit_not_authorized code. |
| `AAAABSNSXXX` | `4444440` | Payout fails with a invalid_currency code. |

#### Bhutan

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAABTBTXXX` | `0000123456789` | Payout succeeds. |
| `AAAABTBTXXX` | `0000000011116` | Payout fails with a no_account code. |
| `AAAABTBTXXX` | `0000000011113` | Payout fails with a account_closed code. |
| `AAAABTBTXXX` | `0000000022227` | Payout fails with a insufficient_funds code. |
| `AAAABTBTXXX` | `0000000033335` | Payout fails with a debit_not_authorized code. |
| `AAAABTBTXXX` | `0000000044440` | Payout fails with a invalid_currency code. |

#### Botswana

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAABWBWXXX` | `000123456789` | Payout succeeds. |
| `AAAABWBWXXX` | `001111111116` | Payout fails with a no_account code. |
| `AAAABWBWXXX` | `001111111113` | Payout fails with a account_closed code. |
| `AAAABWBWXXX` | `002222222227` | Payout fails with a insufficient_funds code. |
| `AAAABWBWXXX` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAABWBWXXX` | `004444444440` | Payout fails with a invalid_currency code. |

#### Canada

| Routing | Account | Type |
| --- | --- | --- |
| `11000-000` | `000123456789` | Payout succeeds. |
| `11000-000` | `000111111116` | Payout fails with a no_account code. |
| `11000-000` | `000111111113` | Payout fails with a account_closed code. |
| `11000-000` | `000222222227` | Payout fails with a insufficient_funds code. |
| `11000-000` | `000333333335` | Payout fails with a debit_not_authorized code. |
| `11000-000` | `000444444440` | Payout fails with a invalid_currency code. |
| `11000-000` | `000888888883` | Payout fails if method is instant. Bank account is not eligible for Instant Payouts. |

#### Switzerland

| IBAN | Type |
| --- | --- |
| `CH9300762011623852957` | Payout succeeds. |
| `CH5362200119938136497` | Payout fails with a no_account code. |
| `CH89370400440532013002` | Payout fails with a account_closed code. |
| `CH1800762000002222227` | Payout fails with a insufficient_funds code. |
| `CH3700762000000454545` | Payout fails with a debit_not_authorized code. |
| `CH89370400440532013005` | Payout fails with a invalid_currency code. |

#### Côte d’Ivoire

| IBAN | Type |
| --- | --- |
| `CI93CI0080111301134291200589` | Payout succeeds. |
| `CI62370400440532013001` | Payout fails with a no_account code. |
| `CI89370400440532013002` | Payout fails with a account_closed code. |
| `CI89370400440532013003` | Payout fails with a insufficient_funds code. |
| `CI89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `CI89370400440532013005` | Payout fails with a invalid_currency code. |

#### Chile

| Routing | Account | Type |
| --- | --- | --- |
| `999` | `000123456789` | Payout succeeds. |
| `999` | `001111111116` | Payout fails with a no_account code. |
| `999` | `001111111113` | Payout fails with a account_closed code. |
| `999` | `002222222227` | Payout fails with a insufficient_funds code. |
| `999` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `999` | `004444444440` | Payout fails with a invalid_currency code. |

#### Colombia

| Routing | Account | Type |
| --- | --- | --- |
| `999` | `000123456789` | Payout succeeds. |
| `999` | `001111111116` | Payout fails with a no_account code. |
| `999` | `001111111113` | Payout fails with a account_closed code. |
| `999` | `002222222227` | Payout fails with a insufficient_funds code. |
| `999` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `999` | `004444444440` | Payout fails with a invalid_currency code. |

#### Costa Rica

| IBAN | Type |
| --- | --- |
| `CR04010212367856709123` | Payout succeeds. |
| `CR62370400440532013001` | Payout fails with a no_account code. |
| `CR89370400440532013002` | Payout fails with a account_closed code. |
| `CR89370400440532013003` | Payout fails with a insufficient_funds code. |
| `CR89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `CR89370400440532013005` | Payout fails with a invalid_currency code. |

#### Cyprus

| IBAN | Type |
| --- | --- |
| `CY17002001280000001200527600` | Payout succeeds. |
| `CY62370400440532013001` | Payout fails with a no_account code. |
| `CY89370400440532013002` | Payout fails with a account_closed code. |
| `CY89370400440532013003` | Payout fails with a insufficient_funds code. |
| `CY89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `CY89370400440532013005` | Payout fails with a invalid_currency code. |

#### Czechia

| IBAN | Type |
| --- | --- |
| `CZ6508000000192000145399` | Payout succeeds. |
| `CZ62370400440532013001` | Payout fails with a no_account code. |
| `CZ89370400440532013002` | Payout fails with a account_closed code. |
| `CZ89370400440532013003` | Payout fails with a insufficient_funds code. |
| `CZ89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `CZ89370400440532013005` | Payout fails with a invalid_currency code. |

#### Germany

| IBAN | Type |
| --- | --- |
| `DE89370400440532013000` | Payout succeeds. |
| `DE62370400440532013001` | Payout fails with a no_account code. |
| `DE89370400440532013002` | Payout fails with a account_closed code. |
| `DE65370400440002222227` | Payout fails with a insufficient_funds code. |
| `DE84370400440000454545` | Payout fails with a debit_not_authorized code. |
| `DE89370400440532013005` | Payout fails with a invalid_currency code. |

#### Denmark

| IBAN | Type |
| --- | --- |
| `DK5000400440116243` | Payout succeeds. |
| `DK8003450003179681` | Payout fails with a no_account code. |
| `DK89370400440532013002` | Payout fails with a account_closed code. |
| `DK89370400440532013003` | Payout fails with a insufficient_funds code. |
| `DK7600400000454545` | Payout fails with a debit_not_authorized code. |
| `DK89370400440532013005` | Payout fails with a invalid_currency code. |
| `DK5600400000888883` | Payout fails if method is instant. Bank account is not eligible for Instant Payouts. |

#### Dominican Republic

| Routing | Account | Type |
| --- | --- | --- |
| `999` | `000123456789` | Payout succeeds. |
| `999` | `001111111116` | Payout fails with a no_account code. |
| `999` | `001111111113` | Payout fails with a account_closed code. |
| `999` | `002222222227` | Payout fails with a insufficient_funds code. |
| `999` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `999` | `004444444440` | Payout fails with a invalid_currency code. |

#### Algeria

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAADZDZXXX` | `00001234567890123456` | Payout succeeds. |
| `AAAADZDZXXX` | `00001001001111111116` | Payout fails with a no_account code. |
| `AAAADZDZXXX` | `00001001001111111113` | Payout fails with a account_closed code. |
| `AAAADZDZXXX` | `00001001002222222227` | Payout fails with a insufficient_funds code. |
| `AAAADZDZXXX` | `00001001003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAADZDZXXX` | `00001001004444444440` | Payout fails with a invalid_currency code. |

#### Ecuador

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAECE1XXX` | `000123456789` | Payout succeeds. |
| `AAAAECE1XXX` | `001111111116` | Payout fails with a no_account code. |
| `AAAAECE1XXX` | `001111111113` | Payout fails with a account_closed code. |
| `AAAAECE1XXX` | `002222222227` | Payout fails with a insufficient_funds code. |
| `AAAAECE1XXX` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAAECE1XXX` | `004444444440` | Payout fails with a invalid_currency code. |

#### Estonia

| IBAN | Type |
| --- | --- |
| `EE382200221020145685` | Payout succeeds. |
| `EE762200221020145680` | Payout fails with a no_account code. |
| `EE89370400440532013002` | Payout fails with a account_closed code. |
| `EE672200000002222227` | Payout fails with a insufficient_funds code. |
| `EE862200000000454545` | Payout fails with a debit_not_authorized code. |
| `EE89370400440532013005` | Payout fails with a invalid_currency code. |

#### Egypt

| Routing | IBAN | Type |
| --- | --- | --- |
| `AAAAEGCCXXX` | `EG800002000156789012345180002` | Payout succeeds. |
| `AAAAEGCCXXX` | `EG62370400440532013001` | Payout fails with a no_account code. |
| `AAAAEGCCXXX` | `EG89370400440532013002` | Payout fails with a account_closed code. |
| `AAAAEGCCXXX` | `EG89370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAEGCCXXX` | `EG89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAEGCCXXX` | `EG89370400440532013005` | Payout fails with a invalid_currency code. |

#### Spain

| IBAN | Type |
| --- | --- |
| `ES0700120345030000067890` | Payout succeeds. |
| `ES9121000418450200051332` | Payout fails with a no_account code. |
| `ES89370400440532013002` | Payout fails with a account_closed code. |
| `ES1700120345000002222227` | Payout fails with a insufficient_funds code. |
| `ES3600120345000000454545` | Payout fails with a debit_not_authorized code. |
| `ES89370400440532013005` | Payout fails with a invalid_currency code. |

#### Ethiopia

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAETETXXX` | `0000000012345` | Payout succeeds. |
| `AAAAETETXXX` | `0011111111112` | Payout fails with a no_account code. |
| `AAAAETETXXX` | `0022222222223` | Payout fails with a account_closed code. |
| `AAAAETETXXX` | `0033333333334` | Payout fails with a insufficient_funds code. |
| `AAAAETETXXX` | `0044444444445` | Payout fails with a debit_not_authorized code. |
| `AAAAETETXXX` | `0055555555556` | Payout fails with a invalid_currency code. |

#### Finland

| IBAN | Type |
| --- | --- |
| `FI2112345600000785` | Payout succeeds. |
| `FI9112345600000786` | Payout fails with a no_account code. |
| `FI89370400440532013002` | Payout fails with a account_closed code. |
| `FI6712345602222227` | Payout fails with a insufficient_funds code. |
| `FI8612345600454545` | Payout fails with a debit_not_authorized code. |
| `FI89370400440532013005` | Payout fails with a invalid_currency code. |

#### France

| IBAN | Type |
| --- | --- |
| `FR1420041010050500013M02606` | Payout succeeds. |
| `FR8420041010050500013M02607` | Payout fails with a no_account code. |
| `FR89370400440532013002` | Payout fails with a account_closed code. |
| `FR9720041010050000002222227` | Payout fails with a insufficient_funds code. |
| `FR1920041010050000000454545` | Payout fails with a debit_not_authorized code. |
| `FR89370400440532013005` | Payout fails with a invalid_currency code. |

#### Gabon

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAGAGAXXX` | `00001234567890123456789` | Payout succeeds. |
| `AAAAGAGAXXX` | `00001001001111111111116` | Payout fails with a no_account code. |
| `AAAAGAGAXXX` | `00001001001111111111113` | Payout fails with a account_closed code. |
| `AAAAGAGAXXX` | `00001001002222222222227` | Payout fails with a insufficient_funds code. |
| `AAAAGAGAXXX` | `00001001003333333333335` | Payout fails with a debit_not_authorized code. |
| `AAAAGAGAXXX` | `00001001004444444444440` | Payout fails with a invalid_currency code. |

#### United Kingdom

| Sort Code | Account | Type |
| --- | --- | --- |
| `108800` | `00012345` | Payout succeeds. |
| `108800` | `11111116` | Payout fails with a no_account code. |
| `108800` | `11111113` | Payout fails with a account_closed code. |
| `108800` | `22222227` | Payout fails with a insufficient_funds code. |
| `108800` | `33333335` | Payout fails with a debit_not_authorized code. |
| `108800` | `44444440` | Payout fails with a invalid_currency code. |
| `108800` | `66666668` | Payout fails if method is instant. Bank account is not eligible for Instant Payouts. |

#### United Kingdom

| IBAN | Type |
| --- | --- |
| `GB82WEST12345698765432` | Payout succeeds. |
| `GB55WEST12345698765433` | Payout fails with a no_account code. |
| `GB89370400440532013002` | Payout fails with a account_closed code. |
| `GB70WEST12345602222227` | Payout fails with a insufficient_funds code. |
| `GB89WEST12345600454545` | Payout fails with a debit_not_authorized code. |
| `GB89370400440532013005` | Payout fails with a invalid_currency code. |

#### Ghana

| Routing | Account | Type |
| --- | --- | --- |
| `022112` | `000123456789` | Payout succeeds. |
| `022112` | `001111111116` | Payout fails with a no_account code. |
| `022112` | `001111111113` | Payout fails with a account_closed code. |
| `022112` | `002222222227` | Payout fails with a insufficient_funds code. |
| `022112` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `022112` | `004444444440` | Payout fails with a invalid_currency code. |

#### Gibraltar

| IBAN | Type |
| --- | --- |
| `GI75NWBK000000007099453` | Payout succeeds. |
| `GI41SAFA461293238477751` | Payout fails with a no_account code. |
| `GI89370400440532013002` | Payout fails with a account_closed code. |
| `GI14NWBK000000002222227` | Payout fails with a insufficient_funds code. |
| `GI33NWBK000000000454545` | Payout fails with a debit_not_authorized code. |
| `GI89370400440532013005` | Payout fails with a invalid_currency code. |

#### Gambia

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAGMGMXYZ` | `000123000456000789` | Payout succeeds. |
| `AAAAGMGMXYZ` | `001000111000111116` | Payout fails with a no_account code. |
| `AAAAGMGMXYZ` | `001000111000111113` | Payout fails with a account_closed code. |
| `AAAAGMGMXYZ` | `002000222000222227` | Payout fails with a insufficient_funds code. |
| `AAAAGMGMXYZ` | `003000333000333335` | Payout fails with a debit_not_authorized code. |
| `AAAAGMGMXYZ` | `004000444000444440` | Payout fails with a invalid_currency code. |

#### Greece

| IBAN | Type |
| --- | --- |
| `GR1601101250000000012300695` | Payout succeeds. |
| `GR62370400440532013001` | Payout fails with a no_account code. |
| `GR89370400440532013002` | Payout fails with a account_closed code. |
| `GR89370400440532013003` | Payout fails with a insufficient_funds code. |
| `GR89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `GR89370400440532013005` | Payout fails with a invalid_currency code. |

#### Guatemala

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAGTGCXYZ` | `GT82TRAJ01020000001210029690` | Payout succeeds. |
| `AAAAGTGCXYZ` | `GT62370400440532013001` | Payout fails with a no_account code. |
| `AAAAGTGCXYZ` | `GT89370400440532013002` | Payout fails with a account_closed code. |
| `AAAAGTGCXYZ` | `GT89370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAGTGCXYZ` | `GT89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAGTGCXYZ` | `GT89370400440532013005` | Payout fails with a invalid_currency code. |

#### Guyana

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAGYGGXYZ-00000000` | `000123456789` | Payout succeeds. |
| `AAAAGYGGXYZ-00000000` | `001111111116` | Payout fails with a no_account code. |
| `AAAAGYGGXYZ-00000000` | `001111111113` | Payout fails with a account_closed code. |
| `AAAAGYGGXYZ-00000000` | `002222222227` | Payout fails with a insufficient_funds code. |
| `AAAAGYGGXYZ-00000000` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAAGYGGXYZ-00000000` | `004444444440` | Payout fails with a invalid_currency code. |

#### Hong Kong SAR China

| Routing | Account | Type |
| --- | --- | --- |
| `110-000` | `000123-456` | Payout succeeds. |
| `110-000` | `111111-116` | Payout fails with a no_account code. |
| `110-000` | `111111-113` | Payout fails with a account_closed code. |
| `110-000` | `222222-227` | Payout fails with a insufficient_funds code. |
| `110-000` | `333333-335` | Payout fails with a debit_not_authorized code. |
| `110-000` | `444444-440` | Payout fails with a invalid_currency code. |
| `110-000` | `888888-883` | Payout fails if method is instant. Bank account is not eligible for Instant Payouts. |

#### Croatia

| IBAN | Type |
| --- | --- |
| `HR7624020064583467589` | Payout succeeds. |
| `HR2725000096983499248` | Payout fails with a no_account code. |
| `HR89370400440532013002` | Payout fails with a account_closed code. |
| `HR7424020060002222227` | Payout fails with a insufficient_funds code. |
| `HR9324020060000454545` | Payout fails with a debit_not_authorized code. |
| `HR89370400440532013005` | Payout fails with a invalid_currency code. |

#### Hungary

| IBAN | Type |
| --- | --- |
| `HU42117730161111101800000000` | Payout succeeds. |
| `HU62370400440532013001` | Payout fails with a no_account code. |
| `HU89370400440532013002` | Payout fails with a account_closed code. |
| `HU89370400440532013003` | Payout fails with a insufficient_funds code. |
| `HU89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `HU89370400440532013005` | Payout fails with a invalid_currency code. |

#### Indonesia

| Routing | Account | Type |
| --- | --- | --- |
| `000` | `000123456789` | Payout succeeds. |
| `000` | `001111111116` | Payout fails with a no_account code. |
| `000` | `001111111113` | Payout fails with a account_closed code. |
| `000` | `002222222227` | Payout fails with a insufficient_funds code. |
| `000` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `000` | `004444444440` | Payout fails with a invalid_currency code. |

#### Ireland

| IBAN | Type |
| --- | --- |
| `IE29AIBK93115212345678` | Payout succeeds. |
| `IE02AIBK93115212345679` | Payout fails with a no_account code. |
| `IE89370400440532013002` | Payout fails with a account_closed code. |
| `IE10AIBK93115202222227` | Payout fails with a insufficient_funds code. |
| `IE29AIBK93115200454545` | Payout fails with a debit_not_authorized code. |
| `IE89370400440532013005` | Payout fails with a invalid_currency code. |

#### Israel

| IBAN | Type |
| --- | --- |
| `IL620108000000099999999` | Payout succeeds. |
| `IL62370400440532013001` | Payout fails with a no_account code. |
| `IL89370400440532013002` | Payout fails with a account_closed code. |
| `IL89370400440532013003` | Payout fails with a insufficient_funds code. |
| `IL89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `IL89370400440532013005` | Payout fails with a invalid_currency code. |

#### India

| Routing | Account | Type |
| --- | --- | --- |
| `HDFC0000261` | `000123456789` | Payout succeeds. |
| `HDFC0000261` | `001111111116` | Payout fails with a no_account code. |
| `HDFC0000261` | `001111111113` | Payout fails with a account_closed code. |
| `HDFC0000261` | `002222222227` | Payout fails with a insufficient_funds code. |
| `HDFC0000261` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `HDFC0000261` | `004444444440` | Payout fails with a invalid_currency code. |

#### Iceland

| IBAN | Type |
| --- | --- |
| `IS140159260076545510730339` | Payout succeeds. |
| `IS62370400440532013001` | Payout fails with a no_account code. |
| `IS89370400440532013002` | Payout fails with a account_closed code. |
| `IS89370400440532013003` | Payout fails with a insufficient_funds code. |
| `IS89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `IS89370400440532013005` | Payout fails with a invalid_currency code. |

#### Italy

| IBAN | Type |
| --- | --- |
| `IT40S0542811101000000123456` | Payout succeeds. |
| `IT60X0542811101000000123456` | Payout fails with a no_account code. |
| `IT89370400440532013002` | Payout fails with a account_closed code. |
| `IT89370400440532013003` | Payout fails with a insufficient_funds code. |
| `IT80X0542811101000000454545` | Payout fails with a debit_not_authorized code. |
| `IT89370400440532013005` | Payout fails with a invalid_currency code. |

#### Jamaica

| Routing | Account | Type |
| --- | --- | --- |
| `111-00000` | `000123456789` | Payout succeeds. |
| `111-00000` | `001111111116` | Payout fails with a no_account code. |
| `111-00000` | `001111111113` | Payout fails with a account_closed code. |
| `111-00000` | `002222222227` | Payout fails with a insufficient_funds code. |
| `111-00000` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `111-00000` | `004444444440` | Payout fails with a invalid_currency code. |

#### Jordan

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAJOJOXXX` | `JO32ABCJ0010123456789012345678` | Payout succeeds. |
| `AAAAJOJOXXX` | `JO0000000062370400440532013001` | Payout fails with a no_account code. |
| `AAAAJOJOXXX` | `JO0000000089370400440532013002` | Payout fails with a account_closed code. |
| `AAAAJOJOXXX` | `JO0000000089370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAJOJOXXX` | `JO0000000089370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAJOJOXXX` | `JO0000000089370400440532013005` | Payout fails with a invalid_currency code. |

#### Japan

| Routing | Account | Type |
| --- | --- | --- |
| `1100000` | `0001234` | Payout succeeds. |
| `1100000` | `1111116` | Payout fails with a no_account code. |
| `1100000` | `1111113` | Payout fails with a account_closed code. |
| `1100000` | `2222227` | Payout fails with a insufficient_funds code. |
| `1100000` | `3333335` | Payout fails with a debit_not_authorized code. |
| `1100000` | `4444440` | Payout fails with a invalid_currency code. |

#### Kenya

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `TESTKENAXXX` | `000123456789` | Payout succeeds. |
| `TESTKENAXXX` | `001111111116` | Payout fails with a no_account code. |
| `TESTKENAXXX` | `001111111113` | Payout fails with a account_closed code. |
| `TESTKENAXXX` | `002222222227` | Payout fails with a insufficient_funds code. |
| `TESTKENAXXX` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `TESTKENAXXX` | `004444444440` | Payout fails with a invalid_currency code. |

#### Cambodia

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAKHKHXXX` | `000123456789` | Payout succeeds. |
| `AAAAKHKHXXX` | `001111111116` | Payout fails with a no_account code. |
| `AAAAKHKHXXX` | `001111111113` | Payout fails with a account_closed code. |
| `AAAAKHKHXXX` | `002222222227` | Payout fails with a insufficient_funds code. |
| `AAAAKHKHXXX` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAAKHKHXXX` | `004444444440` | Payout fails with a invalid_currency code. |

#### South Korea

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `SGSEKRSLXXX` | `000123456789` | Payout succeeds. |
| `SGSEKRSLXXX` | `001111111116` | Payout fails with a no_account code. |
| `SGSEKRSLXXX` | `001111111113` | Payout fails with a account_closed code. |
| `SGSEKRSLXXX` | `002222222227` | Payout fails with a insufficient_funds code. |
| `SGSEKRSLXXX` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `SGSEKRSLXXX` | `004444444440` | Payout fails with a invalid_currency code. |

#### Kuwait

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAKWKWXYZ` | `KW81CBKU0000000000001234560101` | Payout succeeds. |
| `AAAAKWKWXYZ` | `KW62370400440532013001` | Payout fails with a no_account code. |
| `AAAAKWKWXYZ` | `KW89370400440532013002` | Payout fails with a account_closed code. |
| `AAAAKWKWXYZ` | `KW89370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAKWKWXYZ` | `KW89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAKWKWXYZ` | `KW89370400440532013005` | Payout fails with a invalid_currency code. |

#### Kazakhstan

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAKZKZXXX` | `KZ221251234567890123` | Payout succeeds. |
| `AAAAKZKZXXX` | `KZ623704004405321001` | Payout fails with a no_account code. |
| `AAAAKZKZXXX` | `KZ893704004405321002` | Payout fails with a account_closed code. |
| `AAAAKZKZXXX` | `KZ893704004405321003` | Payout fails with a insufficient_funds code. |
| `AAAAKZKZXXX` | `KZ893704004405321004` | Payout fails with a debit_not_authorized code. |
| `AAAAKZKZXXX` | `KZ893704004405321005` | Payout fails with a invalid_currency code. |

#### Laos

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAALALAXXX` | `000123456789` | Payout succeeds. |
| `AAAALALAXXX` | `001111111116` | Payout fails with a no_account code. |
| `AAAALALAXXX` | `001111111113` | Payout fails with a account_closed code. |
| `AAAALALAXXX` | `002222222227` | Payout fails with a insufficient_funds code. |
| `AAAALALAXXX` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAALALAXXX` | `004444444440` | Payout fails with a invalid_currency code. |

#### St. Lucia

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAALCLCXYZ` | `000123456789` | Payout succeeds. |
| `AAAALCLCXYZ` | `001111111116` | Payout fails with a no_account code. |
| `AAAALCLCXYZ` | `001111111113` | Payout fails with a account_closed code. |
| `AAAALCLCXYZ` | `002222222227` | Payout fails with a insufficient_funds code. |
| `AAAALCLCXYZ` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAALCLCXYZ` | `004444444440` | Payout fails with a invalid_currency code. |

#### Liechtenstein

| IBAN | Type |
| --- | --- |
| `LI0508800636123378777` | Payout succeeds. |
| `LI1208800143823175626` | Payout fails with a no_account code. |
| `LI89370400440532013002` | Payout fails with a account_closed code. |
| `LI2408800000002222227` | Payout fails with a insufficient_funds code. |
| `LI4308800000000454545` | Payout fails with a debit_not_authorized code. |
| `LI89370400440532013005` | Payout fails with a invalid_currency code. |

#### Sri Lanka

| Account | Type |
| --- | --- |
| `0000012345` | Payout succeeds. |
| `0011111112` | Payout fails with a no_account code. |
| `0022222223` | Payout fails with a account_closed code. |
| `0033333334` | Payout fails with a insufficient_funds code. |
| `0044444445` | Payout fails with a debit_not_authorized code. |
| `0055555556` | Payout fails with a invalid_currency code. |

#### Lithuania

| IBAN | Type |
| --- | --- |
| `LT121000011101001000` | Payout succeeds. |
| `LT821000011101001001` | Payout fails with a no_account code. |
| `LT89370400440532013002` | Payout fails with a account_closed code. |
| `LT591000000002222227` | Payout fails with a insufficient_funds code. |
| `LT781000000000454545` | Payout fails with a debit_not_authorized code. |
| `LT89370400440532013005` | Payout fails with a invalid_currency code. |

#### Luxembourg

| IBAN | Type |
| --- | --- |
| `LU280019400644750000` | Payout succeeds. |
| `LU980019400644750001` | Payout fails with a no_account code. |
| `LU89370400440532013002` | Payout fails with a account_closed code. |
| `LU900010000002222227` | Payout fails with a insufficient_funds code. |
| `LU120010000000454545` | Payout fails with a debit_not_authorized code. |
| `LU89370400440532013005` | Payout fails with a invalid_currency code. |

#### Latvia

| IBAN | Type |
| --- | --- |
| `LV80BANK0000435195001` | Payout succeeds. |
| `LV62370400440532013001` | Payout fails with a no_account code. |
| `LV89370400440532013002` | Payout fails with a account_closed code. |
| `LV89370400440532013003` | Payout fails with a insufficient_funds code. |
| `LV89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `LV89370400440532013005` | Payout fails with a invalid_currency code. |

#### Morocco

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAMAMAXXX` | `MA64011519000001205000534921` | Payout succeeds. |
| `AAAAMAMAXXX` | `MA62370400440532013001` | Payout fails with a no_account code. |
| `AAAAMAMAXXX` | `MA89370400440532013002` | Payout fails with a account_closed code. |
| `AAAAMAMAXXX` | `MA89370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAMAMAXXX` | `MA89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAMAMAXXX` | `MA89370400440532013005` | Payout fails with a invalid_currency code. |

#### Monaco

| IBAN | Type |
| --- | --- |
| `MC5810096180790123456789085` | Payout succeeds. |
| `MC62370400440532013001` | Payout fails with a no_account code. |
| `MC89370400440532013002` | Payout fails with a account_closed code. |
| `MC89370400440532013003` | Payout fails with a insufficient_funds code. |
| `MC89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `MC89370400440532013005` | Payout fails with a invalid_currency code. |

#### Moldova

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAMDMDXXX` | `MD07AG123456789012345678` | Payout succeeds. |
| `AAAAMDMDXXX` | `MD0062370400440532013001` | Payout fails with a no_account code. |
| `AAAAMDMDXXX` | `MD0089370400440532013002` | Payout fails with a account_closed code. |
| `AAAAMDMDXXX` | `MD0089370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAMDMDXXX` | `MD0089370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAMDMDXXX` | `MD0089370400440532013005` | Payout fails with a invalid_currency code. |

#### Madagascar

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAMGMGXXX` | `MG4800005000011234567890123` | Payout succeeds. |
| `AAAAMGMGXXX` | `MG0000062370400440532013001` | Payout fails with a no_account code. |
| `AAAAMGMGXXX` | `MG0000062370400440532013002` | Payout fails with a account_closed code. |
| `AAAAMGMGXXX` | `MG0000062370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAMGMGXXX` | `MG0000062370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAMGMGXXX` | `MG0000062370400440532013005` | Payout fails with a invalid_currency code. |

#### North Macedonia

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAMK2XXXX` | `MK49250120000058907` | Payout succeeds. |
| `AAAAMK2XXXX` | `MK70400440532013001` | Payout fails with a no_account code. |
| `AAAAMK2XXXX` | `MK70400440532013002` | Payout fails with a account_closed code. |
| `AAAAMK2XXXX` | `MK70400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAMK2XXXX` | `MK70400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAMK2XXXX` | `MK70400440532013005` | Payout fails with a invalid_currency code. |

#### Mongolia

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAMNUBXXX` | `0002222001` | Payout succeeds. |
| `AAAAMNUBXXX` | `0002222002` | Payout fails with a no_account code. |
| `AAAAMNUBXXX` | `0002222003` | Payout fails with a account_closed code. |
| `AAAAMNUBXXX` | `0002222004` | Payout fails with a insufficient_funds code. |
| `AAAAMNUBXXX` | `0002222005` | Payout fails with a debit_not_authorized code. |
| `AAAAMNUBXXX` | `0002222006` | Payout fails with a invalid_currency code. |

#### Macao SAR China

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAMOMXXXX` | `0000000001234567897` | Payout succeeds. |
| `AAAAMOMXXXX` | `0000000111111111117` | Payout fails with a no_account code. |
| `AAAAMOMXXXX` | `0000000111111111133` | Payout fails with a account_closed code. |
| `AAAAMOMXXXX` | `0000000222222222224` | Payout fails with a insufficient_funds code. |
| `AAAAMOMXXXX` | `0000000333333333331` | Payout fails with a debit_not_authorized code. |
| `AAAAMOMXXXX` | `0000000444444444448` | Payout fails with a invalid_currency code. |

#### Malta

| IBAN | Type |
| --- | --- |
| `MT84MALT011000012345MTLCAST001S` | Payout succeeds. |
| `MT62370400440532013001` | Payout fails with a no_account code. |
| `MT89370400440532013002` | Payout fails with a account_closed code. |
| `MT89370400440532013003` | Payout fails with a insufficient_funds code. |
| `MT89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `MT89370400440532013005` | Payout fails with a invalid_currency code. |

#### Mauritius

| IBAN | Type |
| --- | --- |
| `MU17BOMM0101101030300200000MUR` | Payout succeeds. |
| `MU62370400440532013001` | Payout fails with a no_account code. |
| `MU89370400440532013002` | Payout fails with a account_closed code. |
| `MU89370400440532013003` | Payout fails with a insufficient_funds code. |
| `MU89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `MU89370400440532013005` | Payout fails with a invalid_currency code. |

#### Mexico

| Account | Type |
| --- | --- |
| `000000001234567897` | Payout succeeds. |
| `000000111111111117` | Payout fails with a no_account code. |
| `000000111111111133` | Payout fails with a account_closed code. |
| `000000222222222224` | Payout fails with a insufficient_funds code. |
| `000000333333333331` | Payout fails with a debit_not_authorized code. |
| `000000444444444448` | Payout fails with a invalid_currency code. |

#### Malaysia

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `TESTMYKLXXX` | `000123456000` | Payout succeeds. |
| `TESTMYKLXXX` | `111111111116` | Payout fails with a no_account code. |
| `TESTMYKLXXX` | `111111111113` | Payout fails with a account_closed code. |
| `TESTMYKLXXX` | `222222222227` | Payout fails with a insufficient_funds code. |
| `TESTMYKLXXX` | `333333333335` | Payout fails with a debit_not_authorized code. |
| `TESTMYKLXXX` | `444444444440` | Payout fails with a invalid_currency code. |

#### Mozambique

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAMZMXXXX` | `001234567890123456789` | Payout succeeds. |
| `AAAAMZMXXXX` | `000000111111111111116` | Payout fails with a no_account code. |
| `AAAAMZMXXXX` | `000000111111111111113` | Payout fails with a account_closed code. |
| `AAAAMZMXXXX` | `000000222222222222227` | Payout fails with a insufficient_funds code. |
| `AAAAMZMXXXX` | `000000333333333333335` | Payout fails with a debit_not_authorized code. |
| `AAAAMZMXXXX` | `000000444444444444440` | Payout fails with a invalid_currency code. |

#### Namibia

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAANANXXYZ` | `000123456789` | Payout succeeds. |
| `AAAANANXXYZ` | `001111111116` | Payout fails with a no_account code. |
| `AAAANANXXYZ` | `001111111113` | Payout fails with a account_closed code. |
| `AAAANANXXYZ` | `002222222227` | Payout fails with a insufficient_funds code. |
| `AAAANANXXYZ` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAANANXXYZ` | `004444444440` | Payout fails with a invalid_currency code. |

#### Niger

| IBAN | Type |
| --- | --- |
| `NE58NE0380100100130305000268` | Payout succeeds. |
| `NE62370400440532013001` | Payout fails with a no_account code. |
| `NE89370400440532013002` | Payout fails with a account_closed code. |
| `NE89370400440532013003` | Payout fails with a insufficient_funds code. |
| `NE89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `NE89370400440532013005` | Payout fails with a invalid_currency code. |

#### Nigeria

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAANGLAXXX` | `1111111112` | Payout succeeds. |
| `AAAANGLAXXX` | `1111111116` | Payout fails with a no_account code. |
| `AAAANGLAXXX` | `1111111113` | Payout fails with a account_closed code. |
| `AAAANGLAXXX` | `2222222227` | Payout fails with a insufficient_funds code. |
| `AAAANGLAXXX` | `3333333335` | Payout fails with a debit_not_authorized code. |
| `AAAANGLAXXX` | `4444444440` | Payout fails with a invalid_currency code. |

#### Netherlands

| IBAN | Type |
| --- | --- |
| `NL39RABO0300065264` | Payout succeeds. |
| `NL91ABNA0417164300` | Payout fails with a no_account code. |
| `NL89370400440532013002` | Payout fails with a account_closed code. |
| `NL27RABO0002222227` | Payout fails with a insufficient_funds code. |
| `NL46RABO0000454545` | Payout fails with a debit_not_authorized code. |
| `NL89370400440532013005` | Payout fails with a invalid_currency code. |

#### Norway

| IBAN | Type |
| --- | --- |
| `NO9386011117947` | Payout succeeds. |
| `NO6686011117948` | Payout fails with a no_account code. |
| `NO89370400440532013002` | Payout fails with a account_closed code. |
| `NO0586012222227` | Payout fails with a insufficient_funds code. |
| `NO2486010454545` | Payout fails with a debit_not_authorized code. |
| `NO89370400440532013005` | Payout fails with a invalid_currency code. |

#### New Zealand

| Account | Type |
| --- | --- |
| `1100000000000010` | Payout succeeds. |
| `1100001111111016` | Payout fails with a no_account code. |
| `1100001111111013` | Payout fails with a account_closed code. |
| `1100002222222027` | Payout fails with a insufficient_funds code. |
| `1100003333333035` | Payout fails with a debit_not_authorized code. |
| `1100004444444040` | Payout fails with a invalid_currency code. |

#### Oman

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAOMOMXXX` | `000123456789` | Payout succeeds. |
| `AAAAOMOMXXX` | `001111111116` | Payout fails with a no_account code. |
| `AAAAOMOMXXX` | `001111111113` | Payout fails with a account_closed code. |
| `AAAAOMOMXXX` | `002222222227` | Payout fails with a insufficient_funds code. |
| `AAAAOMOMXXX` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAAOMOMXXX` | `004444444440` | Payout fails with a invalid_currency code. |

#### Panama

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAAPAPAXXX` | `000123456789` | Payout succeeds. |
| `AAAAPAPAXXX` | `001111111116` | Payout fails with a no_account code. |
| `AAAAPAPAXXX` | `001111111113` | Payout fails with a account_closed code. |
| `AAAAPAPAXXX` | `002222222227` | Payout fails with a insufficient_funds code. |
| `AAAAPAPAXXX` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `AAAAPAPAXXX` | `004444444440` | Payout fails with a invalid_currency code. |

#### Peru

| Account | Type |
| --- | --- |
| `99934500012345670024` | Payout succeeds. |
| `99934500012345670122` | Payout fails with a no_account code. |
| `99934500012345670220` | Payout fails with a account_closed code. |
| `99934500012345670328` | Payout fails with a insufficient_funds code. |
| `99934500012345670426` | Payout fails with a debit_not_authorized code. |
| `99934500012345670523` | Payout fails with a invalid_currency code. |

#### Philippines

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `BCDEFGHI123` | `01567890123456789` | Payout succeeds. |
| `BCDEFGHI123` | `45111111111111116` | Payout fails with a no_account code. |
| `BCDEFGHI123` | `45111111111111113` | Payout fails with a account_closed code. |
| `BCDEFGHI123` | `45222222222222227` | Payout fails with a insufficient_funds code. |
| `BCDEFGHI123` | `45333333333333335` | Payout fails with a debit_not_authorized code. |
| `BCDEFGHI123` | `45444444444444440` | Payout fails with a invalid_currency code. |

#### Pakistan

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAPKKAXXX` | `PK36SCBL0000001123456702` | Payout succeeds. |
| `AAAAPKKAXXX` | `PK0062370400440532013001` | Payout fails with a no_account code. |
| `AAAAPKKAXXX` | `PK0089370400440532013002` | Payout fails with a account_closed code. |
| `AAAAPKKAXXX` | `PK0089370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAPKKAXXX` | `PK0089370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAPKKAXXX` | `PK0089370400440532013005` | Payout fails with a invalid_currency code. |

#### Poland

| IBAN | Type |
| --- | --- |
| `PL61109010140000071219812874` | Payout succeeds. |
| `PL62370400440532013001` | Payout fails with a no_account code. |
| `PL89370400440532013002` | Payout fails with a account_closed code. |
| `PL89370400440532013003` | Payout fails with a insufficient_funds code. |
| `PL89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `PL89370400440532013005` | Payout fails with a invalid_currency code. |

#### Portugal

| IBAN | Type |
| --- | --- |
| `PT50000201231234567890154` | Payout succeeds. |
| `PT23000201231234567890155` | Payout fails with a no_account code. |
| `PT89370400440532013002` | Payout fails with a account_closed code. |
| `PT05000201230000002222227` | Payout fails with a insufficient_funds code. |
| `PT24000201230000000454545` | Payout fails with a debit_not_authorized code. |
| `PT89370400440532013005` | Payout fails with a invalid_currency code. |

#### Paraguay

| Routing | Account | Type |
| --- | --- | --- |
| `0` | `0567890123456789` | Payout succeeds. |
| `0` | `0111111111111116` | Payout fails with a no_account code. |
| `0` | `0111111111111113` | Payout fails with a account_closed code. |
| `0` | `0222222222222227` | Payout fails with a insufficient_funds code. |
| `0` | `0333333333333335` | Payout fails with a debit_not_authorized code. |
| `0` | `0444444444444440` | Payout fails with a invalid_currency code. |

#### Qatar

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAAQAQAXXX` | `QA87CITI123456789012345678901` | Payout succeeds. |
| `AAAAQAQAXXX` | `QA000000062370400440532013001` | Payout fails with a no_account code. |
| `AAAAQAQAXXX` | `QA000000089370400440532013002` | Payout fails with a account_closed code. |
| `AAAAQAQAXXX` | `QA000000089370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAAQAQAXXX` | `QA000000089370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAAQAQAXXX` | `QA000000089370400440532013005` | Payout fails with a invalid_currency code. |

#### Romania

| IBAN | Type |
| --- | --- |
| `RO49AAAA1B31007593840000` | Payout succeeds. |
| `RO62370400440532013001` | Payout fails with a no_account code. |
| `RO89370400440532013002` | Payout fails with a account_closed code. |
| `RO89370400440532013003` | Payout fails with a insufficient_funds code. |
| `RO89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `RO89370400440532013005` | Payout fails with a invalid_currency code. |

#### Serbia

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `TESTSERBXXX` | `RS35105008123123123173` | Payout succeeds. |
| `TESTSERBXXX` | `RS62370400440532013001` | Payout fails with a no_account code. |
| `TESTSERBXXX` | `RS89370400440532013002` | Payout fails with a account_closed code. |
| `TESTSERBXXX` | `RS89370400440532013003` | Payout fails with a insufficient_funds code. |
| `TESTSERBXXX` | `RS89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `TESTSERBXXX` | `RS89370400440532013005` | Payout fails with a invalid_currency code. |

#### Rwanda

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAARWRWXXX` | `000123456789` | Payout succeeds. |
| `AAAARWRWXXX` | `111111111116` | Payout fails with a no_account code. |
| `AAAARWRWXXX` | `111111111113` | Payout fails with a account_closed code. |
| `AAAARWRWXXX` | `222222222227` | Payout fails with a insufficient_funds code. |
| `AAAARWRWXXX` | `333333333335` | Payout fails with a debit_not_authorized code. |
| `AAAARWRWXXX` | `444444444440` | Payout fails with a invalid_currency code. |

#### Saudi Arabia

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `RIBLSARIXXX` | `SA4420000001234567891234` | Payout succeeds. |
| `RIBLSARIXXX` | `SA62370400440532013001` | Payout fails with a no_account code. |
| `RIBLSARIXXX` | `SA89370400440532013002` | Payout fails with a account_closed code. |
| `RIBLSARIXXX` | `SA89370400440532013003` | Payout fails with a insufficient_funds code. |
| `RIBLSARIXXX` | `SA89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `RIBLSARIXXX` | `SA89370400440532013005` | Payout fails with a invalid_currency code. |

#### Sweden

| IBAN | Type |
| --- | --- |
| `SE3550000000054910000003` | Payout succeeds. |
| `SE0850000000054910000004` | Payout fails with a no_account code. |
| `SE89370400440532013002` | Payout fails with a account_closed code. |
| `SE2850000000000002222227` | Payout fails with a insufficient_funds code. |
| `SE4750000000000000454545` | Payout fails with a debit_not_authorized code. |
| `SE89370400440532013005` | Payout fails with a invalid_currency code. |
| `SE2750000000000000888883` | Payout fails if method is instant. Bank account is not eligible for Instant Payouts. |

#### Singapore

| Routing | Account | Type |
| --- | --- | --- |
| `1100-000` | `000123456` | Payout succeeds. |
| `1100-000` | `111111116` | Payout fails with a no_account code. |
| `1100-000` | `111111113` | Payout fails with a account_closed code. |
| `1100-000` | `222222227` | Payout fails with a insufficient_funds code. |
| `1100-000` | `333333335` | Payout fails with a debit_not_authorized code. |
| `1100-000` | `444444440` | Payout fails with a invalid_currency code. |
| `1100-000` | `888888883` | Payout fails if method is instant. Bank account is not eligible for Instant Payouts. |

#### Slovenia

| IBAN | Type |
| --- | --- |
| `SI56263300012039086` | Payout succeeds. |
| `SI62370400440532013001` | Payout fails with a no_account code. |
| `SI89370400440532013002` | Payout fails with a account_closed code. |
| `SI89370400440532013003` | Payout fails with a insufficient_funds code. |
| `SI89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `SI89370400440532013005` | Payout fails with a invalid_currency code. |

#### Slovakia

| IBAN | Type |
| --- | --- |
| `SK3112000000198742637541` | Payout succeeds. |
| `SK62370400440532013001` | Payout fails with a no_account code. |
| `SK89370400440532013002` | Payout fails with a account_closed code. |
| `SK89370400440532013003` | Payout fails with a insufficient_funds code. |
| `SK89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `SK89370400440532013005` | Payout fails with a invalid_currency code. |

#### San Marino

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAASMSMXXX` | `SM86U0322509800000000270100` | Payout succeeds. |
| `AAAASMSMXXX` | `SM62370400440532013001` | Payout fails with a no_account code. |
| `AAAASMSMXXX` | `SM89370400440532013002` | Payout fails with a account_closed code. |
| `AAAASMSMXXX` | `SM89370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAASMSMXXX` | `SM89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAASMSMXXX` | `SM89370400440532013005` | Payout fails with a invalid_currency code. |

#### Senegal

| IBAN | Type |
| --- | --- |
| `SN08SN0100152000048500003035` | Payout succeeds. |
| `SN62370400440532013001` | Payout fails with a no_account code. |
| `SN89370400440532013002` | Payout fails with a account_closed code. |
| `SN89370400440532013003` | Payout fails with a insufficient_funds code. |
| `SN89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `SN89370400440532013005` | Payout fails with a invalid_currency code. |

#### El Salvador

| SWIFT / BIC Code | IBAN | Type |
| --- | --- | --- |
| `AAAASVS1XXX` | `SV44BCIE12345678901234567890` | Payout succeeds. |
| `AAAASVS1XXX` | `SV00000062370400440532013001` | Payout fails with a no_account code. |
| `AAAASVS1XXX` | `SV00000089370400440532013002` | Payout fails with a account_closed code. |
| `AAAASVS1XXX` | `SV00000089370400440532013003` | Payout fails with a insufficient_funds code. |
| `AAAASVS1XXX` | `SV00000089370400440532013004` | Payout fails with a debit_not_authorized code. |
| `AAAASVS1XXX` | `SV00000089370400440532013005` | Payout fails with a invalid_currency code. |

#### Thailand

| Routing | Account | Type |
| --- | --- | --- |
| `999-0001` | `000123456789` | Payout succeeds. |
| `999-0001` | `001111111116` | Payout fails with a no_account code. |
| `999-0001` | `001111111113` | Payout fails with a account_closed code. |
| `999-0001` | `002222222227` | Payout fails with a insufficient_funds code. |
| `999-0001` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `999-0001` | `004444444440` | Payout fails with a invalid_currency code. |

#### Tunisia

| IBAN | Type |
| --- | --- |
| `TN5904018104004942712345` | Payout succeeds. |
| `TN62370400440532013001` | Payout fails with a no_account code. |
| `TN89370400440532013002` | Payout fails with a account_closed code. |
| `TN89370400440532013003` | Payout fails with a insufficient_funds code. |
| `TN89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `TN89370400440532013005` | Payout fails with a invalid_currency code. |

#### Turkey

| IBAN | Type |
| --- | --- |
| `TR320010009999901234567890` | Payout succeeds. |
| `TR62370400440532013001` | Payout fails with a no_account code. |
| `TR89370400440532013002` | Payout fails with a account_closed code. |
| `TR89370400440532013003` | Payout fails with a insufficient_funds code. |
| `TR89370400440532013004` | Payout fails with a debit_not_authorized code. |
| `TR89370400440532013005` | Payout fails with a invalid_currency code. |

#### Trinidad & Tobago

| Routing | Account | Type |
| --- | --- | --- |
| `99900001` | `00567890123456789` | Payout succeeds. |
| `99900001` | `00111111111111116` | Payout fails with a no_account code. |
| `99900001` | `00111111111111113` | Payout fails with a account_closed code. |
| `99900001` | `00222222222222227` | Payout fails with a insufficient_funds code. |
| `99900001` | `00333333333333335` | Payout fails with a debit_not_authorized code. |
| `99900001` | `00444444444444440` | Payout fails with a invalid_currency code. |

#### Taiwan

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAATWTXXXX` | `0001234567` | Payout succeeds. |
| `AAAATWTXXXX` | `1111111116` | Payout fails with a no_account code. |
| `AAAATWTXXXX` | `1111111113` | Payout fails with a account_closed code. |
| `AAAATWTXXXX` | `2222222227` | Payout fails with a insufficient_funds code. |
| `AAAATWTXXXX` | `3333333335` | Payout fails with a debit_not_authorized code. |
| `AAAATWTXXXX` | `4444444440` | Payout fails with a invalid_currency code. |

#### Tanzania

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `AAAATZTXXXX` | `0000123456789` | Payout succeeds. |
| `AAAATZTXXXX` | `1111111111166` | Payout fails with a no_account code. |
| `AAAATZTXXXX` | `111111111133` | Payout fails with a account_closed code. |
| `AAAATZTXXXX` | `2222222222278` | Payout fails with a insufficient_funds code. |
| `AAAATZTXXXX` | `33333333333569` | Payout fails with a debit_not_authorized code. |
| `AAAATZTXXXX` | `4444444444440` | Payout fails with a invalid_currency code. |

#### United States

| Routing | Account | Type |
| --- | --- | --- |
| `110000000` | `000123456789` | Payout succeeds. |
| `110000000` | `000111111116` | Payout fails with a no_account code. |
| `110000000` | `000111111113` | Payout fails with a account_closed code. |
| `110000000` | `000222222227` | Payout fails with a insufficient_funds code. |
| `110000000` | `000333333335` | Payout fails with a debit_not_authorized code. |
| `110000000` | `000444444440` | Payout fails with a invalid_currency code. |
| `110000000` | `000888888883` | Payout fails if method is instant. Bank account is not eligible for Instant Payouts. |

#### Uruguay

| Routing | Account | Type |
| --- | --- | --- |
| `999` | `000123456789` | Payout succeeds. |
| `999` | `001111111116` | Payout fails with a no_account code. |
| `999` | `001111111113` | Payout fails with a account_closed code. |
| `999` | `002222222227` | Payout fails with a insufficient_funds code. |
| `999` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `999` | `004444444440` | Payout fails with a invalid_currency code. |

#### Uzbekistan

| Account | Type |
| --- | --- |
| `99934500012345670024` | Payout succeeds. |
| `99934500012345670122` | Payout fails with a no_account code. |
| `99934500012345670220` | Payout fails with a account_closed code. |
| `99934500012345670328` | Payout fails with a insufficient_funds code. |
| `99934500012345670426` | Payout fails with a debit_not_authorized code. |
| `99934500012345670523` | Payout fails with a invalid_currency code. |

#### Vietnam

| Routing | Account | Type |
| --- | --- | --- |
| `01101100` | `000123456789` | Payout succeeds. |
| `01101100` | `001111111116` | Payout fails with a no_account code. |
| `01101100` | `001111111113` | Payout fails with a account_closed code. |
| `01101100` | `002222222227` | Payout fails with a insufficient_funds code. |
| `01101100` | `003333333335` | Payout fails with a debit_not_authorized code. |
| `01101100` | `004444444440` | Payout fails with a invalid_currency code. |

#### South Africa

| SWIFT / BIC Code | Account | Type |
| --- | --- | --- |
| `ZAZAZAZAXXX` | `000001234` | Payout succeeds. |
| `ZAZAZAZAXXX` | `000011116` | Payout fails with a no_account code. |
| `ZAZAZAZAXXX` | `000011113` | Payout fails with a account_closed code. |
| `ZAZAZAZAXXX` | `000022227` | Payout fails with a insufficient_funds code. |
| `ZAZAZAZAXXX` | `000033335` | Payout fails with a debit_not_authorized code. |
| `ZAZAZAZAXXX` | `000044440` | Payout fails with a invalid_currency code. |

### Debit card numbers 

Use these test debit card numbers to test payouts to a debit card. You can only use them with test API keys.

#### United States

| Number | Token | Type |
| --- | --- | --- |
| 4000056655665556 | `tok_visa_debit_us_transferSuccess` | Visa debit. Payout succeeds. |
| 4000056655665572 | `tok_visa_debit_us_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000056755665555 | `tok_visa_debit_us_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5200828282828210 | `tok_mastercard_debit_us_transferSuccess` | Mastercard debit. Payout succeeds. |
| 6011981111111113 | `tok_discover_debit_us_transferSuccess` | Discover debit. Payout succeeds. |

#### Canada

| Number | Token | Type |
| --- | --- | --- |
| 4000051240000005 | `tok_visa_debit_ca_transferSuccess` | Visa debit. Payout succeeds. |
| 4000051240000021 | `tok_visa_debit_ca_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000051240000039 | `tok_visa_debit_ca_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5510121240000006 | `tok_mastercard_debit_ca_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Singapore

| Number | Token | Type |
| --- | --- | --- |
| 4000057020000008 | `tok_visa_debit_sg_transferSuccess` | Visa debit. Payout succeeds. |
| 4000057020000016 | `tok_visa_debit_sg_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000057020000024 | `tok_visa_debit_sg_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 2227200000000009 | `tok_mastercard_debit_sg_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Australia

| Number | Token | Type |
| --- | --- | --- |
| 4000050360000019 | `tok_visa_debit_au_transferSuccess` | Visa debit. Payout succeeds. |
| 4000050360000027 | `tok_visa_debit_au_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000050360000035 | `tok_visa_debit_au_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 4000000360000006 | `tok_visa_credit_au` | Visa credit. Card Not Supported (invalid card type). |
| 5555050360000023 | `tok_mastercard_debit_au_transferSuccess` | Mastercard debit. Payout succeeds. |

#### United Arab Emirates

| Number | Token | Type |
| --- | --- | --- |
| 4000057840000006 | `tok_visa_debit_ae_transferSuccess` | Visa debit. Payout succeeds. |
| 4000057840000014 | `tok_visa_debit_ae_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000057840000022 | `tok_visa_debit_ae_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 4000007840000006 | `tok_visa_credit_ae` | Visa credit. Card Not Supported (invalid card type). |
| 5555057840000002 | `tok_mastercard_debit_ae_transferSuccess` | Mastercard debit. Payout succeeds. |

#### United Kingdom

| Number | Token | Type |
| --- | --- | --- |
| 4000058260000203 | `tok_visa_debit_gb_transferSuccess` | Visa debit. Payout succeeds. |
| 4000058260000211 | `tok_visa_debit_gb_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000058260000229 | `tok_visa_debit_gb_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555058260000100 | `tok_mastercard_debit_gb_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Austria

| Number | Token | Type |
| --- | --- | --- |
| 4000050400000003 | `tok_visa_debit_at_transferSuccess` | Visa debit. Payout succeeds. |
| 4000050400000011 | `tok_visa_debit_at_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000050400000029 | `tok_visa_debit_at_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555050400000009 | `tok_mastercard_debit_at_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Belgium

| Number | Token | Type |
| --- | --- | --- |
| 4000050560000009 | `tok_visa_debit_be_transferSuccess` | Visa debit. Payout succeeds. |
| 4000050560000017 | `tok_visa_debit_be_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000050560000025 | `tok_visa_debit_be_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555050560000005 | `tok_mastercard_debit_be_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Croatia

| Number | Token | Type |
| --- | --- | --- |
| 4000051910000004 | `tok_visa_debit_hr_transferSuccess` | Visa debit. Payout succeeds. |
| 4000051910000012 | `tok_visa_debit_hr_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000051910000020 | `tok_visa_debit_hr_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555051910000000 | `tok_mastercard_debit_hr_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Cyprus

| Number | Token | Type |
| --- | --- | --- |
| 4000051960000003 | `tok_visa_debit_cy_transferSuccess` | Visa debit. Payout succeeds. |
| 4000051960000011 | `tok_visa_debit_cy_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000051960000029 | `tok_visa_debit_cy_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555051960000009 | `tok_mastercard_debit_cy_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Estonia

| Number | Token | Type |
| --- | --- | --- |
| 4000052330000004 | `tok_visa_debit_ee_transferSuccess` | Visa debit. Payout succeeds. |
| 4000052330000012 | `tok_visa_debit_ee_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000052330000020 | `tok_visa_debit_ee_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555052330000000 | `tok_mastercard_debit_ee_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Finland

| Number | Token | Type |
| --- | --- | --- |
| 4000052460000006 | `tok_visa_debit_fi_transferSuccess` | Visa debit. Payout succeeds. |
| 4000052460000014 | `tok_visa_debit_fi_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000052460000022 | `tok_visa_debit_fi_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555052460000002 | `tok_mastercard_debit_fi_transferSuccess` | Mastercard debit. Payout succeeds. |

#### France

| Number | Token | Type |
| --- | --- | --- |
| 4000052500000008 | `tok_visa_debit_fr_transferSuccess` | Visa debit. Payout succeeds. |
| 4000052500000016 | `tok_visa_debit_fr_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000052500000024 | `tok_visa_debit_fr_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555052500000004 | `tok_mastercard_debit_fr_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Germany

| Number | Token | Type |
| --- | --- | --- |
| 4000052760000037 | `tok_visa_debit_de_transferSuccess` | Visa debit. Payout succeeds. |
| 4000052760000011 | `tok_visa_debit_de_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000052760000029 | `tok_visa_debit_de_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555052760000009 | `tok_mastercard_debit_de_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Greece

| Number | Token | Type |
| --- | --- | --- |
| 4000053000000001 | `tok_visa_debit_gr_transferSuccess` | Visa debit. Payout succeeds. |
| 4000053000000019 | `tok_visa_debit_gr_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000053000000027 | `tok_visa_debit_gr_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555053000000007 | `tok_mastercard_debit_gr_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Ireland

| Number | Token | Type |
| --- | --- | --- |
| 4000053720000000 | `tok_visa_debit_ie_transferSuccess` | Visa debit. Payout succeeds. |
| 4000053720000018 | `tok_visa_debit_ie_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000053720000026 | `tok_visa_debit_ie_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555053720000006 | `tok_mastercard_debit_ie_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Italy

| Number | Token | Type |
| --- | --- | --- |
| 4000053800000037 | `tok_visa_debit_it_transferSuccess` | Visa debit. Payout succeeds. |
| 4000053800000011 | `tok_visa_debit_it_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000053800000029 | `tok_visa_debit_it_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555053800000009 | `tok_mastercard_debit_it_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Latvia

| Number | Token | Type |
| --- | --- | --- |
| 4000054280000000 | `tok_visa_debit_lv_transferSuccess` | Visa debit. Payout succeeds. |
| 4000054280000018 | `tok_visa_debit_lv_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000054280000026 | `tok_visa_debit_lv_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555054280000006 | `tok_mastercard_debit_lv_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Lithuania

| Number | Token | Type |
| --- | --- | --- |
| 4000054400000005 | `tok_visa_debit_lt_transferSuccess` | Visa debit. Payout succeeds. |
| 4000054400000013 | `tok_visa_debit_lt_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000054400000021 | `tok_visa_debit_lt_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555054400000001 | `tok_mastercard_debit_lt_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Luxembourg

| Number | Token | Type |
| --- | --- | --- |
| 4000054420000001 | `tok_visa_debit_lu_transferSuccess` | Visa debit. Payout succeeds. |
| 4000054420000019 | `tok_visa_debit_lu_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000054420000027 | `tok_visa_debit_lu_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555054420000007 | `tok_mastercard_debit_lu_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Malta

| Number | Token | Type |
| --- | --- | --- |
| 4000054700000002 | `tok_visa_debit_mt_transferSuccess` | Visa debit. Payout succeeds. |
| 4000054700000010 | `tok_visa_debit_mt_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000054700000028 | `tok_visa_debit_mt_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555054700000008 | `tok_mastercard_debit_mt_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Netherlands

| Number | Token | Type |
| --- | --- | --- |
| 4000055280000007 | `tok_visa_debit_nl_transferSuccess` | Visa debit. Payout succeeds. |
| 4000055280000015 | `tok_visa_debit_nl_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000055280000023 | `tok_visa_debit_nl_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555055280000003 | `tok_mastercard_debit_nl_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Portugal

| Number | Token | Type |
| --- | --- | --- |
| 4000056200000002 | `tok_visa_debit_pt_transferSuccess` | Visa debit. Payout succeeds. |
| 4000056200000010 | `tok_visa_debit_pt_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000056200000028 | `tok_visa_debit_pt_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555056200000008 | `tok_mastercard_debit_pt_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Slovakia

| Number | Token | Type |
| --- | --- | --- |
| 4000057030000006 | `tok_visa_debit_sk_transferSuccess` | Visa debit. Payout succeeds. |
| 4000057030000014 | `tok_visa_debit_sk_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000057030000022 | `tok_visa_debit_sk_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555057030000002 | `tok_mastercard_debit_sk_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Slovenia

| Number | Token | Type |
| --- | --- | --- |
| 4000057050000001 | `tok_visa_debit_si_transferSuccess` | Visa debit. Payout succeeds. |
| 4000057050000019 | `tok_visa_debit_si_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000057050000027 | `tok_visa_debit_si_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555057050000007 | `tok_mastercard_debit_si_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Spain

| Number | Token | Type |
| --- | --- | --- |
| 4000057240000036 | `tok_visa_debit_es_transferSuccess` | Visa debit. Payout succeeds. |
| 4000057240000010 | `tok_visa_debit_es_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000057240000028 | `tok_visa_debit_es_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555057240000008 | `tok_mastercard_debit_es_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Denmark

| Number | Token | Type |
| --- | --- | --- |
| 4000052080000006 | `tok_visa_debit_dk_transferSuccess` | Visa debit. Payout succeeds. |
| 4000052080000014 | `tok_visa_debit_dk_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000052080000022 | `tok_visa_debit_dk_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555052080000002 | `tok_mastercard_debit_dk_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Malaysia

| Number | Token | Type |
| --- | --- | --- |
| 4000054580000031 | `tok_visa_debit_my_transferSuccess` | Visa debit. Payout succeeds. |
| 4000054580000015 | `tok_visa_debit_my_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000054580000023 | `tok_visa_debit_my_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555054580000003 | `tok_mastercard_debit_my_transferSuccess` | Mastercard debit. Payout succeeds. |

#### New Zealand

| Number | Token | Type |
| --- | --- | --- |
| 4000055540000003 | `tok_visa_debit_nz_transferSuccess` | Visa debit. Payout succeeds. |
| 4000055540000011 | `tok_visa_debit_nz_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000055540000029 | `tok_visa_debit_nz_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555055540000165 | `tok_mastercard_debit_nz_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Norway

| Number | Token | Type |
| --- | --- | --- |
| 4000055780000002 | `tok_visa_debit_no_transferSuccess` | Visa debit. Payout succeeds. |
| 4000055780000010 | `tok_visa_debit_no_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000055780000028 | `tok_visa_debit_no_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555055780000008 | `tok_mastercard_debit_no_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Sweden

| Number | Token | Type |
| --- | --- | --- |
| 4000057520000003 | `tok_visa_debit_se_transferSuccess` | Visa debit. Payout succeeds. |
| 4000057520000011 | `tok_visa_debit_se_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000057520000029 | `tok_visa_debit_se_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555057520000009 | `tok_mastercard_debit_se_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Czechia

| Number | Token | Type |
| --- | --- | --- |
| 4000052030000007 | `tok_visa_debit_cz_transferSuccess` | Visa debit. Payout succeeds. |
| 4000052030000015 | `tok_visa_debit_cz_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000052030000023 | `tok_visa_debit_cz_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555052030000003 | `tok_mastercard_debit_cz_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Hungary

| Number | Token | Type |
| --- | --- | --- |
| 4000053480000000 | `tok_visa_debit_hu_transferSuccess` | Visa debit. Payout succeeds. |
| 4000053480000018 | `tok_visa_debit_hu_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000053480000026 | `tok_visa_debit_hu_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555053480000006 | `tok_mastercard_debit_hu_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Poland

| Number | Token | Type |
| --- | --- | --- |
| 4000056160000000 | `tok_visa_debit_pl_transferSuccess` | Visa debit. Payout succeeds. |
| 4000056160000018 | `tok_visa_debit_pl_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000056160000026 | `tok_visa_debit_pl_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555056160000006 | `tok_mastercard_debit_pl_transferSuccess` | Mastercard debit. Payout succeeds. |

#### Romania

| Number | Token | Type |
| --- | --- | --- |
| 4000056420000030 | `tok_visa_debit_ro_transferSuccess` | Visa debit. Payout succeeds. |
| 4000056420000014 | `tok_visa_debit_ro_transferFail` | Visa debit. Payout fails with a `could_not_process` code. |
| 4000056420000022 | `tok_visa_debit_ro_instantPayoutUnsupported` | Visa debit. Card isn’t eligible for Instant Payouts. |
| 5555056420000002 | `tok_mastercard_debit_ro_transferSuccess` | Mastercard debit. Payout succeeds. |

## Simulate regional businesses 

Use predefined sets of fictitious company and individual information to simulate different verification outcomes based on regional requirements. You can:

- Simulate company name, address, and tax ID verification
- Test director and owner verification processes
- Experiment with different ownership structures and relationship types

### Singapore 

To use a sample business, provide the UEN listed below as the corresponding [company.tax_id](https://docs.stripe.com/api/accounts/create.md#create_account-company-tax_id) when creating or updating a connected account in a sandbox. Stripe returns the predefined fictitious information associated with that sample for verification processes.

#### Aspen PTE LTD – Private company with two shareholders 

Use `180100002M` to test the relationship details below.

| Full Name | ID Number | Ownership Percentage | Positions |
| --- | --- | --- | --- |
| MOHAMMAD ALI BIN MOHAMMAD RAFI | S0000001A | 30.0 | - Controller
- Director |
| TEO WEI MING | S0000002A | 70.0 |  |
| RAJESH KUMAR | T0000003C |  | Director |
| LI GUO HAO | S0290695C |  | Director |

#### Birch PTE LTD – Private company with no significant shareholders 

Use `180100001C` to test the relationship details below.

| Full Name | ID Number | Ownership Percentage | Positions |
| --- | --- | --- | --- |
| TAN MEI LING | S0000004D | 20.0 | - Controller
- Director |
| NUR AIN BINTI MUHAMMAD | S0000005E | 20.0 | - Controller
- Director |
| PRIYA RANI | S0000006F | 20.0 |  |
| SITI AISYAH BINTI ISMAIL | S0000007G | 20.0 |  |
| CHAN MIN QI | S0000008H | 20.0 |  |
| AHMAD BIN SALLEH | S0000009I |  | Director |

#### Oak Innovations PTE. LTD. – Private company with complex shareholding 

Use `180100005E` to test the relationship details below.

| Full Name | ID Number | Ownership Percentage | Positions |
| --- | --- | --- | --- |
| LLAMA ALPACA | G0000010X |  | Controller |
| SHEEP GOAT | F0000020Z |  | Director |
| COW WHALE | F0000030I |  | Controller |
| KOMODO | F0000040J |  | Director |
| CASUARINA EUROPE, LIMITED | R01UF0001D | 100.0 |  |

#### Society for the Promotion of Llama Welfare – Society classified as registered charity 

Use `R01SS0001A` to test the relationship details below.

| Full Name | ID Number | Ownership Percentage | Positions |
| --- | --- | --- | --- |
| LLAMA ALPACA |  |  | Director |
| WEASEL BEAVER |  |  | Director |

#### Cypress PTE LTD – Private company with a custom constitution (not a model constitution) 

Use `180100013R` to test the relationship details below.

| Full Name | ID Number | Ownership Percentage | Positions |
| --- | --- | --- | --- |
| WONG KAI MING | S0000024R | 60.0 | - Controller
- Director |
| AISHA BINTE HASSAN | S0000025M | 40.0 |  |
