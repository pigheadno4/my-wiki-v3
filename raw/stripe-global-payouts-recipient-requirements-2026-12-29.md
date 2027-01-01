<!-- Source URL: https://docs.stripe.com/global-payouts/recipient-requirements -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Recipient requirements

Learn the information required to onboard recipients, by country, business type, and payout method.

Requirements vary by your country, and by your recipient’s country, business type, and payout method.

### Supported countries and requirements 

When you create or update a recipient with the API, use its two-letter ISO 3166-1 alpha-2 country code for `identity.country`.

Currencies marked **(private preview)** are available through the API. To send payouts in those currencies, request access on [Supported recipient countries](https://docs.stripe.com/global-payouts/recipient-countries.md#available).

#### Sender country - United States

#### Recipient business type - Company

| Recipient country | Country code | Currency | Payout method | Required information |
| --- | --- | --- | --- | --- |
| Albania | `AL` | ALL | Wire | Email, company name, address |
| Algeria | `DZ` | DZD | Wire | Email, company name |
| Angola | `AO` | AOA | Wire | Email, company name, address (not a PO box), tax ID |
| Antigua and Barbuda | `AG` | XCD | Wire | Email, company name |
| Armenia | `AM` | AMD | Wire | Email, company name, address |
| Australia | `AU` | AUD | Local bank method | Email, company name, address (not a PO box) |
| Australia | `AU` | USD (private preview) | Wire | Email, company name, address (not a PO box) |
| Austria | `AT` | EUR | Local bank method | Email, company name |
| Azerbaijan | `AZ` | AZN | Wire | Email, company name, address (not a PO box) |
| Bahamas | `BS` | BSD | Wire | Email, company name, address (not a PO box) |
| Bahrain | `BH` | BHD | Wire | Email, company name, address |
| Bangladesh | `BD` | USD (private preview) | Wire | Email, company name, tax ID, phone number |
| Bangladesh | `BD` | BDT | Local bank method | Email, company name, address, tax ID |
| Bangladesh | `BD` | BDT | Wire | Email, company name, tax ID, phone number |
| Belgium | `BE` | EUR | Local bank method | Email, company name |
| Benin | `BJ` | XOF | Local bank method | Email, company name, address |
| Bhutan | `BT` | BTN | Wire | Email, company name, address, phone number |
| Bolivia | `BO` | BOB | Local bank method | Email, company name |
| Bolivia | `BO` | BOB | Wire | Email, company name, address (not a PO box) |
| Bosnia and Herzegovina | `BA` | BAM | Wire | Email, company name, address (not a PO box) |
| Botswana | `BW` | BWP | Wire | Email, company name |
| Brazil | `BR` | BRL | Pix | Email, company name |
| Brunei | `BN` | BND | Wire | Email, company name |
| Bulgaria | `BG` | EUR | Local bank method | Email, company name |
| Canada | `CA` | CAD | Local bank method | Email, company name, address |
| Canada | `CA` | USD (private preview) | Wire | Email, company name, address (not a PO box) |
| Chile | `CL` | CLP | Local bank method | Email, company name, tax ID |
| Chile | `CL` | CLP | Wire | Email, company name, address (not a PO box), tax ID, phone number |
| China | `CN` | USD (private preview) | Wire | Email, company name, address (not a PO box) |
| Costa Rica | `CR` | CRC | Local bank method | Email, ID, company name |
| Côte d’Ivoire | `CI` | XOF | Local bank method | Email, company name |
| Croatia | `HR` | EUR | Local bank method | Email, company name |
| Cyprus | `CY` | EUR | Local bank method | Email, company name |
| Czech Republic | `CZ` | EUR | Local bank method | Email, company name |
| Denmark | `DK` | DKK | Local bank method | Email, company name |
| Denmark | `DK` | USD (private preview) | Wire | Email, company name |
| Dominican Republic | `DO` | DOP | Local bank method | Email, company name, address (not a PO box), tax ID |
| Ecuador | `EC` | USD | Wire | Email, company name, address |
| Egypt | `EG` | EGP | Wire | Email, company name, address |
| El Salvador | `SV` | USD | Wire | Email, company name, address |
| Estonia | `EE` | EUR | Local bank method | Email, company name |
| Ethiopia | `ET` | ETB | Wire | Email, company name, address (not a PO box) |
| Finland | `FI` | EUR | Local bank method | Email, company name |
| Finland | `FI` | USD | Wire | Email, company name |
| France | `FR` | EUR | Local bank method | Email, company name |
| France | `FR` | USD (private preview) | Wire | Email, company name, address |
| Gabon | `GA` | XAF | Wire | Email, company name, address |
| Gambia | `GM` | GMD | Wire | Email, company name, address (not a PO box) |
| Germany | `DE` | EUR | Local bank method | Email, company name |
| Germany | `DE` | USD (private preview) | Wire | Email, company name, address |
| Ghana | `GH` | GHS | Wire | Email, company name, address (not a PO box) |
| Greece | `GR` | EUR | Local bank method | Email, company name |
| Guatemala | `GT` | GTQ | Wire | Email, company name, address (not a PO box), tax ID (NIT) |
| Guyana | `GY` | GYD | Wire | Email, company name, address |
| Honduras | `HN` | HNL | Wire | Email, company name, address (not a PO box) |
| Hong Kong | `HK` | HKD | Wire | Email, company name |
| Hong Kong | `HK` | USD (private preview) | Wire | Email, company name |
| Hungary | `HU` | HUF | Local bank method | Email, company name |
| Iceland | `IS` | EUR | Local bank method | Email, company name |
| India | `IN` | INR | Local bank method | Email, company name |
| India | `IN` | USD (private preview) | Wire | Email, company name, address |
| Indonesia | `ID` | IDR | Local bank method | Email, company name |
| Indonesia | `ID` | USD (private preview) | Wire | Email, company name |
| Ireland | `IE` | EUR | Local bank method | Email, company name |
| Israel | `IL` | ILS | Local bank method | Email, company name |
| Italy | `IT` | EUR | Local bank method | Email, company name |
| Italy | `IT` | USD (private preview) | Wire | Email, company name, address |
| Jamaica | `JM` | JMD | Local bank method | Email, company name |
| Japan | `JP` | JPY | Wire | Email, company name, address (not a PO box) |
| Japan | `JP` | USD (private preview) | Wire | Email, company name in Kana and Kanji |
| Jordan | `JO` | JOD | Wire | Email, company name |
| Kenya | `KE` | KES | Wire | Email, company name, address (not a PO box) |
| Kuwait | `KW` | KWD | Wire | Email, company name |
| Laos | `LA` | LAK | Wire | Email, company name, address (not a PO box) |
| Latvia | `LV` | EUR | Local bank method | Email, company name |
| Liechtenstein | `LI` | EUR | Local bank method | Email, company name |
| Lithuania | `LT` | EUR | Local bank method | Email, company name |
| Luxembourg | `LU` | EUR | Local bank method | Email, company name |
| Macao | `MO` | MOP | Wire | Email, company name, address (not a PO box), phone number |
| Madagascar | `MG` | MGA | Wire | Email, company name, address (not a PO box) |
| Malaysia | `MY` | MYR | Wire | Email, company name, address (not a PO box) |
| Malaysia | `MY` | USD (private preview) | Wire | Email, company name, address (not a PO box) |
| Malta | `MT` | EUR | Local bank method | Email, company name |
| Mauritius | `MU` | MUR | Wire | Email, company name, address (not a PO box) |
| Mexico | `MX` | MXN | Local bank method | Email, company name |
| Mexico | `MX` | USD (private preview) | Wire | Email, company name, address |
| Moldova | `MD` | MDL | Wire | Email, company name, address (not a PO box), phone number |
| Monaco | `MC` | EUR | Local bank method | Email, company name |
| Mongolia | `MN` | MNT | Wire | Email, company name, address (not a PO box) |
| Morocco | `MA` | MAD | Local bank method | Email, company name |
| Mozambique | `MZ` | MZN | Wire | Email, company name, tax ID (NUIT) |
| Namibia | `NA` | NAD | Wire | Email, company name, address (not a PO box) |
| Netherlands | `NL` | EUR | Local bank method | Email, company name |
| Netherlands | `NL` | USD (private preview) | Wire | Email, company name, address |
| New Zealand | `NZ` | NZD | Local bank method | Email, company name |
| New Zealand | `NZ` | USD (private preview) | Wire | Email, company name, address |
| Nicaragua | `NI` | NIO | Wire | Email, company name, address (not a PO box) |
| Niger | `NE` | XOF | Local bank method | Email, company name |
| Nigeria | `NG` | NGN | Wire | Email, company name, address (not a PO box) |
| North Macedonia | `MK` | MKD | Wire | Email, company name, address (not a PO box), phone number |
| Norway | `NO` | NOK | Local bank method | Email, company name |
| Oman | `OM` | OMR | Wire | Email, company name |
| Pakistan | `PK` | PKR | Wire | Email, ID, company name, address (not a PO box) |
| Pakistan | `PK` | USD (private preview) | Wire | Email, company name, address (not a PO box), tax ID |
| Panama | `PA` | USD | Wire | Email, company name, address |
| Paraguay | `PY` | PYG | Local bank method | Email, company name, tax ID |
| Paraguay | `PY` | PYG | Wire | Email, company name, address (not a PO box), tax ID (for incorporated businesses) |
| Peru | `PE` | PEN | Local bank method | Email, company name, address (not a PO box), tax ID (RUC) |
| Philippines | `PH` | PHP | Wire | Email, company name |
| Philippines | `PH` | USD (private preview) | Wire | Email, company name |
| Poland | `PL` | PLN | Local bank method | Email, company name |
| Portugal | `PT` | EUR | Local bank method | Email, company name |
| Portugal | `PT` | USD (private preview) | Wire | Email, company name, address |
| Qatar | `QA` | QAR | Wire | Email, company name |
| Romania | `RO` | RON | Local bank method | Email, company name |
| Rwanda | `RW` | RWF | Wire | Email, company name, address (not a PO box) |
| Saint Lucia | `LC` | XCD | Wire | Email, company name |
| San Marino | `SM` | EUR | Local bank method | Email, company name |
| Senegal | `SN` | XOF | Local bank method | Email, company name |
| Serbia | `RS` | RSD | Wire | Email, company name, address (not a PO box) |
| Singapore | `SG` | SGD | Local bank method | Email, company name, address |
| Singapore | `SG` | USD (private preview) | Wire | Email, company name |
| Slovakia | `SK` | EUR | Local bank method | Email, company name |
| Slovenia | `SI` | EUR | Local bank method | Email, company name |
| South Africa | `ZA` | ZAR | Wire | Email, company name |
| South Africa | `ZA` | USD (private preview) | Wire | Email, company name |
| South Korea | `KR` | USD (private preview) | Wire | Email, company name, address (not a PO box), phone number |
| Spain | `ES` | EUR | Local bank method | Email, company name |
| Spain | `ES` | USD (private preview) | Wire | Email, company name, address |
| Sri Lanka | `LK` | LKR | Wire | Email, company name, address (not a PO box) |
| Sweden | `SE` | SEK | Local bank method | Email, company name |
| Sweden | `SE` | USD (private preview) | Wire | Email, company name |
| Switzerland | `CH` | EUR | Local bank method | Email, company name |
| Taiwan | `TW` | TWD | Wire | Email, company name, address (not a PO box), phone number |
| Taiwan | `TW` | USD (private preview) | Wire | Email, company name, address (not a PO box), phone number |
| Tanzania | `TZ` | TZS | Wire | Email, company name, address (not a PO box) |
| Thailand | `TH` | THB | Wire | Email, company name |
| Thailand | `TH` | USD (private preview) | Wire | Email, company name |
| Trinidad and Tobago | `TT` | TTD | Local bank method | Email, company name |
| Tunisia | `TN` | TND | Local bank method | Email, company name, address |
| Turkey | `TR` | TRY | Wire | Email, company name, address |
| Turkey | `TR` | USD (private preview) | Wire | Email, company name |
| United Arab Emirates | `AE` | AED | Wire | Email, company name, address (not a PO box) |
| United Arab Emirates | `AE` | USD (private preview) | Wire | Email, company name, address (not a PO box) |
| United Kingdom | `GB` | GBP | Local bank method | Email, company name |
| United Kingdom | `GB` | USD (private preview) | Wire | Email, company name, address |
| United States | `US` | USD | Local bank method | Email, company name |
| United States | `US` | USD | Wire | Email, company name, address |
| United States | `US` | USD | Card | Email, company name, address |
| Uruguay | `UY` | UYU | Local bank method | Email, company name |
| Uzbekistan | `UZ` | UZS | Wire | Email, phone number, company name, address (not a PO box) |
| Vietnam | `VN` | VND | Wire | Email, company name, address |
| Vietnam | `VN` | USD (private preview) | Wire | Email, company name, address |

#### Recipient business type - Individual

| Recipient country | Country code | Currency | Payout method | Required information |
| --- | --- | --- | --- | --- |
| Albania | `AL` | ALL | Wire | Email, name, address |
| Algeria | `DZ` | DZD | Wire | Email, name |
| Angola | `AO` | AOA | Wire | Email, name, address (not a PO box) |
| Antigua and Barbuda | `AG` | XCD | Wire | Email, name |
| Armenia | `AM` | AMD | Wire | Email, name, address |
| Australia | `AU` | AUD | Local bank method | Email, name, address (not a PO box) |
| Australia | `AU` | USD (private preview) | Wire | Email, name, address (not a PO box) |
| Austria | `AT` | EUR | Local bank method | Email, name |
| Azerbaijan | `AZ` | AZN | Wire | Email, name, address (not a PO box) |
| Bahamas | `BS` | BSD | Wire | Email, name, address (not a PO box) |
| Bahrain | `BH` | BHD | Wire | Email, name |
| Bangladesh | `BD` | USD (private preview) | Wire | Email, name, ID, phone number |
| Bangladesh | `BD` | BDT | Local bank method | Email, name, date of birth, ID (NID or e-TIN), address |
| Bangladesh | `BD` | BDT | Wire | Email, name, ID, phone number |
| Belgium | `BE` | EUR | Local bank method | Email, name |
| Benin | `BJ` | XOF | Local bank method | Email, name, address |
| Bhutan | `BT` | BTN | Wire | Email, name, address (not a PO box), phone number |
| Bolivia | `BO` | BOB | Local bank method | Email, name |
| Bolivia | `BO` | BOB | Wire | Email, name, address (not a PO box) |
| Bosnia and Herzegovina | `BA` | BAM | Wire | Email, name, address (not a PO box) |
| Botswana | `BW` | BWP | Wire | Email, name |
| Brazil | `BR` | BRL | Pix | Email, name |
| Brunei | `BN` | BND | Wire | Email, name |
| Bulgaria | `BG` | EUR | Local bank method | Email, name |
| Canada | `CA` | CAD | Local bank method | Email, name, address |
| Canada | `CA` | USD (private preview) | Wire | Email, name, address (not a PO box) |
| Chile | `CL` | CLP | Local bank method | Email, name, ID |
| Chile | `CL` | CLP | Wire | Email, name, address (not a PO box), ID, phone number |
| China | `CN` | USD (private preview) | Wire | Email, name, address (not a PO box), date of birth, phone number |
| Costa Rica | `CR` | CRC | Local bank method | Email, name, ID |
| Côte d’Ivoire | `CI` | XOF | Local bank method | Email, name |
| Croatia | `HR` | EUR | Local bank method | Email, name |
| Cyprus | `CY` | EUR | Local bank method | Email, name |
| Czech Republic | `CZ` | EUR | Local bank method | Email, name |
| Denmark | `DK` | DKK | Local bank method | Email, name |
| Denmark | `DK` | USD (private preview) | Wire | Email, name |
| Dominican Republic | `DO` | DOP | Local bank method | Email, name, address (not a PO box), ID |
| Ecuador | `EC` | USD | Wire | Email, name, address |
| Egypt | `EG` | EGP | Wire | Email, name, address |
| El Salvador | `SV` | USD | Wire | Email, name, address |
| Estonia | `EE` | EUR | Local bank method | Email, name |
| Ethiopia | `ET` | ETB | Wire | Email, name, address (not a PO box) |
| Finland | `FI` | EUR | Local bank method | Email, name |
| Finland | `FI` | USD | Wire | Email, name |
| France | `FR` | EUR | Local bank method | Email, name |
| France | `FR` | USD (private preview) | Wire | Email, name, address |
| Gabon | `GA` | XAF | Wire | Email, name, address |
| Gambia | `GM` | GMD | Wire | Email, name, address (not a PO box) |
| Germany | `DE` | EUR | Local bank method | Email, name |
| Germany | `DE` | USD (private preview) | Wire | Email, name, address |
| Ghana | `GH` | GHS | Wire | Email, name, address (not a PO box) |
| Greece | `GR` | EUR | Local bank method | Email, name |
| Guatemala | `GT` | GTQ | Wire | Email, name, address (not a PO box), tax ID (NIT) |
| Guyana | `GY` | GYD | Wire | Email, name, address |
| Honduras | `HN` | HNL | Wire | Email, name, address (not a PO box) |
| Hong Kong | `HK` | HKD | Wire | Email, name |
| Hong Kong | `HK` | USD (private preview) | Wire | Email, name |
| Hungary | `HU` | HUF | Local bank method | Email, name |
| Iceland | `IS` | EUR | Local bank method | Email, name |
| India | `IN` | INR | Local bank method | Email, name |
| India | `IN` | USD (private preview) | Wire | Email, name, address |
| Indonesia | `ID` | IDR | Local bank method | Email, name |
| Indonesia | `ID` | USD (private preview) | Wire | Email, name |
| Ireland | `IE` | EUR | Local bank method | Email, name |
| Israel | `IL` | ILS | Local bank method | Email, name |
| Italy | `IT` | EUR | Local bank method | Email, name |
| Italy | `IT` | USD (private preview) | Wire | Email, name, address |
| Jamaica | `JM` | JMD | Local bank method | Email, name |
| Japan | `JP` | JPY | Wire | Email, name, address (not a PO box) |
| Japan | `JP` | USD (private preview) | Wire | Email, name in Kana and Kanji |
| Jordan | `JO` | JOD | Wire | Email, name |
| Kenya | `KE` | KES | Wire | Email, name, address (not a PO box) |
| Kuwait | `KW` | KWD | Wire | Email, name |
| Laos | `LA` | LAK | Wire | Email, name, address (not a PO box) |
| Latvia | `LV` | EUR | Local bank method | Email, name |
| Liechtenstein | `LI` | EUR | Local bank method | Email, name |
| Lithuania | `LT` | EUR | Local bank method | Email, name |
| Luxembourg | `LU` | EUR | Local bank method | Email, name |
| Macao | `MO` | MOP | Wire | Email, name, address (not a PO box), phone number |
| Madagascar | `MG` | MGA | Wire | Email, name, address (not a PO box) |
| Malaysia | `MY` | MYR | Wire | Email, name, address (not a PO box) |
| Malaysia | `MY` | USD (private preview) | Wire | Email, name, address (not a PO box) |
| Malta | `MT` | EUR | Local bank method | Email, name |
| Mauritius | `MU` | MUR | Wire | Email, name, address (not a PO box) |
| Mexico | `MX` | MXN | Local bank method | Email, name |
| Mexico | `MX` | USD (private preview) | Wire | Email, name, address |
| Moldova | `MD` | MDL | Wire | Email, name, address (not a PO box), phone number |
| Monaco | `MC` | EUR | Local bank method | Email, name |
| Mongolia | `MN` | MNT | Wire | Email, name, address (not a PO box) |
| Morocco | `MA` | MAD | Local bank method | Email, name |
| Mozambique | `MZ` | MZN | Wire | Email, name, address (not a PO box), tax ID (NUIT) |
| Namibia | `NA` | NAD | Wire | Email, name, address (not a PO box) |
| Netherlands | `NL` | EUR | Local bank method | Email, name |
| Netherlands | `NL` | USD (private preview) | Wire | Email, name, address |
| New Zealand | `NZ` | NZD | Local bank method | Email, name |
| New Zealand | `NZ` | USD (private preview) | Wire | Email, name, address |
| Nicaragua | `NI` | NIO | Wire | Email, name, address (not a PO box) |
| Niger | `NE` | XOF | Local bank method | Email, name |
| Nigeria | `NG` | NGN | Wire | Email, name, address (not a PO box) |
| North Macedonia | `MK` | MKD | Wire | Email, name, address (not a PO box), phone number |
| Norway | `NO` | NOK | Local bank method | Email, name |
| Oman | `OM` | OMR | Wire | Email, name |
| Pakistan | `PK` | PKR | Wire | Email, name, address (not a PO box), ID |
| Pakistan | `PK` | USD (private preview) | Wire | Email, name, address (not a PO box), ID |
| Panama | `PA` | USD | Wire | Email, name, address |
| Paraguay | `PY` | PYG | Local bank method | Email, name, ID |
| Paraguay | `PY` | PYG | Wire | Email, name, address (not a PO box), ID |
| Peru | `PE` | PEN | Local bank method | Email, name, tax ID (DNI) |
| Philippines | `PH` | PHP | Wire | Email, name |
| Philippines | `PH` | USD (private preview) | Wire | Email, name |
| Poland | `PL` | PLN | Local bank method | Email, name |
| Portugal | `PT` | EUR | Local bank method | Email, name |
| Portugal | `PT` | USD (private preview) | Wire | Email, name, address |
| Qatar | `QA` | QAR | Wire | Email, name |
| Romania | `RO` | RON | Local bank method | Email, name |
| Rwanda | `RW` | RWF | Wire | Email, name, address (not a PO box) |
| Saint Lucia | `LC` | XCD | Wire | Email, name |
| San Marino | `SM` | EUR | Local bank method | Email, name |
| Senegal | `SN` | XOF | Local bank method | Email, name |
| Serbia | `RS` | RSD | Wire | Email, name, address (not a PO box) |
| Singapore | `SG` | SGD | Local bank method | Email, name |
| Singapore | `SG` | USD (private preview) | Wire | Email, name |
| Slovakia | `SK` | EUR | Local bank method | Email, name |
| Slovenia | `SI` | EUR | Local bank method | Email, name |
| South Africa | `ZA` | ZAR | Wire | Email, name |
| South Africa | `ZA` | USD (private preview) | Wire | Email, name |
| South Korea | `KR` | USD (private preview) | Wire | Email, name, address (not a PO box), phone number |
| Spain | `ES` | EUR | Local bank method | Email, name |
| Spain | `ES` | USD (private preview) | Wire | Email, name, address |
| Sri Lanka | `LK` | LKR | Wire | Email, name |
| Sweden | `SE` | SEK | Local bank method | Email, name |
| Sweden | `SE` | USD (private preview) | Wire | Email, name |
| Switzerland | `CH` | EUR | Local bank method | Email, name |
| Taiwan | `TW` | TWD | Wire | Email, name, address (not a PO box), phone number |
| Taiwan | `TW` | USD (private preview) | Wire | Email, name, address (not a PO box), phone number |
| Tanzania | `TZ` | TZS | Wire | Email, name, address (not a PO box) |
| Thailand | `TH` | THB | Wire | Email, name |
| Thailand | `TH` | USD (private preview) | Wire | Email, name |
| Trinidad and Tobago | `TT` | TTD | Local bank method | Email, name |
| Tunisia | `TN` | TND | Local bank method | Email, name, address |
| Turkey | `TR` | TRY | Wire | Email, name |
| Turkey | `TR` | USD (private preview) | Wire | Email, name |
| United Arab Emirates | `AE` | AED | Wire | Email, name, address (not a PO box) |
| United Arab Emirates | `AE` | USD (private preview) | Wire | Email, name, address (not a PO box) |
| United Kingdom | `GB` | GBP | Local bank method | Email, name |
| United Kingdom | `GB` | USD (private preview) | Wire | Email, name, address |
| United States | `US` | USD | Local bank method | Email, name |
| United States | `US` | USD | Wire | Email, name, address |
| United States | `US` | USD | Card | Email, name |
| Uruguay | `UY` | UYU | Local bank method | Email, name |
| Uzbekistan | `UZ` | UZS | Wire | Email, name, address (not a PO box), phone number |
| Vietnam | `VN` | VND | Wire | Email, name, address |
| Vietnam | `VN` | USD (private preview) | Wire | Email, name, address |

#### Sender country - United Kingdom

#### Recipient business type - Company

| Recipient country | Country code | Currency | Payout method | Required information |
| --- | --- | --- | --- | --- |
| Albania | `AL` | ALL | Wire | Email, company name, address |
| Algeria | `DZ` | DZD | Wire | Email, company name |
| Angola | `AO` | AOA | Wire | Email, company name, address (not a PO box), tax ID |
| Antigua and Barbuda | `AG` | XCD | Wire | Email, company name |
| Armenia | `AM` | AMD | Wire | Email, company name, address |
| Australia | `AU` | AUD | Local bank method | Email, company name, address (not a PO box) |
| Australia | `AU` | USD (private preview) | Wire | Email, company name, address (not a PO box) |
| Austria | `AT` | EUR | Local bank method | Email, company name |
| Azerbaijan | `AZ` | AZN | Wire | Email, company name, address (not a PO box) |
| Bahamas | `BS` | BSD | Wire | Email, company name, address (not a PO box) |
| Bahrain | `BH` | BHD | Wire | Email, company name, address |
| Bangladesh | `BD` | USD (private preview) | Wire | Email, company name, tax ID, phone number |
| Bangladesh | `BD` | BDT | Wire | Email, company name, tax ID, phone number |
| Belgium | `BE` | EUR | Local bank method | Email, company name |
| Benin | `BJ` | XOF | Local bank method | Email, company name, address |
| Bhutan | `BT` | BTN | Wire | Email, company name, address, phone number |
| Bolivia | `BO` | BOB | Wire | Email, company name, address (not a PO box) |
| Bosnia and Herzegovina | `BA` | BAM | Wire | Email, company name, address (not a PO box) |
| Botswana | `BW` | BWP | Wire | Email, company name |
| Brunei | `BN` | BND | Wire | Email, company name |
| Bulgaria | `BG` | EUR | Local bank method | Email, company name |
| Canada | `CA` | CAD | Local bank method | Email, company name, address |
| Canada | `CA` | USD (private preview) | Wire | Email, company name, address (not a PO box) |
| Chile | `CL` | CLP | Wire | Email, company name, address (not a PO box), tax ID, phone number |
| China | `CN` | USD (private preview) | Wire | Email, company name, address (not a PO box) |
| Costa Rica | `CR` | CRC | Local bank method | Email, ID, company name |
| Côte d’Ivoire | `CI` | XOF | Local bank method | Email, company name |
| Croatia | `HR` | EUR | Local bank method | Email, company name |
| Cyprus | `CY` | EUR | Local bank method | Email, company name |
| Czech Republic | `CZ` | EUR | Local bank method | Email, company name |
| Denmark | `DK` | DKK | Local bank method | Email, company name |
| Denmark | `DK` | USD (private preview) | Wire | Email, company name |
| Dominican Republic | `DO` | DOP | Local bank method | Email, company name, address (not a PO box), tax ID |
| Ecuador | `EC` | USD | Wire | Email, company name, address |
| Egypt | `EG` | EGP | Wire | Email, company name, address |
| El Salvador | `SV` | USD | Wire | Email, company name, address |
| Estonia | `EE` | EUR | Local bank method | Email, company name |
| Ethiopia | `ET` | ETB | Wire | Email, company name, address (not a PO box) |
| Finland | `FI` | EUR | Local bank method | Email, company name |
| Finland | `FI` | USD | Wire | Email, company name |
| France | `FR` | EUR | Local bank method | Email, company name |
| France | `FR` | USD (private preview) | Wire | Email, company name, address |
| Gabon | `GA` | XAF | Wire | Email, company name, address |
| Gambia | `GM` | GMD | Wire | Email, company name, address (not a PO box) |
| Germany | `DE` | EUR | Local bank method | Email, company name |
| Germany | `DE` | USD (private preview) | Wire | Email, company name, address |
| Ghana | `GH` | GHS | Wire | Email, company name, address (not a PO box) |
| Greece | `GR` | EUR | Local bank method | Email, company name |
| Guatemala | `GT` | GTQ | Wire | Email, company name, address (not a PO box), tax ID (NIT) |
| Guyana | `GY` | GYD | Wire | Email, company name, address |
| Honduras | `HN` | HNL | Wire | Email, company name, address (not a PO box) |
| Hong Kong | `HK` | HKD | Wire | Email, company name |
| Hong Kong | `HK` | USD (private preview) | Wire | Email, company name |
| Hungary | `HU` | HUF | Local bank method | Email, company name |
| Iceland | `IS` | EUR | Local bank method | Email, company name |
| India | `IN` | INR | Local bank method | Email, company name |
| India | `IN` | USD (private preview) | Wire | Email, company name, address |
| Indonesia | `ID` | IDR | Local bank method | Email, company name |
| Indonesia | `ID` | USD (private preview) | Wire | Email, company name |
| Ireland | `IE` | EUR | Local bank method | Email, company name |
| Israel | `IL` | ILS | Local bank method | Email, company name |
| Italy | `IT` | EUR | Local bank method | Email, company name |
| Italy | `IT` | USD (private preview) | Wire | Email, company name, address |
| Jamaica | `JM` | JMD | Local bank method | Email, company name |
| Japan | `JP` | JPY | Wire | Email, company name, address (not a PO box) |
| Japan | `JP` | USD (private preview) | Wire | Email, company name in Kana and Kanji |
| Jordan | `JO` | JOD | Wire | Email, company name |
| Kenya | `KE` | KES | Wire | Email, company name, address (not a PO box) |
| Kuwait | `KW` | KWD | Wire | Email, company name |
| Laos | `LA` | LAK | Wire | Email, company name, address (not a PO box) |
| Latvia | `LV` | EUR | Local bank method | Email, company name |
| Liechtenstein | `LI` | EUR | Local bank method | Email, company name |
| Lithuania | `LT` | EUR | Local bank method | Email, company name |
| Luxembourg | `LU` | EUR | Local bank method | Email, company name |
| Macao | `MO` | MOP | Wire | Email, company name, address (not a PO box), phone number |
| Madagascar | `MG` | MGA | Wire | Email, company name, address (not a PO box) |
| Malaysia | `MY` | MYR | Wire | Email, company name, address (not a PO box) |
| Malaysia | `MY` | USD (private preview) | Wire | Email, company name, address (not a PO box) |
| Malta | `MT` | EUR | Local bank method | Email, company name |
| Mauritius | `MU` | MUR | Wire | Email, company name, address (not a PO box) |
| Mexico | `MX` | MXN | Local bank method | Email, company name |
| Mexico | `MX` | USD (private preview) | Wire | Email, company name, address |
| Moldova | `MD` | MDL | Wire | Email, company name, address (not a PO box), phone number |
| Monaco | `MC` | EUR | Local bank method | Email, company name |
| Mongolia | `MN` | MNT | Wire | Email, company name, address (not a PO box) |
| Morocco | `MA` | MAD | Local bank method | Email, company name |
| Mozambique | `MZ` | MZN | Wire | Email, company name, address (not a PO box), tax ID (NUIT) |
| Namibia | `NA` | NAD | Wire | Email, company name, address (not a PO box) |
| Netherlands | `NL` | EUR | Local bank method | Email, company name |
| Netherlands | `NL` | USD (private preview) | Wire | Email, company name, address |
| New Zealand | `NZ` | NZD | Local bank method | Email, company name |
| New Zealand | `NZ` | USD (private preview) | Wire | Email, company name, address |
| Nicaragua | `NI` | NIO | Wire | Email, company name, address (not a PO box) |
| Niger | `NE` | XOF | Local bank method | Email, company name |
| Nigeria | `NG` | NGN | Wire | Email, company name, address (not a PO box) |
| North Macedonia | `MK` | MKD | Wire | Email, company name, address (not a PO box), phone number |
| Norway | `NO` | NOK | Local bank method | Email, company name |
| Oman | `OM` | OMR | Wire | Email, company name |
| Pakistan | `PK` | PKR | Wire | Email, ID, company name, address (not a PO box) |
| Pakistan | `PK` | USD (private preview) | Wire | Email, company name, address (not a PO box), tax ID |
| Panama | `PA` | USD | Wire | Email, company name, address |
| Paraguay | `PY` | PYG | Wire | Email, company name, address (not a PO box), tax ID (for incorporated businesses) |
| Peru | `PE` | PEN | Local bank method | Email, company name, address (not a PO box), tax ID (RUC) |
| Philippines | `PH` | PHP | Wire | Email, company name |
| Philippines | `PH` | USD (private preview) | Wire | Email, company name |
| Poland | `PL` | PLN | Local bank method | Email, company name |
| Portugal | `PT` | EUR | Local bank method | Email, company name |
| Portugal | `PT` | USD (private preview) | Wire | Email, company name, address |
| Qatar | `QA` | QAR | Wire | Email, company name |
| Romania | `RO` | RON | Local bank method | Email, company name |
| Rwanda | `RW` | RWF | Wire | Email, company name, address (not a PO box) |
| Saint Lucia | `LC` | XCD | Wire | Email, company name |
| San Marino | `SM` | EUR | Local bank method | Email, company name |
| Senegal | `SN` | XOF | Local bank method | Email, company name |
| Serbia | `RS` | RSD | Wire | Email, company name, address (not a PO box) |
| Singapore | `SG` | SGD | Local bank method | Email, company name, address |
| Singapore | `SG` | USD (private preview) | Wire | Email, company name |
| Slovakia | `SK` | EUR | Local bank method | Email, company name |
| Slovenia | `SI` | EUR | Local bank method | Email, company name |
| South Africa | `ZA` | ZAR | Wire | Email, company name |
| South Africa | `ZA` | USD (private preview) | Wire | Email, company name |
| South Korea | `KR` | USD (private preview) | Wire | Email, company name, address (not a PO box), phone number |
| Spain | `ES` | EUR | Local bank method | Email, company name |
| Spain | `ES` | USD (private preview) | Wire | Email, company name, address |
| Sri Lanka | `LK` | LKR | Wire | Email, company name, address (not a PO box) |
| Sweden | `SE` | SEK | Local bank method | Email, company name |
| Sweden | `SE` | USD (private preview) | Wire | Email, company name |
| Switzerland | `CH` | EUR | Local bank method | Email, company name |
| Taiwan | `TW` | TWD | Wire | Email, company name, address (not a PO box), phone number |
| Taiwan | `TW` | USD (private preview) | Wire | Email, company name, address (not a PO box), phone number |
| Tanzania | `TZ` | TZS | Wire | Email, company name, address (not a PO box) |
| Thailand | `TH` | THB | Wire | Email, company name |
| Thailand | `TH` | USD (private preview) | Wire | Email, company name |
| Trinidad and Tobago | `TT` | TTD | Local bank method | Email, company name |
| Tunisia | `TN` | TND | Local bank method | Email, company name, address |
| Turkey | `TR` | TRY | Wire | Email, company name, address |
| Turkey | `TR` | USD (private preview) | Wire | Email, company name |
| United Arab Emirates | `AE` | AED | Wire | Email, company name, address (not a PO box) |
| United Arab Emirates | `AE` | USD (private preview) | Wire | Email, company name, address (not a PO box) |
| United Kingdom | `GB` | GBP | Local bank method | Email, company name |
| United Kingdom | `GB` | USD (private preview) | Wire | Email, company name, address |
| United States | `US` | USD | Local bank method | Email, company name, address |
| Uruguay | `UY` | UYU | Local bank method | Email, company name |
| Uzbekistan | `UZ` | UZS | Wire | Email, phone number, company name, address (not a PO box) |
| Vietnam | `VN` | VND | Wire | Email, company name, address |
| Vietnam | `VN` | USD (private preview) | Wire | Email, company name, address |

#### Recipient business type - Individual

| Recipient country | Country code | Currency | Payout method | Required information |
| --- | --- | --- | --- | --- |
| Albania | `AL` | ALL | Wire | Email, name, address |
| Algeria | `DZ` | DZD | Wire | Email, name |
| Angola | `AO` | AOA | Wire | Email, name, address (not a PO box) |
| Antigua and Barbuda | `AG` | XCD | Wire | Email, name |
| Armenia | `AM` | AMD | Wire | Email, name, address |
| Australia | `AU` | AUD | Local bank method | Email, name, address (not a PO box) |
| Australia | `AU` | USD (private preview) | Wire | Email, name, address (not a PO box) |
| Austria | `AT` | EUR | Local bank method | Email, name |
| Azerbaijan | `AZ` | AZN | Wire | Email, name, address (not a PO box) |
| Bahamas | `BS` | BSD | Wire | Email, name, address (not a PO box) |
| Bahrain | `BH` | BHD | Wire | Email, name |
| Bangladesh | `BD` | USD (private preview) | Wire | Email, name, ID, phone number |
| Bangladesh | `BD` | BDT | Wire | Email, name, ID, phone number |
| Belgium | `BE` | EUR | Local bank method | Email, name |
| Benin | `BJ` | XOF | Local bank method | Email, name, address |
| Bhutan | `BT` | BTN | Wire | Email, name, address (not a PO box), phone number |
| Bolivia | `BO` | BOB | Wire | Email, name, address (not a PO box) |
| Bosnia and Herzegovina | `BA` | BAM | Wire | Email, name, address (not a PO box) |
| Botswana | `BW` | BWP | Wire | Email, name |
| Brunei | `BN` | BND | Wire | Email, name |
| Bulgaria | `BG` | EUR | Local bank method | Email, name |
| Canada | `CA` | CAD | Local bank method | Email, name, address |
| Canada | `CA` | USD (private preview) | Wire | Email, name, address (not a PO box) |
| Chile | `CL` | CLP | Wire | Email, name, address (not a PO box), ID, phone number |
| China | `CN` | USD (private preview) | Wire | Email, name, address (not a PO box), date of birth, phone number |
| Costa Rica | `CR` | CRC | Local bank method | Email, name, ID |
| Côte d’Ivoire | `CI` | XOF | Local bank method | Email, name |
| Croatia | `HR` | EUR | Local bank method | Email, name |
| Cyprus | `CY` | EUR | Local bank method | Email, name |
| Czech Republic | `CZ` | EUR | Local bank method | Email, name |
| Denmark | `DK` | DKK | Local bank method | Email, name |
| Denmark | `DK` | USD (private preview) | Wire | Email, name |
| Dominican Republic | `DO` | DOP | Local bank method | Email, name, address (not a PO box), ID |
| Ecuador | `EC` | USD | Wire | Email, name, address |
| Egypt | `EG` | EGP | Wire | Email, name, address |
| El Salvador | `SV` | USD | Wire | Email, name, address |
| Estonia | `EE` | EUR | Local bank method | Email, name |
| Ethiopia | `ET` | ETB | Wire | Email, name, address (not a PO box) |
| Finland | `FI` | EUR | Local bank method | Email, name |
| Finland | `FI` | USD | Wire | Email, name |
| France | `FR` | EUR | Local bank method | Email, name |
| France | `FR` | USD (private preview) | Wire | Email, name, address |
| Gabon | `GA` | XAF | Wire | Email, name, address |
| Gambia | `GM` | GMD | Wire | Email, name, address (not a PO box) |
| Germany | `DE` | EUR | Local bank method | Email, name |
| Germany | `DE` | USD (private preview) | Wire | Email, name, address |
| Ghana | `GH` | GHS | Wire | Email, name, address (not a PO box) |
| Greece | `GR` | EUR | Local bank method | Email, name |
| Guatemala | `GT` | GTQ | Wire | Email, name, address (not a PO box), tax ID (NIT) |
| Guyana | `GY` | GYD | Wire | Email, name, address |
| Honduras | `HN` | HNL | Wire | Email, name, address (not a PO box) |
| Hong Kong | `HK` | HKD | Wire | Email, name |
| Hong Kong | `HK` | USD (private preview) | Wire | Email, name |
| Hungary | `HU` | HUF | Local bank method | Email, name |
| Iceland | `IS` | EUR | Local bank method | Email, name |
| India | `IN` | INR | Local bank method | Email, name |
| India | `IN` | USD (private preview) | Wire | Email, name, address |
| Indonesia | `ID` | IDR | Local bank method | Email, name |
| Indonesia | `ID` | USD (private preview) | Wire | Email, name |
| Ireland | `IE` | EUR | Local bank method | Email, name |
| Israel | `IL` | ILS | Local bank method | Email, name |
| Italy | `IT` | EUR | Local bank method | Email, name |
| Italy | `IT` | USD (private preview) | Wire | Email, name, address |
| Jamaica | `JM` | JMD | Local bank method | Email, name |
| Japan | `JP` | JPY | Wire | Email, name, address (not a PO box) |
| Japan | `JP` | USD (private preview) | Wire | Email, name in Kana and Kanji |
| Jordan | `JO` | JOD | Wire | Email, name |
| Kenya | `KE` | KES | Wire | Email, name, address (not a PO box) |
| Kuwait | `KW` | KWD | Wire | Email, name |
| Laos | `LA` | LAK | Wire | Email, name, address (not a PO box) |
| Latvia | `LV` | EUR | Local bank method | Email, name |
| Liechtenstein | `LI` | EUR | Local bank method | Email, name |
| Lithuania | `LT` | EUR | Local bank method | Email, name |
| Luxembourg | `LU` | EUR | Local bank method | Email, name |
| Macao | `MO` | MOP | Wire | Email, name, address (not a PO box), phone number |
| Madagascar | `MG` | MGA | Wire | Email, name, address (not a PO box) |
| Malaysia | `MY` | MYR | Wire | Email, name, address (not a PO box) |
| Malaysia | `MY` | USD (private preview) | Wire | Email, name, address (not a PO box) |
| Malta | `MT` | EUR | Local bank method | Email, name |
| Mauritius | `MU` | MUR | Wire | Email, name, address (not a PO box) |
| Mexico | `MX` | MXN | Local bank method | Email, name |
| Mexico | `MX` | USD (private preview) | Wire | Email, name, address |
| Moldova | `MD` | MDL | Wire | Email, name, address (not a PO box), phone number |
| Monaco | `MC` | EUR | Local bank method | Email, name |
| Mongolia | `MN` | MNT | Wire | Email, name, address (not a PO box) |
| Morocco | `MA` | MAD | Local bank method | Email, name |
| Mozambique | `MZ` | MZN | Wire | Email, name, address (not a PO box), tax ID (NUIT) |
| Namibia | `NA` | NAD | Wire | Email, name, address (not a PO box) |
| Netherlands | `NL` | EUR | Local bank method | Email, name |
| Netherlands | `NL` | USD (private preview) | Wire | Email, name, address |
| New Zealand | `NZ` | NZD | Local bank method | Email, name |
| New Zealand | `NZ` | USD (private preview) | Wire | Email, name, address |
| Nicaragua | `NI` | NIO | Wire | Email, name, address (not a PO box) |
| Niger | `NE` | XOF | Local bank method | Email, name |
| Nigeria | `NG` | NGN | Wire | Email, name, address (not a PO box) |
| North Macedonia | `MK` | MKD | Wire | Email, name, address (not a PO box), phone number |
| Norway | `NO` | NOK | Local bank method | Email, name |
| Oman | `OM` | OMR | Wire | Email, name |
| Pakistan | `PK` | PKR | Wire | Email, name, address (not a PO box), ID |
| Pakistan | `PK` | USD (private preview) | Wire | Email, name, address (not a PO box), ID |
| Panama | `PA` | USD | Wire | Email, name, address |
| Paraguay | `PY` | PYG | Wire | Email, name, address (not a PO box), ID |
| Peru | `PE` | PEN | Local bank method | Email, name, tax ID (DNI) |
| Philippines | `PH` | PHP | Wire | Email, name |
| Philippines | `PH` | USD (private preview) | Wire | Email, name |
| Poland | `PL` | PLN | Local bank method | Email, name |
| Portugal | `PT` | EUR | Local bank method | Email, name |
| Portugal | `PT` | USD (private preview) | Wire | Email, name, address |
| Qatar | `QA` | QAR | Wire | Email, name |
| Romania | `RO` | RON | Local bank method | Email, name |
| Rwanda | `RW` | RWF | Wire | Email, name, address (not a PO box) |
| Saint Lucia | `LC` | XCD | Wire | Email, name |
| San Marino | `SM` | EUR | Local bank method | Email, name |
| Senegal | `SN` | XOF | Local bank method | Email, name |
| Serbia | `RS` | RSD | Wire | Email, name, address (not a PO box) |
| Singapore | `SG` | SGD | Local bank method | Email, name |
| Singapore | `SG` | USD (private preview) | Wire | Email, name |
| Slovakia | `SK` | EUR | Local bank method | Email, name |
| Slovenia | `SI` | EUR | Local bank method | Email, name |
| South Africa | `ZA` | ZAR | Wire | Email, name |
| South Africa | `ZA` | USD (private preview) | Wire | Email, name |
| South Korea | `KR` | USD (private preview) | Wire | Email, name, address (not a PO box), phone number |
| Spain | `ES` | EUR | Local bank method | Email, name |
| Spain | `ES` | USD (private preview) | Wire | Email, name, address |
| Sri Lanka | `LK` | LKR | Wire | Email, name |
| Sweden | `SE` | SEK | Local bank method | Email, name |
| Sweden | `SE` | USD (private preview) | Wire | Email, name |
| Switzerland | `CH` | EUR | Local bank method | Email, name |
| Taiwan | `TW` | TWD | Wire | Email, name, address (not a PO box), phone number |
| Taiwan | `TW` | USD (private preview) | Wire | Email, name, address (not a PO box), phone number |
| Tanzania | `TZ` | TZS | Wire | Email, name, address (not a PO box) |
| Thailand | `TH` | THB | Wire | Email, name |
| Thailand | `TH` | USD (private preview) | Wire | Email, name |
| Trinidad and Tobago | `TT` | TTD | Local bank method | Email, name |
| Tunisia | `TN` | TND | Local bank method | Email, name, address |
| Turkey | `TR` | TRY | Wire | Email, name |
| Turkey | `TR` | USD (private preview) | Wire | Email, name |
| United Arab Emirates | `AE` | AED | Wire | Email, name, address (not a PO box) |
| United Arab Emirates | `AE` | USD (private preview) | Wire | Email, name, address (not a PO box) |
| United Kingdom | `GB` | GBP | Local bank method | Email, name |
| United Kingdom | `GB` | USD (private preview) | Wire | Email, name, address |
| United States | `US` | USD | Local bank method | Email, name, address |
| Uruguay | `UY` | UYU | Local bank method | Email, name |
| Uzbekistan | `UZ` | UZS | Wire | Email, name, address (not a PO box), phone number |
| Vietnam | `VN` | VND | Wire | Email, name, address |
| Vietnam | `VN` | USD (private preview) | Wire | Email, name, address |

### Stablecoin payouts

USDC and OUSD payouts are available to businesses located in the United States, except for businesses located in New York. You can send these payouts to recipients with a crypto wallet in [supported countries and regions](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#recipient-countries). If your business is in New York, [sign up for early access](https://docs.stripe.com/global-payouts/payout-methods.md#global_payouts_stablecoin_preview).

Global represents multiple recipient countries, not a value to submit as `identity.country`.

| Recipient country | Country code | Currency | Payout method | Required information |
| --- | --- | --- | --- | --- |
| [Global](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#recipient-countries) | — | USDC (*stablecoin* (A cryptocurrency pegged to a fiat currency or other asset to limit volatility. Stripe supports OUSD and USDC for stablecoin balances, although transfers on the Tempo network use USDC.e)) | Crypto (Public preview) | Email, name (or company name, for business recipients), address |
| [Global](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#recipient-countries) | — | OUSD (*stablecoin* (A cryptocurrency pegged to a fiat currency or other asset to limit volatility. Stripe supports OUSD and USDC for stablecoin balances, although transfers on the Tempo network use USDC.e)) | Crypto (Public preview) | Email, name (or company name, for business recipients), address |
