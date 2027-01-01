<!-- Source URL: https://developer.paypal.com/reference/locale-codes.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Locale codes
description: Look up the locale codes that PayPal supports for localizing
  checkout pages and setting regional display.
---

# Locale codes (/reference/locale-codes)



Localize PayPal checkout pages by passing a PayPal-supported locale code. Locale codes follow the [BCP-47](https://www.rfc-editor.org/rfc/rfc5646) standard for REST API parameters. Some locale codes use PayPal-specific cross-country identifiers, such as `fr_XC`, `es_XC`, and `zh_XC`, which represent generic regional variants.

## Localize checkout pages [#localize-checkout-pages]

Pass a locale code to PayPal to set the language and region of the buyer's checkout pages.

To determine the locale for the checkout page, PayPal uses the locale code and these other factors:

1. The shipping address country provided by the seller in the request.
2. The country taken from the locale code parameter passed by the seller.
3. The country of the currently logged-in user.
4. The seller's country.

When this information is not available, PayPal uses these default locales in this order:

1. `en_US`
2. `fr_XC`
3. `es_XC`
4. `zh_XC`

## Supported locale codes [#supported-locale-codes]

PayPal supports these locales:

| Region                     | Region code | Language support priority | Locale code | BCP-47 code for REST APIs |
| -------------------------- | ----------- | ------------------------- | ----------- | ------------------------- |
| Albania                    | `AL`        | 1                         | `en_US`     | `en-AL`                   |
| Algeria                    | `DZ`        | 1                         | `ar_EG`     | `ar-DZ`                   |
| Algeria                    | `DZ`        | 2                         | `en_US`     | `en-DZ`                   |
| Algeria                    | `DZ`        | 3                         | `fr_XC`     | `fr-DZ`                   |
| Algeria                    | `DZ`        | 4                         | `es_XC`     | `es-DZ`                   |
| Algeria                    | `DZ`        | 5                         | `zh_XC`     | `zh-DZ`                   |
| Andorra                    | `AD`        | 1                         | `en_US`     | `en-AD`                   |
| Andorra                    | `AD`        | 2                         | `fr_XC`     | `fr-AD`                   |
| Andorra                    | `AD`        | 3                         | `es_XC`     | `es-AD`                   |
| Andorra                    | `AD`        | 4                         | `zh_XC`     | `zh-AD`                   |
| Angola                     | `AO`        | 1                         | `en_US`     | `en-AO`                   |
| Angola                     | `AO`        | 2                         | `fr_XC`     | `fr-AO`                   |
| Angola                     | `AO`        | 3                         | `es_XC`     | `es-AO`                   |
| Angola                     | `AO`        | 4                         | `zh_XC`     | `zh-AO`                   |
| Anguilla                   | `AI`        | 1                         | `en_US`     | `en-AI`                   |
| Anguilla                   | `AI`        | 2                         | `fr_XC`     | `fr-AI`                   |
| Anguilla                   | `AI`        | 3                         | `es_XC`     | `es-AI`                   |
| Anguilla                   | `AI`        | 4                         | `zh_XC`     | `zh-AI`                   |
| Antigua and Barbuda        | `AG`        | 1                         | `en_US`     | `en-AG`                   |
| Antigua and Barbuda        | `AG`        | 2                         | `fr_XC`     | `fr-AG`                   |
| Antigua and Barbuda        | `AG`        | 3                         | `es_XC`     | `es-AG`                   |
| Antigua and Barbuda        | `AG`        | 4                         | `zh_XC`     | `zh-AG`                   |
| Argentina                  | `AR`        | 1                         | `es_XC`     | `es-AR`                   |
| Argentina                  | `AR`        | 2                         | `en_US`     | `en-AR`                   |
| Armenia                    | `AM`        | 1                         | `en_US`     | `en-AM`                   |
| Armenia                    | `AM`        | 2                         | `fr_XC`     | `fr-AM`                   |
| Armenia                    | `AM`        | 3                         | `es_XC`     | `es-AM`                   |
| Armenia                    | `AM`        | 4                         | `zh_XC`     | `zh-AM`                   |
| Aruba                      | `AW`        | 1                         | `en_US`     | `en-AW`                   |
| Aruba                      | `AW`        | 2                         | `fr_XC`     | `fr-AW`                   |
| Aruba                      | `AW`        | 3                         | `es_XC`     | `es-AW`                   |
| Aruba                      | `AW`        | 4                         | `zh_XC`     | `zh-AW`                   |
| Australia                  | `AU`        | 1                         | `en_AU`     | `en-AU`                   |
| Austria                    | `AT`        | 1                         | `de_DE`     | `de-AT`                   |
| Austria                    | `AT`        | 2                         | `en_US`     | `en-AT`                   |
| Azerbaijan                 | `AZ`        | 1                         | `en_US`     | `en-AZ`                   |
| Azerbaijan                 | `AZ`        | 2                         | `fr_XC`     | `fr-AZ`                   |
| Azerbaijan                 | `AZ`        | 3                         | `es_XC`     | `es-AZ`                   |
| Azerbaijan                 | `AZ`        | 4                         | `zh_XC`     | `zh-AZ`                   |
| Bahamas                    | `BS`        | 1                         | `en_US`     | `en-BS`                   |
| Bahamas                    | `BS`        | 2                         | `fr_XC`     | `fr-BS`                   |
| Bahamas                    | `BS`        | 3                         | `es_XC`     | `es-BS`                   |
| Bahamas                    | `BS`        | 4                         | `zh_XC`     | `zh-BS`                   |
| Bahrain                    | `BH`        | 1                         | `ar_EG`     | `ar-BH`                   |
| Bahrain                    | `BH`        | 2                         | `en_US`     | `en-BH`                   |
| Bahrain                    | `BH`        | 3                         | `fr_XC`     | `fr-BH`                   |
| Bahrain                    | `BH`        | 4                         | `es_XC`     | `es-BH`                   |
| Bahrain                    | `BH`        | 5                         | `zh_XC`     | `zh-BH`                   |
| Barbados                   | `BB`        | 1                         | `en_US`     | `en-BB`                   |
| Barbados                   | `BB`        | 2                         | `fr_XC`     | `fr-BB`                   |
| Barbados                   | `BB`        | 3                         | `es_XC`     | `es-BB`                   |
| Barbados                   | `BB`        | 4                         | `zh_XC`     | `zh-BB`                   |
| Belarus                    | `BY`        | 1                         | `en_US`     | `en-BY`                   |
| Belgium                    | `BE`        | 1                         | `en_US`     | `en-BE`                   |
| Belgium                    | `BE`        | 2                         | `nl_NL`     | `nl-BE`                   |
| Belgium                    | `BE`        | 3                         | `fr_FR`     | `fr-BE`                   |
| Belize                     | `BZ`        | 1                         | `es_XC`     | `es-BZ`                   |
| Belize                     | `BZ`        | 2                         | `en_US`     | `en-BZ`                   |
| Belize                     | `BZ`        | 3                         | `fr_XC`     | `fr-BZ`                   |
| Belize                     | `BZ`        | 4                         | `zh_XC`     | `zh-BZ`                   |
| Benin                      | `BJ`        | 1                         | `fr_XC`     | `fr-BJ`                   |
| Benin                      | `BJ`        | 2                         | `en_US`     | `en-BJ`                   |
| Benin                      | `BJ`        | 3                         | `es_XC`     | `es-BJ`                   |
| Benin                      | `BJ`        | 4                         | `zh_XC`     | `zh-BJ`                   |
| Bermuda                    | `BM`        | 1                         | `en_US`     | `en-BM`                   |
| Bermuda                    | `BM`        | 2                         | `fr_XC`     | `fr-BM`                   |
| Bermuda                    | `BM`        | 3                         | `es_XC`     | `es-BM`                   |
| Bermuda                    | `BM`        | 4                         | `zh_XC`     | `zh-BM`                   |
| Bhutan                     | `BT`        | 1                         | `en_US`     | `en-BT`                   |
| Bolivia                    | `BO`        | 1                         | `es_XC`     | `es-BO`                   |
| Bolivia                    | `BO`        | 2                         | `en_US`     | `en-BO`                   |
| Bolivia                    | `BO`        | 3                         | `fr_XC`     | `fr-BO`                   |
| Bolivia                    | `BO`        | 4                         | `zh_XC`     | `zh-BO`                   |
| Bosnia and Herzegovina     | `BA`        | 1                         | `en_US`     | `en-BA`                   |
| Botswana                   | `BW`        | 1                         | `en_US`     | `en-BW`                   |
| Botswana                   | `BW`        | 2                         | `fr_XC`     | `fr-BW`                   |
| Botswana                   | `BW`        | 3                         | `es_XC`     | `es-BW`                   |
| Botswana                   | `BW`        | 4                         | `zh_XC`     | `zh-BW`                   |
| Brazil                     | `BR`        | 1                         | `pt_BR`     | `pt-BR`                   |
| Brazil                     | `BR`        | 2                         | `en_US`     | `en-BR`                   |
| British Virgin Islands     | `VG`        | 1                         | `en_US`     | `en-VG`                   |
| British Virgin Islands     | `VG`        | 2                         | `fr_XC`     | `fr-VG`                   |
| British Virgin Islands     | `VG`        | 3                         | `es_XC`     | `es-VG`                   |
| British Virgin Islands     | `VG`        | 4                         | `zh_XC`     | `zh-VG`                   |
| Brunei                     | `BN`        | 1                         | `en_US`     | `en-BN`                   |
| Bulgaria                   | `BG`        | 1                         | `en_US`     | `en-BG`                   |
| Burkina Faso               | `BF`        | 1                         | `fr_XC`     | `fr-BF`                   |
| Burkina Faso               | `BF`        | 2                         | `en_US`     | `en-BF`                   |
| Burkina Faso               | `BF`        | 3                         | `es_XC`     | `es-BF`                   |
| Burkina Faso               | `BF`        | 4                         | `zh_XC`     | `zh-BF`                   |
| Burundi                    | `BI`        | 1                         | `fr_XC`     | `fr-BI`                   |
| Burundi                    | `BI`        | 2                         | `en_US`     | `en-BI`                   |
| Burundi                    | `BI`        | 3                         | `es_XC`     | `es-BI`                   |
| Burundi                    | `BI`        | 4                         | `zh_XC`     | `zh-BI`                   |
| Cambodia                   | `KH`        | 1                         | `en_US`     | `en-KH`                   |
| Cameroon                   | `CM`        | 1                         | `fr_XC`     | `fr-CM`                   |
| Cameroon                   | `CM`        | 2                         | `en_US`     | `en-CM`                   |
| Canada                     | `CA`        | 1                         | `en_US`     | `en-CA`                   |
| Canada                     | `CA`        | 2                         | `fr_CA`     | `fr-CA`                   |
| Cape Verde                 | `CV`        | 1                         | `en_US`     | `en-CV`                   |
| Cape Verde                 | `CV`        | 2                         | `fr_XC`     | `fr-CV`                   |
| Cape Verde                 | `CV`        | 3                         | `es_XC`     | `es-CV`                   |
| Cape Verde                 | `CV`        | 4                         | `zh_XC`     | `zh-CV`                   |
| Cayman Islands             | `KY`        | 1                         | `en_US`     | `en-KY`                   |
| Cayman Islands             | `KY`        | 2                         | `fr_XC`     | `fr-KY`                   |
| Cayman Islands             | `KY`        | 3                         | `es_XC`     | `es-KY`                   |
| Cayman Islands             | `KY`        | 4                         | `zh_XC`     | `zh-KY`                   |
| Chad                       | `TD`        | 1                         | `fr_XC`     | `fr-TD`                   |
| Chad                       | `TD`        | 2                         | `en_US`     | `en-TD`                   |
| Chad                       | `TD`        | 3                         | `es_XC`     | `es-TD`                   |
| Chad                       | `TD`        | 4                         | `zh_XC`     | `zh-TD`                   |
| Chile                      | `CL`        | 1                         | `es_XC`     | `es-CL`                   |
| Chile                      | `CL`        | 2                         | `en_US`     | `en-CL`                   |
| Chile                      | `CL`        | 3                         | `fr_XC`     | `fr-CL`                   |
| Chile                      | `CL`        | 4                         | `zh_XC`     | `zh-CL`                   |
| China                      | `CN`        | 1                         | `zh_CN`     | `zh-CN`                   |
| China Worldwide            | `C2`        | 1                         | `zh_XC`     | `zh-CN`                   |
| China Worldwide            | `C2`        | 2                         | `en_US`     | `en-CN`                   |
| Colombia                   | `CO`        | 1                         | `es_XC`     | `es-CO`                   |
| Colombia                   | `CO`        | 2                         | `en_US`     | `en-CO`                   |
| Colombia                   | `CO`        | 3                         | `fr_XC`     | `fr-CO`                   |
| Colombia                   | `CO`        | 4                         | `zh_XC`     | `zh-CO`                   |
| Comoros                    | `KM`        | 1                         | `fr_XC`     | `fr-KM`                   |
| Comoros                    | `KM`        | 2                         | `en_US`     | `en-KM`                   |
| Comoros                    | `KM`        | 3                         | `es_XC`     | `es-KM`                   |
| Comoros                    | `KM`        | 4                         | `zh_XC`     | `zh-KM`                   |
| Congo - Brazzaville        | `CG`        | 1                         | `en_US`     | `en-CG`                   |
| Congo - Brazzaville        | `CG`        | 2                         | `fr_XC`     | `fr-CG`                   |
| Congo - Brazzaville        | `CG`        | 3                         | `es_XC`     | `es-CG`                   |
| Congo - Brazzaville        | `CG`        | 4                         | `zh_XC`     | `zh-CG`                   |
| Congo - Kinshasa           | `CD`        | 1                         | `fr_XC`     | `fr-CD`                   |
| Congo - Kinshasa           | `CD`        | 2                         | `en_US`     | `en-CD`                   |
| Congo - Kinshasa           | `CD`        | 3                         | `es_XC`     | `es-CD`                   |
| Congo - Kinshasa           | `CD`        | 4                         | `zh_XC`     | `zh-CD`                   |
| Cook Islands               | `CK`        | 1                         | `en_US`     | `en-CK`                   |
| Cook Islands               | `CK`        | 2                         | `fr_XC`     | `fr-CK`                   |
| Cook Islands               | `CK`        | 3                         | `es_XC`     | `es-CK`                   |
| Cook Islands               | `CK`        | 4                         | `zh_XC`     | `zh-CK`                   |
| Costa Rica                 | `CR`        | 1                         | `es_XC`     | `es-CR`                   |
| Costa Rica                 | `CR`        | 2                         | `en_US`     | `en-CR`                   |
| Costa Rica                 | `CR`        | 3                         | `fr_XC`     | `fr-CR`                   |
| Costa Rica                 | `CR`        | 4                         | `zh_XC`     | `zh-CR`                   |
| Côte d'Ivoire              | `CI`        | 1                         | `fr_XC`     | `fr-CI`                   |
| Côte d'Ivoire              | `CI`        | 2                         | `en_US`     | `en-CI`                   |
| Croatia                    | `HR`        | 1                         | `en_US`     | `en-HR`                   |
| Cyprus                     | `CY`        | 1                         | `en_US`     | `en-CY`                   |
| Czech Republic             | `CZ`        | 1                         | `cs_CZ`     | `cs-CZ`                   |
| Czech Republic             | `CZ`        | 2                         | `en_US`     | `en-CZ`                   |
| Czech Republic             | `CZ`        | 3                         | `fr_XC`     | `fr-CZ`                   |
| Czech Republic             | `CZ`        | 4                         | `es_XC`     | `es-CZ`                   |
| Czech Republic             | `CZ`        | 5                         | `zh_XC`     | `zh-CZ`                   |
| Denmark                    | `DK`        | 1                         | `da_DK`     | `da-DK`                   |
| Denmark                    | `DK`        | 2                         | `en_US`     | `en-DK`                   |
| Djibouti                   | `DJ`        | 1                         | `fr_XC`     | `fr-DJ`                   |
| Djibouti                   | `DJ`        | 2                         | `en_US`     | `en-DJ`                   |
| Djibouti                   | `DJ`        | 3                         | `es_XC`     | `es-DJ`                   |
| Djibouti                   | `DJ`        | 4                         | `zh_XC`     | `zh-DJ`                   |
| Dominica                   | `DM`        | 1                         | `en_US`     | `en-DM`                   |
| Dominica                   | `DM`        | 2                         | `fr_XC`     | `fr-DM`                   |
| Dominica                   | `DM`        | 3                         | `es_XC`     | `es-DM`                   |
| Dominica                   | `DM`        | 4                         | `zh_XC`     | `zh-DM`                   |
| Dominican Republic         | `DO`        | 1                         | `es_XC`     | `es-DO`                   |
| Dominican Republic         | `DO`        | 2                         | `en_US`     | `en-DO`                   |
| Dominican Republic         | `DO`        | 3                         | `fr_XC`     | `fr-DO`                   |
| Dominican Republic         | `DO`        | 4                         | `zh_XC`     | `zh-DO`                   |
| Ecuador                    | `EC`        | 1                         | `es_XC`     | `es-EC`                   |
| Ecuador                    | `EC`        | 2                         | `en_US`     | `en-EC`                   |
| Ecuador                    | `EC`        | 3                         | `fr_XC`     | `fr-EC`                   |
| Ecuador                    | `EC`        | 4                         | `zh_XC`     | `zh-EC`                   |
| Egypt                      | `EG`        | 1                         | `ar_EG`     | `ar-EG`                   |
| Egypt                      | `EG`        | 2                         | `en_US`     | `en-EG`                   |
| Egypt                      | `EG`        | 3                         | `fr_XC`     | `fr-EG`                   |
| Egypt                      | `EG`        | 4                         | `es_XC`     | `es-EG`                   |
| Egypt                      | `EG`        | 5                         | `zh_XC`     | `zh-EG`                   |
| El Salvador                | `SV`        | 1                         | `es_XC`     | `es-SV`                   |
| El Salvador                | `SV`        | 2                         | `en_US`     | `en-SV`                   |
| El Salvador                | `SV`        | 3                         | `fr_XC`     | `fr-SV`                   |
| El Salvador                | `SV`        | 4                         | `zh_XC`     | `zh-SV`                   |
| Eritrea                    | `ER`        | 1                         | `en_US`     | `en-ER`                   |
| Eritrea                    | `ER`        | 2                         | `fr_XC`     | `fr-ER`                   |
| Eritrea                    | `ER`        | 3                         | `es_XC`     | `es-ER`                   |
| Eritrea                    | `ER`        | 4                         | `zh_XC`     | `zh-ER`                   |
| Estonia                    | `EE`        | 1                         | `en_US`     | `en-EE`                   |
| Estonia                    | `EE`        | 2                         | `ru_RU`     | `ru-EE`                   |
| Estonia                    | `EE`        | 3                         | `fr_XC`     | `fr-EE`                   |
| Estonia                    | `EE`        | 4                         | `es_XC`     | `es-EE`                   |
| Estonia                    | `EE`        | 5                         | `zh_XC`     | `zh-EE`                   |
| Ethiopia                   | `ET`        | 1                         | `en_US`     | `en-ET`                   |
| Ethiopia                   | `ET`        | 2                         | `fr_XC`     | `fr-ET`                   |
| Ethiopia                   | `ET`        | 3                         | `es_XC`     | `es-ET`                   |
| Ethiopia                   | `ET`        | 4                         | `zh_XC`     | `zh-ET`                   |
| Falkland Islands           | `FK`        | 1                         | `en_US`     | `en-FK`                   |
| Falkland Islands           | `FK`        | 2                         | `fr_XC`     | `fr-FK`                   |
| Falkland Islands           | `FK`        | 3                         | `es_XC`     | `es-FK`                   |
| Falkland Islands           | `FK`        | 4                         | `zh_XC`     | `zh-FK`                   |
| Faroe Islands              | `FO`        | 1                         | `da_DK`     | `da-FO`                   |
| Faroe Islands              | `FO`        | 2                         | `en_US`     | `en-FO`                   |
| Faroe Islands              | `FO`        | 3                         | `fr_XC`     | `fr-FO`                   |
| Faroe Islands              | `FO`        | 4                         | `es_XC`     | `es-FO`                   |
| Faroe Islands              | `FO`        | 5                         | `zh_XC`     | `zh-FO`                   |
| Fiji                       | `FJ`        | 1                         | `en_US`     | `en-FJ`                   |
| Fiji                       | `FJ`        | 2                         | `fr_XC`     | `fr-FJ`                   |
| Fiji                       | `FJ`        | 3                         | `es_XC`     | `es-FJ`                   |
| Fiji                       | `FJ`        | 4                         | `zh_XC`     | `zh-FJ`                   |
| Finland                    | `FI`        | 1                         | `fi_FI`     | `fi-FI`                   |
| Finland                    | `FI`        | 2                         | `en_US`     | `en-FI`                   |
| Finland                    | `FI`        | 3                         | `fr_XC`     | `fr-FI`                   |
| Finland                    | `FI`        | 4                         | `es_XC`     | `es-FI`                   |
| Finland                    | `FI`        | 5                         | `zh_XC`     | `zh-FI`                   |
| France                     | `FR`        | 1                         | `fr_FR`     | `fr-FR`                   |
| France                     | `FR`        | 2                         | `en_US`     | `en-FR`                   |
| French Guiana              | `GF`        | 1                         | `en_US`     | `en-GF`                   |
| French Guiana              | `GF`        | 2                         | `fr_XC`     | `fr-GF`                   |
| French Guiana              | `GF`        | 3                         | `es_XC`     | `es-GF`                   |
| French Guiana              | `GF`        | 4                         | `zh_XC`     | `zh-GF`                   |
| French Polynesia           | `PF`        | 1                         | `en_US`     | `en-PF`                   |
| French Polynesia           | `PF`        | 2                         | `fr_XC`     | `fr-PF`                   |
| French Polynesia           | `PF`        | 3                         | `es_XC`     | `es-PF`                   |
| French Polynesia           | `PF`        | 4                         | `zh_XC`     | `zh-PF`                   |
| Gabon                      | `GA`        | 1                         | `fr_XC`     | `fr-GA`                   |
| Gabon                      | `GA`        | 2                         | `en_US`     | `en-GA`                   |
| Gabon                      | `GA`        | 3                         | `es_XC`     | `es-GA`                   |
| Gabon                      | `GA`        | 4                         | `zh_XC`     | `zh-GA`                   |
| Gambia                     | `GM`        | 1                         | `en_US`     | `en-GM`                   |
| Gambia                     | `GM`        | 2                         | `fr_XC`     | `fr-GM`                   |
| Gambia                     | `GM`        | 3                         | `es_XC`     | `es-GM`                   |
| Gambia                     | `GM`        | 4                         | `zh_XC`     | `zh-GM`                   |
| Georgia                    | `GE`        | 1                         | `en_US`     | `en-GE`                   |
| Georgia                    | `GE`        | 2                         | `fr_XC`     | `fr-GE`                   |
| Georgia                    | `GE`        | 3                         | `es_XC`     | `es-GE`                   |
| Georgia                    | `GE`        | 4                         | `zh_XC`     | `zh-GE`                   |
| Germany                    | `DE`        | 1                         | `de_DE`     | `de-DE`                   |
| Germany                    | `DE`        | 2                         | `en_US`     | `en-DE`                   |
| Gibraltar                  | `GI`        | 1                         | `en_US`     | `en-GI`                   |
| Gibraltar                  | `GI`        | 2                         | `fr_XC`     | `fr-GI`                   |
| Gibraltar                  | `GI`        | 3                         | `es_XC`     | `es-GI`                   |
| Gibraltar                  | `GI`        | 4                         | `zh_XC`     | `zh-GI`                   |
| Greece                     | `GR`        | 1                         | `el_GR`     | `el-GR`                   |
| Greece                     | `GR`        | 2                         | `en_US`     | `en-GR`                   |
| Greece                     | `GR`        | 3                         | `fr_XC`     | `fr-GR`                   |
| Greece                     | `GR`        | 4                         | `es_XC`     | `es-GR`                   |
| Greece                     | `GR`        | 5                         | `zh_XC`     | `zh-GR`                   |
| Greenland                  | `GL`        | 1                         | `da_DK`     | `da-GL`                   |
| Greenland                  | `GL`        | 2                         | `en_US`     | `en-GL`                   |
| Greenland                  | `GL`        | 3                         | `fr_XC`     | `fr-GL`                   |
| Greenland                  | `GL`        | 4                         | `es_XC`     | `es-GL`                   |
| Greenland                  | `GL`        | 5                         | `zh_XC`     | `zh-GL`                   |
| Grenada                    | `GD`        | 1                         | `en_US`     | `en-GD`                   |
| Grenada                    | `GD`        | 2                         | `fr_XC`     | `fr-GD`                   |
| Grenada                    | `GD`        | 3                         | `es_XC`     | `es-GD`                   |
| Grenada                    | `GD`        | 4                         | `zh_XC`     | `zh-GD`                   |
| Guadeloupe                 | `GP`        | 1                         | `en_US`     | `en-GP`                   |
| Guadeloupe                 | `GP`        | 2                         | `fr_XC`     | `fr-GP`                   |
| Guadeloupe                 | `GP`        | 3                         | `es_XC`     | `es-GP`                   |
| Guadeloupe                 | `GP`        | 4                         | `zh_XC`     | `zh-GP`                   |
| Guatemala                  | `GT`        | 1                         | `es_XC`     | `es-GT`                   |
| Guatemala                  | `GT`        | 2                         | `en_US`     | `en-GT`                   |
| Guatemala                  | `GT`        | 3                         | `fr_XC`     | `fr-GT`                   |
| Guatemala                  | `GT`        | 4                         | `zh_XC`     | `zh-GT`                   |
| Guinea                     | `GN`        | 1                         | `fr_XC`     | `fr-GN`                   |
| Guinea                     | `GN`        | 2                         | `en_US`     | `en-GN`                   |
| Guinea                     | `GN`        | 3                         | `es_XC`     | `es-GN`                   |
| Guinea                     | `GN`        | 4                         | `zh_XC`     | `zh-GN`                   |
| Guinea-Bissau              | `GW`        | 1                         | `en_US`     | `en-GW`                   |
| Guinea-Bissau              | `GW`        | 2                         | `fr_XC`     | `fr-GW`                   |
| Guinea-Bissau              | `GW`        | 3                         | `es_XC`     | `es-GW`                   |
| Guinea-Bissau              | `GW`        | 4                         | `zh_XC`     | `zh-GW`                   |
| Guyana                     | `GY`        | 1                         | `en_US`     | `en-GY`                   |
| Guyana                     | `GY`        | 2                         | `fr_XC`     | `fr-GY`                   |
| Guyana                     | `GY`        | 3                         | `es_XC`     | `es-GY`                   |
| Guyana                     | `GY`        | 4                         | `zh_XC`     | `zh-GY`                   |
| Honduras                   | `HN`        | 1                         | `es_XC`     | `es-HN`                   |
| Honduras                   | `HN`        | 2                         | `en_US`     | `en-HN`                   |
| Honduras                   | `HN`        | 3                         | `fr_XC`     | `fr-HN`                   |
| Honduras                   | `HN`        | 4                         | `zh_XC`     | `zh-HN`                   |
| Hong Kong SAR China        | `HK`        | 1                         | `en_GB`     | `en-HK`                   |
| Hong Kong SAR China        | `HK`        | 2                         | `zh_HK`     | `zh-HK`                   |
| Hungary                    | `HU`        | 1                         | `hu_HU`     | `hu-HU`                   |
| Hungary                    | `HU`        | 2                         | `en_US`     | `en-HU`                   |
| Hungary                    | `HU`        | 3                         | `fr_XC`     | `fr-HU`                   |
| Hungary                    | `HU`        | 4                         | `es_XC`     | `es-HU`                   |
| Hungary                    | `HU`        | 5                         | `zh_XC`     | `zh-HU`                   |
| Iceland                    | `IS`        | 1                         | `en_US`     | `en-IS`                   |
| India                      | `IN`        | 1                         | `en_IN`     | `en-IN`                   |
| Indonesia                  | `ID`        | 1                         | `id_ID`     | `id-ID`                   |
| Indonesia                  | `ID`        | 2                         | `en_US`     | `en-ID`                   |
| Ireland                    | `IE`        | 1                         | `en_US`     | `en-IE`                   |
| Ireland                    | `IE`        | 2                         | `fr_XC`     | `fr-IE`                   |
| Ireland                    | `IE`        | 3                         | `es_XC`     | `es-IE`                   |
| Ireland                    | `IE`        | 4                         | `zh_XC`     | `zh-IE`                   |
| Israel                     | `IL`        | 1                         | `he_IL`     | `he-IL`                   |
| Israel                     | `IL`        | 2                         | `en_US`     | `en-IL`                   |
| Italy                      | `IT`        | 1                         | `it_IT`     | `it-IT`                   |
| Italy                      | `IT`        | 2                         | `en_US`     | `en-IT`                   |
| Jamaica                    | `JM`        | 1                         | `es_XC`     | `es-JM`                   |
| Jamaica                    | `JM`        | 2                         | `en_US`     | `en-JM`                   |
| Jamaica                    | `JM`        | 3                         | `fr_XC`     | `fr-JM`                   |
| Jamaica                    | `JM`        | 4                         | `zh_XC`     | `zh-JM`                   |
| Japan                      | `JP`        | 1                         | `ja_JP`     | `ja-JP`                   |
| Japan                      | `JP`        | 2                         | `en_US`     | `en-JP`                   |
| Jordan                     | `JO`        | 1                         | `ar_EG`     | `ar-JO`                   |
| Jordan                     | `JO`        | 2                         | `en_US`     | `en-JO`                   |
| Jordan                     | `JO`        | 3                         | `fr_XC`     | `fr-JO`                   |
| Jordan                     | `JO`        | 4                         | `es_XC`     | `es-JO`                   |
| Jordan                     | `JO`        | 5                         | `zh_XC`     | `zh-JO`                   |
| Kazakhstan                 | `KZ`        | 1                         | `en_US`     | `en-KZ`                   |
| Kazakhstan                 | `KZ`        | 2                         | `fr_XC`     | `fr-KZ`                   |
| Kazakhstan                 | `KZ`        | 3                         | `es_XC`     | `es-KZ`                   |
| Kazakhstan                 | `KZ`        | 4                         | `zh_XC`     | `zh-KZ`                   |
| Kenya                      | `KE`        | 1                         | `en_US`     | `en-KE`                   |
| Kenya                      | `KE`        | 2                         | `fr_XC`     | `fr-KE`                   |
| Kenya                      | `KE`        | 3                         | `es_XC`     | `es-KE`                   |
| Kenya                      | `KE`        | 4                         | `zh_XC`     | `zh-KE`                   |
| Kiribati                   | `KI`        | 1                         | `en_US`     | `en-KI`                   |
| Kiribati                   | `KI`        | 2                         | `fr_XC`     | `fr-KI`                   |
| Kiribati                   | `KI`        | 3                         | `es_XC`     | `es-KI`                   |
| Kiribati                   | `KI`        | 4                         | `zh_XC`     | `zh-KI`                   |
| Kuwait                     | `KW`        | 1                         | `ar_EG`     | `ar-KW`                   |
| Kuwait                     | `KW`        | 2                         | `en_US`     | `en-KW`                   |
| Kuwait                     | `KW`        | 3                         | `fr_XC`     | `fr-KW`                   |
| Kuwait                     | `KW`        | 4                         | `es_XC`     | `es-KW`                   |
| Kuwait                     | `KW`        | 5                         | `zh_XC`     | `zh-KW`                   |
| Kyrgyzstan                 | `KG`        | 1                         | `en_US`     | `en-KG`                   |
| Kyrgyzstan                 | `KG`        | 2                         | `fr_XC`     | `fr-KG`                   |
| Kyrgyzstan                 | `KG`        | 3                         | `es_XC`     | `es-KG`                   |
| Kyrgyzstan                 | `KG`        | 4                         | `zh_XC`     | `zh-KG`                   |
| Laos                       | `LA`        | 1                         | `en_US`     | `en-LA`                   |
| Latvia                     | `LV`        | 1                         | `en_US`     | `en-LV`                   |
| Latvia                     | `LV`        | 2                         | `ru_RU`     | `ru-LV`                   |
| Latvia                     | `LV`        | 3                         | `fr_XC`     | `fr-LV`                   |
| Latvia                     | `LV`        | 4                         | `es_XC`     | `es-LV`                   |
| Latvia                     | `LV`        | 5                         | `zh_XC`     | `zh-LV`                   |
| Lesotho                    | `LS`        | 1                         | `en_US`     | `en-LS`                   |
| Lesotho                    | `LS`        | 2                         | `fr_XC`     | `fr-LS`                   |
| Lesotho                    | `LS`        | 3                         | `es_XC`     | `es-LS`                   |
| Lesotho                    | `LS`        | 4                         | `zh_XC`     | `zh-LS`                   |
| Liechtenstein              | `LI`        | 1                         | `en_US`     | `en-LI`                   |
| Liechtenstein              | `LI`        | 2                         | `fr_XC`     | `fr-LI`                   |
| Liechtenstein              | `LI`        | 3                         | `es_XC`     | `es-LI`                   |
| Liechtenstein              | `LI`        | 4                         | `zh_XC`     | `zh-LI`                   |
| Lithuania                  | `LT`        | 1                         | `en_US`     | `en-LT`                   |
| Lithuania                  | `LT`        | 2                         | `ru_RU`     | `ru-LT`                   |
| Lithuania                  | `LT`        | 3                         | `fr_XC`     | `fr-LT`                   |
| Lithuania                  | `LT`        | 4                         | `es_XC`     | `es-LT`                   |
| Lithuania                  | `LT`        | 5                         | `zh_XC`     | `zh-LT`                   |
| Luxembourg                 | `LU`        | 1                         | `en_US`     | `en-LU`                   |
| Luxembourg                 | `LU`        | 2                         | `de_DE`     | `de-LU`                   |
| Luxembourg                 | `LU`        | 3                         | `fr_XC`     | `fr-LU`                   |
| Luxembourg                 | `LU`        | 4                         | `es_XC`     | `es-LU`                   |
| Luxembourg                 | `LU`        | 5                         | `zh_XC`     | `zh-LU`                   |
| Macedonia                  | `MK`        | 1                         | `en_US`     | `en-MK`                   |
| Madagascar                 | `MG`        | 1                         | `en_US`     | `en-MG`                   |
| Madagascar                 | `MG`        | 2                         | `fr_XC`     | `fr-MG`                   |
| Madagascar                 | `MG`        | 3                         | `es_XC`     | `es-MG`                   |
| Madagascar                 | `MG`        | 4                         | `zh_XC`     | `zh-MG`                   |
| Malawi                     | `MW`        | 1                         | `en_US`     | `en-MW`                   |
| Malawi                     | `MW`        | 2                         | `fr_XC`     | `fr-MW`                   |
| Malawi                     | `MW`        | 3                         | `es_XC`     | `es-MW`                   |
| Malawi                     | `MW`        | 4                         | `zh_XC`     | `zh-MW`                   |
| Malaysia                   | `MY`        | 1                         | `en_US`     | `en-MY`                   |
| Maldives                   | `MV`        | 1                         | `en_US`     | `en-MV`                   |
| Mali                       | `ML`        | 1                         | `fr_XC`     | `fr-ML`                   |
| Mali                       | `ML`        | 2                         | `en_US`     | `en-ML`                   |
| Mali                       | `ML`        | 3                         | `es_XC`     | `es-ML`                   |
| Mali                       | `ML`        | 4                         | `zh_XC`     | `zh-ML`                   |
| Malta                      | `MT`        | 1                         | `en_US`     | `en-MT`                   |
| Marshall Islands           | `MH`        | 1                         | `en_US`     | `en-MH`                   |
| Marshall Islands           | `MH`        | 2                         | `fr_XC`     | `fr-MH`                   |
| Marshall Islands           | `MH`        | 3                         | `es_XC`     | `es-MH`                   |
| Marshall Islands           | `MH`        | 4                         | `zh_XC`     | `zh-MH`                   |
| Martinique                 | `MQ`        | 1                         | `en_US`     | `en-MQ`                   |
| Martinique                 | `MQ`        | 2                         | `fr_XC`     | `fr-MQ`                   |
| Martinique                 | `MQ`        | 3                         | `es_XC`     | `es-MQ`                   |
| Martinique                 | `MQ`        | 4                         | `zh_XC`     | `zh-MQ`                   |
| Mauritania                 | `MR`        | 1                         | `en_US`     | `en-MR`                   |
| Mauritania                 | `MR`        | 2                         | `fr_XC`     | `fr-MR`                   |
| Mauritania                 | `MR`        | 3                         | `es_XC`     | `es-MR`                   |
| Mauritania                 | `MR`        | 4                         | `zh_XC`     | `zh-MR`                   |
| Mauritius                  | `MU`        | 1                         | `en_US`     | `en-MU`                   |
| Mauritius                  | `MU`        | 2                         | `fr_XC`     | `fr-MU`                   |
| Mauritius                  | `MU`        | 3                         | `es_XC`     | `es-MU`                   |
| Mauritius                  | `MU`        | 4                         | `zh_XC`     | `zh-MU`                   |
| Mayotte                    | `YT`        | 1                         | `en_US`     | `en-YT`                   |
| Mayotte                    | `YT`        | 2                         | `fr_XC`     | `fr-YT`                   |
| Mayotte                    | `YT`        | 3                         | `es_XC`     | `es-YT`                   |
| Mayotte                    | `YT`        | 4                         | `zh_XC`     | `zh-YT`                   |
| Mexico                     | `MX`        | 1                         | `es_XC`     | `es-MX`                   |
| Mexico                     | `MX`        | 2                         | `en_US`     | `en-MX`                   |
| Micronesia                 | `FM`        | 1                         | `en_US`     | `en-FM`                   |
| Moldova                    | `MD`        | 1                         | `en_US`     | `en-MD`                   |
| Monaco                     | `MC`        | 1                         | `fr_XC`     | `fr-MC`                   |
| Monaco                     | `MC`        | 2                         | `en_US`     | `en-MC`                   |
| Mongolia                   | `MN`        | 1                         | `en_US`     | `en-MN`                   |
| Montenegro                 | `ME`        | 1                         | `en_US`     | `en-ME`                   |
| Montserrat                 | `MS`        | 1                         | `en_US`     | `en-MS`                   |
| Montserrat                 | `MS`        | 2                         | `fr_XC`     | `fr-MS`                   |
| Montserrat                 | `MS`        | 3                         | `es_XC`     | `es-MS`                   |
| Montserrat                 | `MS`        | 4                         | `zh_XC`     | `zh-MS`                   |
| Morocco                    | `MA`        | 1                         | `ar_EG`     | `ar-MA`                   |
| Morocco                    | `MA`        | 2                         | `en_US`     | `en-MA`                   |
| Morocco                    | `MA`        | 3                         | `fr_XC`     | `fr-MA`                   |
| Morocco                    | `MA`        | 4                         | `es_XC`     | `es-MA`                   |
| Morocco                    | `MA`        | 5                         | `zh_XC`     | `zh-MA`                   |
| Mozambique                 | `MZ`        | 1                         | `en_US`     | `en-MZ`                   |
| Mozambique                 | `MZ`        | 2                         | `fr_XC`     | `fr-MZ`                   |
| Mozambique                 | `MZ`        | 3                         | `es_XC`     | `es-MZ`                   |
| Mozambique                 | `MZ`        | 4                         | `zh_XC`     | `zh-MZ`                   |
| Namibia                    | `NA`        | 1                         | `en_US`     | `en-NA`                   |
| Namibia                    | `NA`        | 2                         | `fr_XC`     | `fr-NA`                   |
| Namibia                    | `NA`        | 3                         | `es_XC`     | `es-NA`                   |
| Namibia                    | `NA`        | 4                         | `zh_XC`     | `zh-NA`                   |
| Nauru                      | `NR`        | 1                         | `en_US`     | `en-NR`                   |
| Nauru                      | `NR`        | 2                         | `fr_XC`     | `fr-NR`                   |
| Nauru                      | `NR`        | 3                         | `es_XC`     | `es-NR`                   |
| Nauru                      | `NR`        | 4                         | `zh_XC`     | `zh-NR`                   |
| Nepal                      | `NP`        | 1                         | `en_US`     | `en-NP`                   |
| Netherlands                | `NL`        | 1                         | `nl_NL`     | `nl-NL`                   |
| Netherlands                | `NL`        | 2                         | `en_US`     | `en-NL`                   |
| New Caledonia              | `NC`        | 1                         | `en_US`     | `en-NC`                   |
| New Caledonia              | `NC`        | 2                         | `fr_XC`     | `fr-NC`                   |
| New Caledonia              | `NC`        | 3                         | `es_XC`     | `es-NC`                   |
| New Caledonia              | `NC`        | 4                         | `zh_XC`     | `zh-NC`                   |
| New Zealand                | `NZ`        | 1                         | `en_US`     | `en-NZ`                   |
| New Zealand                | `NZ`        | 2                         | `fr_XC`     | `fr-NZ`                   |
| New Zealand                | `NZ`        | 3                         | `es_XC`     | `es-NZ`                   |
| New Zealand                | `NZ`        | 4                         | `zh_XC`     | `zh-NZ`                   |
| Nicaragua                  | `NI`        | 1                         | `es_XC`     | `es-NI`                   |
| Nicaragua                  | `NI`        | 2                         | `en_US`     | `en-NI`                   |
| Nicaragua                  | `NI`        | 3                         | `fr_XC`     | `fr-NI`                   |
| Nicaragua                  | `NI`        | 4                         | `zh_XC`     | `zh-NI`                   |
| Niger                      | `NE`        | 1                         | `fr_XC`     | `fr-NE`                   |
| Niger                      | `NE`        | 2                         | `en_US`     | `en-NE`                   |
| Niger                      | `NE`        | 3                         | `es_XC`     | `es-NE`                   |
| Niger                      | `NE`        | 4                         | `zh_XC`     | `zh-NE`                   |
| Nigeria                    | `NG`        | 1                         | `en_US`     | `en-NG`                   |
| Niue                       | `NU`        | 1                         | `en_US`     | `en-NU`                   |
| Niue                       | `NU`        | 2                         | `fr_XC`     | `fr-NU`                   |
| Niue                       | `NU`        | 3                         | `es_XC`     | `es-NU`                   |
| Niue                       | `NU`        | 4                         | `zh_XC`     | `zh-NU`                   |
| Norfolk Island             | `NF`        | 1                         | `en_US`     | `en-NF`                   |
| Norfolk Island             | `NF`        | 2                         | `fr_XC`     | `fr-NF`                   |
| Norfolk Island             | `NF`        | 3                         | `es_XC`     | `es-NF`                   |
| Norfolk Island             | `NF`        | 4                         | `zh_XC`     | `zh-NF`                   |
| Norway                     | `NO`        | 1                         | `no_NO`     | `no-NO`                   |
| Norway                     | `NO`        | 2                         | `en_US`     | `en-NO`                   |
| Oman                       | `OM`        | 1                         | `ar_EG`     | `ar-OM`                   |
| Oman                       | `OM`        | 2                         | `en_US`     | `en-OM`                   |
| Oman                       | `OM`        | 3                         | `fr_XC`     | `fr-OM`                   |
| Oman                       | `OM`        | 4                         | `es_XC`     | `es-OM`                   |
| Oman                       | `OM`        | 5                         | `zh_XC`     | `zh-OM`                   |
| Palau                      | `PW`        | 1                         | `en_US`     | `en-PW`                   |
| Palau                      | `PW`        | 2                         | `fr_XC`     | `fr-PW`                   |
| Palau                      | `PW`        | 3                         | `es_XC`     | `es-PW`                   |
| Palau                      | `PW`        | 4                         | `zh_XC`     | `zh-PW`                   |
| Panama                     | `PA`        | 1                         | `es_XC`     | `es-PA`                   |
| Panama                     | `PA`        | 2                         | `en_US`     | `en-PA`                   |
| Panama                     | `PA`        | 3                         | `fr_XC`     | `fr-PA`                   |
| Panama                     | `PA`        | 4                         | `zh_XC`     | `zh-PA`                   |
| Papua New Guinea           | `PG`        | 1                         | `en_US`     | `en-PG`                   |
| Papua New Guinea           | `PG`        | 2                         | `fr_XC`     | `fr-PG`                   |
| Papua New Guinea           | `PG`        | 3                         | `es_XC`     | `es-PG`                   |
| Papua New Guinea           | `PG`        | 4                         | `zh_XC`     | `zh-PG`                   |
| Paraguay                   | `PY`        | 1                         | `es_XC`     | `es-PY`                   |
| Paraguay                   | `PY`        | 2                         | `en_US`     | `en-PY`                   |
| Peru                       | `PE`        | 1                         | `es_XC`     | `es-PE`                   |
| Peru                       | `PE`        | 2                         | `en_US`     | `en-PE`                   |
| Peru                       | `PE`        | 3                         | `fr_XC`     | `fr-PE`                   |
| Peru                       | `PE`        | 4                         | `zh_XC`     | `zh-PE`                   |
| Philippines                | `PH`        | 1                         | `en_US`     | `en-PH`                   |
| Pitcairn Islands           | `PN`        | 1                         | `en_US`     | `en-PN`                   |
| Pitcairn Islands           | `PN`        | 2                         | `fr_XC`     | `fr-PN`                   |
| Pitcairn Islands           | `PN`        | 3                         | `es_XC`     | `es-PN`                   |
| Pitcairn Islands           | `PN`        | 4                         | `zh_XC`     | `zh-PN`                   |
| Poland                     | `PL`        | 1                         | `pl_PL`     | `pl-PL`                   |
| Poland                     | `PL`        | 2                         | `en_US`     | `en-PL`                   |
| Portugal                   | `PT`        | 1                         | `pt_PT`     | `pt-PT`                   |
| Portugal                   | `PT`        | 2                         | `en_US`     | `en-PT`                   |
| Qatar                      | `QA`        | 1                         | `en_US`     | `en-QA`                   |
| Qatar                      | `QA`        | 2                         | `fr_XC`     | `fr-QA`                   |
| Qatar                      | `QA`        | 3                         | `es_XC`     | `es-QA`                   |
| Qatar                      | `QA`        | 4                         | `zh_XC`     | `zh-QA`                   |
| Qatar                      | `QA`        | 5                         | `ar_EG`     | `ar-QA`                   |
| Réunion                    | `RE`        | 1                         | `en_US`     | `en-RE`                   |
| Réunion                    | `RE`        | 2                         | `fr_XC`     | `fr-RE`                   |
| Réunion                    | `RE`        | 3                         | `es_XC`     | `es-RE`                   |
| Réunion                    | `RE`        | 4                         | `zh_XC`     | `zh-RE`                   |
| Romania                    | `RO`        | 1                         | `en_US`     | `en-RO`                   |
| Romania                    | `RO`        | 2                         | `fr_XC`     | `fr-RO`                   |
| Romania                    | `RO`        | 3                         | `es_XC`     | `es-RO`                   |
| Romania                    | `RO`        | 4                         | `zh_XC`     | `zh-RO`                   |
| Russia                     | `RU`        | 1                         | `ru_RU`     | `ru-RU`                   |
| Russia                     | `RU`        | 2                         | `en_US`     | `en-RU`                   |
| Rwanda                     | `RW`        | 1                         | `fr_XC`     | `fr-RW`                   |
| Rwanda                     | `RW`        | 2                         | `en_US`     | `en-RW`                   |
| Rwanda                     | `RW`        | 3                         | `es_XC`     | `es-RW`                   |
| Rwanda                     | `RW`        | 4                         | `zh_XC`     | `zh-RW`                   |
| Samoa                      | `WS`        | 1                         | `en_US`     | `en-WS`                   |
| San Marino                 | `SM`        | 1                         | `en_US`     | `en-SM`                   |
| San Marino                 | `SM`        | 2                         | `fr_XC`     | `fr-SM`                   |
| San Marino                 | `SM`        | 3                         | `es_XC`     | `es-SM`                   |
| San Marino                 | `SM`        | 4                         | `zh_XC`     | `zh-SM`                   |
| São Tomé and Príncipe      | `ST`        | 1                         | `en_US`     | `en-ST`                   |
| São Tomé and Príncipe      | `ST`        | 2                         | `fr_XC`     | `fr-ST`                   |
| São Tomé and Príncipe      | `ST`        | 3                         | `es_XC`     | `es-ST`                   |
| São Tomé and Príncipe      | `ST`        | 4                         | `zh_XC`     | `zh-ST`                   |
| Saudi Arabia               | `SA`        | 1                         | `ar_EG`     | `ar-SA`                   |
| Saudi Arabia               | `SA`        | 2                         | `en_US`     | `en-SA`                   |
| Saudi Arabia               | `SA`        | 3                         | `fr_XC`     | `fr-SA`                   |
| Saudi Arabia               | `SA`        | 4                         | `es_XC`     | `es-SA`                   |
| Saudi Arabia               | `SA`        | 5                         | `zh_XC`     | `zh-SA`                   |
| Senegal                    | `SN`        | 1                         | `fr_XC`     | `fr-SN`                   |
| Senegal                    | `SN`        | 2                         | `en_US`     | `en-SN`                   |
| Senegal                    | `SN`        | 3                         | `es_XC`     | `es-SN`                   |
| Senegal                    | `SN`        | 4                         | `zh_XC`     | `zh-SN`                   |
| Serbia                     | `RS`        | 1                         | `en_US`     | `en-RS`                   |
| Serbia                     | `RS`        | 2                         | `fr_XC`     | `fr-RS`                   |
| Serbia                     | `RS`        | 3                         | `es_XC`     | `es-RS`                   |
| Serbia                     | `RS`        | 4                         | `zh_XC`     | `zh-RS`                   |
| Seychelles                 | `SC`        | 1                         | `fr_XC`     | `fr-SC`                   |
| Seychelles                 | `SC`        | 2                         | `en_US`     | `en-SC`                   |
| Seychelles                 | `SC`        | 3                         | `es_XC`     | `es-SC`                   |
| Seychelles                 | `SC`        | 4                         | `zh_XC`     | `zh-SC`                   |
| Sierra Leone               | `SL`        | 1                         | `en_US`     | `en-SL`                   |
| Sierra Leone               | `SL`        | 2                         | `fr_XC`     | `fr-SL`                   |
| Sierra Leone               | `SL`        | 3                         | `es_XC`     | `es-SL`                   |
| Sierra Leone               | `SL`        | 4                         | `zh_XC`     | `zh-SL`                   |
| Singapore                  | `SG`        | 1                         | `en_GB`     | `en-SG`                   |
| Slovakia                   | `SK`        | 1                         | `sk_SK`     | `sk-SK`                   |
| Slovakia                   | `SK`        | 2                         | `en_US`     | `en-SK`                   |
| Slovakia                   | `SK`        | 3                         | `fr_XC`     | `fr-SK`                   |
| Slovakia                   | `SK`        | 4                         | `es_XC`     | `es-SK`                   |
| Slovakia                   | `SK`        | 5                         | `zh_XC`     | `zh-SK`                   |
| Slovenia                   | `SI`        | 1                         | `en_US`     | `en-SI`                   |
| Slovenia                   | `SI`        | 2                         | `fr_XC`     | `fr-SI`                   |
| Slovenia                   | `SI`        | 3                         | `es_XC`     | `es-SI`                   |
| Slovenia                   | `SI`        | 4                         | `zh_XC`     | `zh-SI`                   |
| Solomon Islands            | `SB`        | 1                         | `en_US`     | `en-SB`                   |
| Solomon Islands            | `SB`        | 2                         | `fr_XC`     | `fr-SB`                   |
| Solomon Islands            | `SB`        | 3                         | `es_XC`     | `es-SB`                   |
| Solomon Islands            | `SB`        | 4                         | `zh_XC`     | `zh-SB`                   |
| Somalia                    | `SO`        | 1                         | `en_US`     | `en-SO`                   |
| Somalia                    | `SO`        | 2                         | `fr_XC`     | `fr-SO`                   |
| Somalia                    | `SO`        | 3                         | `es_XC`     | `es-SO`                   |
| Somalia                    | `SO`        | 4                         | `zh_XC`     | `zh-SO`                   |
| South Africa               | `ZA`        | 1                         | `en_US`     | `en-ZA`                   |
| South Africa               | `ZA`        | 2                         | `fr_XC`     | `fr-ZA`                   |
| South Africa               | `ZA`        | 3                         | `es_XC`     | `es-ZA`                   |
| South Africa               | `ZA`        | 4                         | `zh_XC`     | `zh-ZA`                   |
| South Korea                | `KR`        | 1                         | `ko_KR`     | `ko-KR`                   |
| South Korea                | `KR`        | 2                         | `en_US`     | `en-KR`                   |
| Spain                      | `ES`        | 1                         | `es_ES`     | `es-ES`                   |
| Spain                      | `ES`        | 2                         | `en_US`     | `en-ES`                   |
| Sri Lanka                  | `LK`        | 1                         | `en_US`     | `en-LK`                   |
| St. Helena                 | `SH`        | 1                         | `en_US`     | `en-SH`                   |
| St. Helena                 | `SH`        | 2                         | `fr_XC`     | `fr-SH`                   |
| St. Helena                 | `SH`        | 3                         | `es_XC`     | `es-SH`                   |
| St. Helena                 | `SH`        | 4                         | `zh_XC`     | `zh-SH`                   |
| St. Kitts and Nevis        | `KN`        | 1                         | `en_US`     | `en-KN`                   |
| St. Kitts and Nevis        | `KN`        | 2                         | `fr_XC`     | `fr-KN`                   |
| St. Kitts and Nevis        | `KN`        | 3                         | `es_XC`     | `es-KN`                   |
| St. Kitts and Nevis        | `KN`        | 4                         | `zh_XC`     | `zh-KN`                   |
| St. Lucia                  | `LC`        | 1                         | `en_US`     | `en-LC`                   |
| St. Lucia                  | `LC`        | 2                         | `fr_XC`     | `fr-LC`                   |
| St. Lucia                  | `LC`        | 3                         | `es_XC`     | `es-LC`                   |
| St. Lucia                  | `LC`        | 4                         | `zh_XC`     | `zh-LC`                   |
| St. Pierre and Miquelon    | `PM`        | 1                         | `en_US`     | `en-PM`                   |
| St. Pierre and Miquelon    | `PM`        | 2                         | `fr_XC`     | `fr-PM`                   |
| St. Pierre and Miquelon    | `PM`        | 3                         | `es_XC`     | `es-PM`                   |
| St. Pierre and Miquelon    | `PM`        | 4                         | `zh_XC`     | `zh-PM`                   |
| St. Vincent and Grenadines | `VC`        | 1                         | `en_US`     | `en-VC`                   |
| St. Vincent and Grenadines | `VC`        | 2                         | `fr_XC`     | `fr-VC`                   |
| St. Vincent and Grenadines | `VC`        | 3                         | `es_XC`     | `es-VC`                   |
| St. Vincent and Grenadines | `VC`        | 4                         | `zh_XC`     | `zh-VC`                   |
| Suriname                   | `SR`        | 1                         | `en_US`     | `en-SR`                   |
| Suriname                   | `SR`        | 2                         | `fr_XC`     | `fr-SR`                   |
| Suriname                   | `SR`        | 3                         | `es_XC`     | `es-SR`                   |
| Suriname                   | `SR`        | 4                         | `zh_XC`     | `zh-SR`                   |
| Svalbard and Jan Mayen     | `SJ`        | 1                         | `en_US`     | `en-SJ`                   |
| Svalbard and Jan Mayen     | `SJ`        | 2                         | `fr_XC`     | `fr-SJ`                   |
| Svalbard and Jan Mayen     | `SJ`        | 3                         | `es_XC`     | `es-SJ`                   |
| Svalbard and Jan Mayen     | `SJ`        | 4                         | `zh_XC`     | `zh-SJ`                   |
| Swaziland                  | `SZ`        | 1                         | `en_US`     | `en-SZ`                   |
| Swaziland                  | `SZ`        | 2                         | `fr_XC`     | `fr-SZ`                   |
| Swaziland                  | `SZ`        | 3                         | `es_XC`     | `es-SZ`                   |
| Swaziland                  | `SZ`        | 4                         | `zh_XC`     | `zh-SZ`                   |
| Sweden                     | `SE`        | 1                         | `sv_SE`     | `sv-SE`                   |
| Sweden                     | `SE`        | 2                         | `en_US`     | `en-SE`                   |
| Switzerland                | `CH`        | 1                         | `de_DE`     | `de-CH`                   |
| Switzerland                | `CH`        | 2                         | `fr_FR`     | `fr-CH`                   |
| Switzerland                | `CH`        | 3                         | `en_US`     | `en-CH`                   |
| Taiwan                     | `TW`        | 1                         | `zh_TW`     | `zh-TW`                   |
| Taiwan                     | `TW`        | 2                         | `en_US`     | `en-TW`                   |
| Tajikistan                 | `TJ`        | 1                         | `en_US`     | `en-TJ`                   |
| Tajikistan                 | `TJ`        | 2                         | `fr_XC`     | `fr-TJ`                   |
| Tajikistan                 | `TJ`        | 3                         | `es_XC`     | `es-TJ`                   |
| Tajikistan                 | `TJ`        | 4                         | `zh_XC`     | `zh-TJ`                   |
| Tanzania                   | `TZ`        | 1                         | `en_US`     | `en-TZ`                   |
| Tanzania                   | `TZ`        | 2                         | `fr_XC`     | `fr-TZ`                   |
| Tanzania                   | `TZ`        | 3                         | `es_XC`     | `es-TZ`                   |
| Tanzania                   | `TZ`        | 4                         | `zh_XC`     | `zh-TZ`                   |
| Thailand                   | `TH`        | 1                         | `th_TH`     | `th-TH`                   |
| Thailand                   | `TH`        | 2                         | `en_GB`     | `en-TH`                   |
| Togo                       | `TG`        | 1                         | `fr_XC`     | `fr-TG`                   |
| Togo                       | `TG`        | 2                         | `en_US`     | `en-TG`                   |
| Togo                       | `TG`        | 3                         | `es_XC`     | `es-TG`                   |
| Togo                       | `TG`        | 4                         | `zh_XC`     | `zh-TG`                   |
| Tonga                      | `TO`        | 1                         | `en_US`     | `en-TO`                   |
| Trinidad and Tobago        | `TT`        | 1                         | `en_US`     | `en-TT`                   |
| Trinidad and Tobago        | `TT`        | 2                         | `fr_XC`     | `fr-TT`                   |
| Trinidad and Tobago        | `TT`        | 3                         | `es_XC`     | `es-TT`                   |
| Trinidad and Tobago        | `TT`        | 4                         | `zh_XC`     | `zh-TT`                   |
| Tunisia                    | `TN`        | 1                         | `ar_EG`     | `ar-TN`                   |
| Tunisia                    | `TN`        | 2                         | `en_US`     | `en-TN`                   |
| Tunisia                    | `TN`        | 3                         | `fr_XC`     | `fr-TN`                   |
| Tunisia                    | `TN`        | 4                         | `es_XC`     | `es-TN`                   |
| Tunisia                    | `TN`        | 5                         | `zh_XC`     | `zh-TN`                   |
| Turkmenistan               | `TM`        | 1                         | `en_US`     | `en-TM`                   |
| Turkmenistan               | `TM`        | 2                         | `fr_XC`     | `fr-TM`                   |
| Turkmenistan               | `TM`        | 3                         | `es_XC`     | `es-TM`                   |
| Turkmenistan               | `TM`        | 4                         | `zh_XC`     | `zh-TM`                   |
| Turks and Caicos Islands   | `TC`        | 1                         | `en_US`     | `en-TC`                   |
| Turks and Caicos Islands   | `TC`        | 2                         | `fr_XC`     | `fr-TC`                   |
| Turks and Caicos Islands   | `TC`        | 3                         | `es_XC`     | `es-TC`                   |
| Turks and Caicos Islands   | `TC`        | 4                         | `zh_XC`     | `zh-TC`                   |
| Tuvalu                     | `TV`        | 1                         | `en_US`     | `en-TV`                   |
| Tuvalu                     | `TV`        | 2                         | `fr_XC`     | `fr-TV`                   |
| Tuvalu                     | `TV`        | 3                         | `es_XC`     | `es-TV`                   |
| Tuvalu                     | `TV`        | 4                         | `zh_XC`     | `zh-TV`                   |
| Uganda                     | `UG`        | 1                         | `en_US`     | `en-UG`                   |
| Uganda                     | `UG`        | 2                         | `fr_XC`     | `fr-UG`                   |
| Uganda                     | `UG`        | 3                         | `es_XC`     | `es-UG`                   |
| Uganda                     | `UG`        | 4                         | `zh_XC`     | `zh-UG`                   |
| Ukraine                    | `UA`        | 1                         | `en_US`     | `en-UA`                   |
| Ukraine                    | `UA`        | 2                         | `ru_RU`     | `ru-UA`                   |
| Ukraine                    | `UA`        | 3                         | `fr_XC`     | `fr-UA`                   |
| Ukraine                    | `UA`        | 4                         | `es_XC`     | `es-UA`                   |
| Ukraine                    | `UA`        | 5                         | `zh_XC`     | `zh-UA`                   |
| United Arab Emirates       | `AE`        | 1                         | `en_US`     | `en-AE`                   |
| United Arab Emirates       | `AE`        | 2                         | `fr_XC`     | `fr-AE`                   |
| United Arab Emirates       | `AE`        | 3                         | `es_XC`     | `es-AE`                   |
| United Arab Emirates       | `AE`        | 4                         | `zh_XC`     | `zh-AE`                   |
| United Arab Emirates       | `AE`        | 5                         | `ar_EG`     | `ar-AE`                   |
| United Kingdom             | `GB`        | 1                         | `en_GB`     | `en-GB`                   |
| United States              | `US`        | 1                         | `en_US`     | `en-US`                   |
| United States              | `US`        | 2                         | `fr_XC`     | `fr-US`                   |
| United States              | `US`        | 3                         | `es_XC`     | `es-US`                   |
| United States              | `US`        | 4                         | `zh_XC`     | `zh-US`                   |
| Uruguay                    | `UY`        | 1                         | `es_XC`     | `es-UY`                   |
| Uruguay                    | `UY`        | 2                         | `en_US`     | `en-UY`                   |
| Uruguay                    | `UY`        | 3                         | `fr_XC`     | `fr-UY`                   |
| Uruguay                    | `UY`        | 4                         | `zh_XC`     | `zh-UY`                   |
| Vanuatu                    | `VU`        | 1                         | `en_US`     | `en-VU`                   |
| Vanuatu                    | `VU`        | 2                         | `fr_XC`     | `fr-VU`                   |
| Vanuatu                    | `VU`        | 3                         | `es_XC`     | `es-VU`                   |
| Vanuatu                    | `VU`        | 4                         | `zh_XC`     | `zh-VU`                   |
| Vatican City               | `VA`        | 1                         | `en_US`     | `en-VA`                   |
| Vatican City               | `VA`        | 2                         | `fr_XC`     | `fr-VA`                   |
| Vatican City               | `VA`        | 3                         | `es_XC`     | `es-VA`                   |
| Vatican City               | `VA`        | 4                         | `zh_XC`     | `zh-VA`                   |
| Venezuela                  | `VE`        | 1                         | `es_XC`     | `es-VE`                   |
| Venezuela                  | `VE`        | 2                         | `en_US`     | `en-VE`                   |
| Venezuela                  | `VE`        | 3                         | `fr_XC`     | `fr-VE`                   |
| Venezuela                  | `VE`        | 4                         | `zh_XC`     | `zh-VE`                   |
| Vietnam                    | `VN`        | 1                         | `en_US`     | `en-VN`                   |
| Wallis and Futuna          | `WF`        | 1                         | `en_US`     | `en-WF`                   |
| Wallis and Futuna          | `WF`        | 2                         | `fr_XC`     | `fr-WF`                   |
| Wallis and Futuna          | `WF`        | 3                         | `es_XC`     | `es-WF`                   |
| Wallis and Futuna          | `WF`        | 4                         | `zh_XC`     | `zh-WF`                   |
| Yemen                      | `YE`        | 1                         | `ar_EG`     | `ar-YE`                   |
| Yemen                      | `YE`        | 2                         | `en_US`     | `en-YE`                   |
| Yemen                      | `YE`        | 3                         | `fr_XC`     | `fr-YE`                   |
| Yemen                      | `YE`        | 4                         | `es_XC`     | `es-YE`                   |
| Yemen                      | `YE`        | 5                         | `zh_XC`     | `zh-YE`                   |
| Zambia                     | `ZM`        | 1                         | `en_US`     | `en-ZM`                   |
| Zambia                     | `ZM`        | 2                         | `fr_XC`     | `fr-ZM`                   |
| Zambia                     | `ZM`        | 3                         | `es_XC`     | `es-ZM`                   |
| Zambia                     | `ZM`        | 4                         | `zh_XC`     | `zh-ZM`                   |
| Zimbabwe                   | `ZW`        | 1                         | `en_US`     | `en-ZW`                   |

## Related resources [#related-resources]

* For a list of countries that PayPal supports, see [Country codes](/reference/country-codes/).
* For a list of currencies that PayPal supports, see [Currency codes](/reference/currency-codes/).
