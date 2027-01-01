<!-- Source URL: https://docs.stripe.com/connect/platform-tax-reporting/missing-information -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Remediate missing tax information (non-US)

Learn how to identify and correct tax forms with missing information.

> #### Private preview
> 
> Platform tax reporting is in private preview. [Request early access](https://docs.stripe.com/connect/platform-tax-reporting.md#request-early-access) to join the preview.

Platforms must report tax information regarding sellers that meet a certain volume threshold. If a seller meets the threshold but is missing required information, Stripe labels them in the Dashboard as `Needs attention`.

To avoid submission failures, Stripe excludes these sellers from the generated tax report. To include them, you must provide the missing information. After you provide it, Stripe labels the seller as `Ready` and includes them in subsequent reports.

To learn more about tax form statuses, refer to the [Platform tax reporting dashboard guide](https://docs.stripe.com/connect/platform-tax-reporting/dashboard.md#understand-the-filing-status).

## Identify and address forms that need attention

The **Needs attention** tab in the platform tax reporting dashboard lists all forms that have the status `Needs attention`. The **Payee details** section shows the data that might be causing the `Needs attention` status. However, for detailed reasons why a form is in `Needs attention`, refer to the `needs_attention_reasons` row in the CSV export.

The following table lists the possible reasons for a `Needs attention` status and how to address them.

### Canada, Netherlands, and UK

| Field | Reason | Explanation |
| --- | --- | --- |
| `resident_country_codes` | Missing resident country code | The seller must have a resident country provided. |
| Invalid country code | A resident country code must be a valid ISO3166 2-digit country code. |
| `tin` | Missing TIN | At least one TIN must be provided. The provided TIN can be `NOTIN` only if `tin_unknown` is set to true. |
| Field length exceeds 200 | A TIN can’t be more than 200 characters. |
| `tin_issued_by_country_code` | Invalid TIN issued by country | The country code must be provided for each provided TIN, and must be a valid 2-digit ISO country code. |
| Missing TIN issued by resident country code | **NL and CA only.** The resident country must have a TIN, unless `tin_unknown` is set to true. |
| `tin_unknown` | TIN unknown can’t be true when multiple TINs are provided | If more than one TIN is provided, `tin_unknown` can’t be set to true. |
| `entity_in` | Missing EIN | Each provided EIN must not be null. This error is surfaced if you’ve provided an EIN country or type but left the EIN empty. An EIN can be null if all associated fields are also null. |
| Field length exceeds 200 | An EIN can’t be more than 200 characters. |
| `entity_in_issued_by_country_code` | Invalid EIN issued by country | The country code must be provided for each provided EIN, and must be a valid 2-digit ISO country code. |
| `entity_in_type` | Missing EIN type | Each provided EIN must be one of the specified EIN types. |
| Missing BRN | **EU, including NL, only.** The business registration number (BRN) must be provided by entity sellers. |
| Invalid EIN Type outside the EU | The type `IIN` is EU specific. |
| `vat` | Field length exceeds 200 | A VAT can’t be more than 200 characters. |
| `registered_business_name` | Missing seller name | Entity sellers must provide a registered business name. |
| `address_line_1` | Field length exceeds 200 | The address line 1 can’t be more than 200 characters. |
| `address_line_2` | Field length exceeds 200 | The address line 2 can’t be more than 200 characters. |
| `address_city` | Missing city in address | Address city must be provided. |
| Field length exceeds 200 | The city can’t be more than 200 characters. |
| `address_region` | Field length exceeds 200 | The region can’t be more than 200 characters. |
| `address_postal_code` | Field length exceeds 200 | The postal code can’t be more than 200 characters. |
| `address_country` | Missing or invalid country code in address | The address country must be provided, and must be a valid ISO3166 2-digit country code. |
| Field length exceeds 200 | The country can’t be more than 200 characters. |
| `permanent_establishments` | Invalid country code | EU-only field. Each provided country code must be a valid 2-digit country code representing an EU member state. |
| `seller_first_name` | Missing seller name | Seller first name must be provided by individual sellers. |
| Field length exceeds 200 | The seller first name can’t be more than 200 characters. |
| `seller_middle_name` | Field length exceeds 200 | The seller middle name can’t be more than 200 characters. |
| `seller_last_name` | Missing seller name | Seller last name must be provided by individual sellers. |
| Field length exceeds 200 | The seller last name can’t be more than 200 characters. |
| `financial_accounts.account_identifier` | Missing financial account identifier | For each provided financial account, an account identifier must be provided. |
| Field length exceeds 200 | A financial account identifier can’t be more than 200 characters. |
| `financial_accounts.account_identifier_type` | Missing financial account identifier type | For each provided financial account, an account identifier type must be provided. |
| Field length exceeds 200 | A financial account identifier type can’t be more than 200 characters. |
| `financial_accounts.account_holder_name` | Field length exceeds 200 | A financial account holder name can’t be more than 200 characters. |
| `financial_accounts.other_info` | Field length exceeds 200 | If provided, this field can’t be more than 200 characters. |
| `seller_birth_date` | Missing birth date | The seller birth date must be provided for Individual Sellers. |
| Invalid birth date | The seller birth date must be in the format YYYY-MM-DD. For example, 2020-10-18. |
| `seller_birth_place_city` | Missing seller birthplace city | If the seller birthplace is provided, the seller birthplace city must be provided. |
| Field length exceeds 200 | The seller birthplace city can’t be more than 200 characters. |
| Missing birthplace when the TIN is unknown | **EU, including NL, only.** If the TIN of the individual seller is unknown, information on the birthplace must be provided. |
| `seller_birth_place_country` | Invalid country code | The seller’s birthplace country must be a valid ISO3166 2-digit country code. |
| Missing country code or country name | If the seller birthplace is provided, either the seller birthplace country or the seller birth country former name must be provided. |
| Missing birthplace when the TIN is unknown | **EU, including NL, only.** If the TIN of the individual seller is unknown, information on the birthplace must be provided. |
| `seller_birth_country_former_name` | Missing country code or country name | If the seller birthplace is provided, either the seller birthplace country or seller birth country former name must be provided. |
| Field length exceeds 200 | The seller birth country former name can’t be more than 200 characters. |
| Any currency field | Invalid currency code | The currency must be a valid 3-digit currency code. |
| `personal_services_consideration_q1` | Missing transaction information | Information about at least one transaction must be provided. |
| `sale_of_goods_consideration_q1` | Missing transaction information | Information about at least one transaction must be provided. |
| `transportation_rental_consideration_q1` | Missing transaction information | Information about at least one transaction must be provided. |
| `no_tin_reason` | Missing no TIN reason | **Canada only.** If any TIN is marked as unknown, a reason needs to be provided. |
| `user_name_on_platform` | Missing user name on platform | **Canada only.** User name on platform must be provided. |
| Field length exceeds 200 | **Canada only.** User name on platform must not exceed 200 characters. |
| `creation_date_on_platform` | Missing creation date on platform | **Canada only.** Creation date on platform must be provided. |
| Invalid format | **Canada only.** The format must be YYYY-MM-DD. For example, 2020-10-18. |

### Australia

| Field | Reason | Explanation |
| --- | --- | --- |
| `external_account_id` | Field length exceeds 200 | External account id can’t exceed 200 characters. |
| `seller_first_name` | Missing seller name | Seller first name must be provided by individual sellers. |
| Field length exceeds 40 | The seller first name can’t be more than 40 characters. |
| Invalid format | - Must contain at least one alphabetic chargacter. - Can’t contain consecutive hyphens, apostrophes, or spaces. - Can’t contain a hyphen surrounded by spaces. - Can’t contain “ESQ”, “JNR”, “JP”, “MHA”, “MHR”, “MLA”, “MLC”, “MP”, “QC”, “SNR”, “MR”, “MRS”, “MISS”, “MS”, “Exec for”, “Rep for” or “Trustee for” at the beginning of the field with a space, within the field surrounded by a space, at the end of the field preceded by a space, or alone in the field. |
| `seller_middle_name` | Field length exceeds 40 | The seller middle name can’t be more than 40 characters. |
| Invalid format | - Must contain at least one alphabetic character. - Can’t contain consecutive hyphens, apostrophes, or spaces. - Can’t contain a hyphen surrounded by spaces. - Can’t contain “ESQ”, “JNR”, “JP”, “MHA”, “MHR”, “MLA”, “MLC”, “MP”, “QC”, “SNR”, “MR”, “MRS”, “MISS”, “MS”, “Exec for”, “Rep for” or “Trustee for” at the beginning of the field with a space, within the field surrounded by a space, at the end of the field preceded by a space, or alone in the field. |
| `seller_last_name` | Missing seller name | Seller last name must be provided by individual sellers. |
| Field length exceeds 40 | The seller last name can’t be more than 40 characters. |
| Invalid format | - Must contain at least one alphabetic character. - Can’t contain consecutive hyphens, apostrophes, or spaces. - Can’t contain a hyphen surrounded by spaces. - Can’t contain “ESQ”, “JNR”, “JP”, “MHA”, “MHR”, “MLA”, “MLC”, “MP”, “QC”, “SNR”, “MR”, “MRS”, “MISS”, “MS”, “Exec for”, “Rep for” or “Trustee for” at the beginning of the field with a space, within the field surrounded by a space, at the end of the field preceded by a space, or alone in the field. |
| `seller_birth_date` | Missing birth date | The seller birth date must be provided for individual sellers. |
| Invalid birth date | The seller birth date must be in the format YYYY-MM-DD and must not be a future date. For **NL only**, the date of birth must be between 1900 and the current year inclusive. |
| `tin` | Missing TIN | ABN must be provided for individuals when the transaction activity is ride sourcing. |
| Invalid format | ABN is an 11 digit number. |
| Exactly one ABN or one foreign TIN must be provided | For entity sellers, ABN must be provided if a foreign (non-AU) TIN is blank. If a foreign TIN is provided, leave ABN blank. |
| `other_tins_and_issued_by_country_codes_and_unknown` | Exactly one ABN or one foreign TIN must be provided | For entity sellers, ABN must be provided if a foreign (non-AU) TIN is blank. If a foreign TIN is provided, leave ABN blank. |
| other_tins_and_issued_by_country_codes_and_unknown.tin | Missing field | If any TIN related information is provided, TIN can’t be blank. |
| Field length exceeds 200 | If provided, TIN must not exceed 200 characters |
| other_tins_and_issued_by_country_codes_and_unknown.tin_issued_by_country_code | Missing field | If any TIN related information is provided, the TIN issued by country code can’t be blank. |
| Invalid country code | If provided, the TIN issued by country code must be a valid ISO3166 2-digit country code. |
| Foreign TIN country can’t be Australia | If provided, the TIN issued by country code must not be AU. |
| `registered_business_name` | Missing business name | Registered business name (organization name) must be provided by entity sellers. |
| Field length exceeds 200 | The registered business name can’t be more than 200 characters. |
| Invalid format | You can include alphanumeric characters, spaces, and specific punctuation marks and symbols (for example, periods, commas, question marks, exclamation points, and so on). You can’t include a hyphen surrounding by spaces. |
| `trading_name` | Field length exceeds 200 | The trading name can’t be more than 200 characters. |
| Invalid format | Provide at least one alphabetical or numerical character. Don’t provide hyphens surrounded by spaces, repeated hyphens, apostrophes, or spaces, or “P/L.” Additionally, this field can’t start with “T/A” and end with “Pship,” “P’ship,” or “P/Ship,” nor can it end with “T/A,” “T/A P’ship,” “T/A Pship,” “T/A P/Ship,” or “T/A Partnership.” |
| `address_line_1` | Missing address line 1 | Address line 1 must be provided |
| Field length exceeds 50 | The address line 1 can’t be more than 50 characters. |
| Invalid format | The only acceptable “care of” reference is “C/-”. At least one alphabetic character must be present. Alphanumeric characters, spaces, or common punctuation are allowed. “Unknown” can’t be used. |
| Care of reference on line 1 requires street address on line 2 | When address line 1 contains a “care of” reference, address line 2 should contain the street address. If a “care of” reference is on address line 1, it must be followed by a name and address line 2 must contain the street address. |
| `address_line_2` | Field length exceeds 50 | The address line 2 can’t be more than 50 characters. |
| Invalid format | Address line 2 field can’t contain a “care of” reference. At least one alphabetic character must be present. Alphanumeric characters, spaces, or common punctuation are allowed. “Unknown” can’t be used. |
| Care of reference on line 1 requires street address on line 2 | When address line 1 contains a “care of” reference, address line 2 needs to contain the street address. If a “care of” reference is on address line 1, it must be followed by a name then address line 2 must contain the street address. |
| `address_city` | Missing city in address | Address city must be provided. |
| Field length exceeds 60 | The city can’t be more than 60 characters. |
| Invalid format | The suburb, town or locality can’t contain a state code or “UNKNOWN”. For an Australian address, the suburb, town, or locality can’t contain numeric characters. |
| `address_region` | Field length exceeds 40 | The region can’t be more than 40 characters. |
| Invalid format | For an Australian address,the state or territory must be one of: ACT, NSW, NT, QLD, SA, VIC, WA, TAS. |
| `address_postal_code` | Missing postal code | For an Australian address, the postal code must be provided. |
| Field length exceeds 20 | The postal code can’t be more than 20 characters. |
| Invalid format | For an Australian address, the postcode must be in the range of ‘0200-9999’. |
| `address_country` | Missing country | The address country must be provided. |
| Invalid country code | Country code must be a valid ISO3166 2-digit country code. |
| `seller_mobile_phone_number` | Missing phone number | Mobile phone number must be provided. |
| Field length exceeds 16 | The phone number can’t be more than 16 characters. |
| Invalid format | The phone number can only include letters, numbers, and spaces. |
| `seller_email` | Missing email | Email must be provided. |
| Field length exceeds 200 | Email must not exceed 200 characters. |
| Invalid format | Email must be valid. |
| `financial_accounts` | More than five domestic financial accounts | A maximum of five domestic bank accounts can be provided. |
| More than five international financial accounts | A maximum of five international bank accounts can be provided. |
| More than five online financial accounts | A maximum of five online accounts can be provided. |
| Missing field | At least one financial account must be provided. |
| Financial account reference missing | The financial account reference needs to be either a bank account number, international account identifier, or an online account identifier. |
| `financial_accounts.account_holder_name` | Missing field | When a domestic bank account or an international bank account is provided, the account holder name must be provided. |
| Field length exceeds 32 | When a domestic bank account or an international bank account is provided, the account holder name can’t exceed 32 characters. |
| `financial_accounts.routing_number` | Missing field | When a domestic bank account or an international bank account is provided, a routing number must be provided. |
| Invalid format | When a domestic bank account is provided, the routing number must be 6 digits. When an international bank account is provided, the routing number can only contain letters, numbers, spaces, and hyphens. |
| Field length exceeds 20 | When an international bank account is provided, the routing number can’t exceed 20 characters. |
| `financial_accounts.account_identifier` | Missing field | When a domestic bank account, an international bank account, or an online account is provided, the account identifier must be provided. |
| Field length exceeds 9 | When a domestic bank account is provided, the account identifier can’t exceed 9 characters. |
| InvalidFormat | When a domestic bank account is provided, the account identifier can only contain letters, numbers, spaces, and hyphens. |
| Field length exceeds 200 | When an international bank account or online account is provided, the account identifier can’t exceed 200 characters. |
| `financial_accounts.provider` | Missing field | When an online account is provided, the online service provider must be provided. |
| Field length exceeds 32 | When an online account is provided, the online service provider can’t exceed 32 characters. |
| `au_other_gross_income_q1` | Missing transaction information | At least one transaction needs to be provided |
| `au_service_gross_income_q1` | Missing transaction information | At least one transaction needs to be provided |
| `au_ride_sourcing_gross_income_q1` | Missing transaction information | At least one transaction needs to be provided |
| `au_food_delivery_gross_income_q1` | Missing transaction information | At least one transaction needs to be provided |
| `au_movable_asset_gross_income_q1` | Missing transaction information | At least one transaction needs to be provided |
| `other_description` fields | Field length exceeds 50 | When an “other description” field is provided, it can’t exceed 50 characters. |
| InvalidFormat | When provided, it can only contain alphanumeric characters, spaces, and hyphens. |
| Missing field | A description must be provided if transaction activity code is `other`. If the transaction activity code is `movable asset`, then the registration number and state or territory of the movable asset must be provided. |
| `financial_account_reference` fields | Missing field | Financial account reference must be provided for each transaction. |
| Field length exceeds 200 | Financial account reference can’t exceed 200 characters |
| `sub_code` fields | Missing field | When transaction type is `movable asset` or `service`, a transaction sub code must be provided. |
| Invalid transaction activity sub code | The provided transaction sub code isn’t in the provided list. |
| `gross_income` fields | Numerical out of range | The amount in cents can’t exceed 13 digits. |
| `gst_amounts_in_income` fields | Numerical out of range | The amount in cents can’t exceed 13 digits. |
| `fees` fields | Numerical out of range | The amount in cents can’t exceed 13 digits. |
| `gst_amounts_in_fees` fields | Numerical out of range | The amount in cents can’t exceed 13 digits. |
| `number_of_activities` | Integer out of range | Number of activities can’t be a negative number. |
