<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/integration-guide/payflow-link-migration.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: "Payflow Gateway: Payflow Link migration"
---

# Payflow Gateway: Payflow Link migration (/api/nvp-soap/payflow/integration-guide/payflow-link-migration)



If you are currently using the legacy Payflow Link HTML input tag integration and you would like to use the name-value pair integration, you will need to contact PayPal Merchant Technical Support to request your account to be upgraded to the new version of Payflow.

Before you request an upgrade, it is important that you understand the differences between the [Payflow Link legacy parameters and the equivalent Payflow parameters](#payflow-link-legacy-parameters-and-the-equivalent-payflow-parameters). Once you upgrade your account to the new version, your old legacy integration will still work. However, to take advantage of the new features we recommend that you update your Payflow Link integration and use equivalent Payflow Gateway parameters instead of the legacy Payflow Link HTML input tags.

## Migrating from a legacy Payflow Link integration [#migrating-from-a-legacy-payflow-link-integration]

The legacy Payflow Link integration is now deprecated. It is recommended that you upgrade the version of your Payflow Link account which allows you to perform a broader set of functions. This upgrade allows you to switch from using the legacy Payflow Link HTML input tag parameters to using Payflow parameters. The table below lists legacy Payflow Link parameters and their Payflow equivalents.

### Payflow Link legacy parameters and the equivalent Payflow parameters [#payflow-link-legacy-parameters-and-the-equivalent-payflow-parameters]

| Payflow Link Legacy Parameter | Payflow Parameter                       |
| ----------------------------- | --------------------------------------- |
| `ADDRESS`                     | `BILLTOSTREET`                          |
| `ADDRESSTOSHIP`               | `SHIPTOSTREET`                          |
| `AMOUNT`                      | `AMT`                                   |
| `AVSDATA`                     | `AVSADDR` and `AVSZIP`                  |
| `CARDNUM`                     | `ACCT`                                  |
| `CITY`                        | `BILLTOCITY`                            |
| `CITYTOSHIP`                  | `SHIPTOCITY`                            |
| `COUNTRY`                     | `BILLTOCOUNTRY`                         |
| `COUNTRYTOSHIP`               | `SHIPTOCOUNTRY`                         |
| `CSC`                         | `CVV2`                                  |
| `CSCMATCH`                    | `CVV2MATCH`                             |
| `DESCRIPTION`                 | N/A                                     |
| `EMAIL`                       | `BILLTOEMAIL`                           |
| `EMAILTOSHIP`                 | `SHIPTOEMAIL`                           |
| `FAX`                         | `BILLTOFAX`                             |
| `FAXTOSHIP`                   | `SHIPTOFAX`                             |
| `FIRSTNAME`                   | `BILLTOFIRSTNAME`                       |
| `INVOICE`                     | `INVNUM`                                |
| `LASTNAME`                    | `BILLTOLASTNAME`                        |
| `LOGIN`                       | `VENDOR`                                |
| `METHOD`                      | `TENDER`                                |
| `NAME`                        | `BILLTOFIRSTNAME`<br />`BILLTOLASTNAME` |
| `NAMETOSHIP`                  | `SHIPTOFIRSTNAME`<br />`SHIPTOLASTNAME` |
| `PHONE`                       | `BILLTOPHONENUM`                        |
| `PHONETOSHIP`                 | `SHIPTOPHONENUM`                        |
| `SHIPAMOUNT`                  | `FREIGHTAMT`                            |
| `STATE`                       | `BILLTOSTATE`                           |
| `STATETOSHIP`                 | `SHIPTOSTATE`                           |
| `TAX`                         | `TAXAMT`                                |
| `TYPE`                        | `TRXTYPE`                               |
| `ZIP`                         | `BILLTOZIP`                             |
| `ZIPTOSHIP`                   | `SHIPTOZIP`                             |
