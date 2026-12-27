## New

- New: Support for BECS Direct Debit (AU). (https://github.com/Adyen/adyen-web/pull/4264)

- New: Sending analytics errors when the timeouts fire indicating that securedFields have failed to load (504 error), or failed to configure (505 error) (https://github.com/Adyen/adyen-web/pull/4355)

## Improvements

- Improved: Upgraded to Bento design tokens v2, refreshing the default colours, corner radii and font weights, and moving the toggle, alert and icon-only button styles to core tokens. The pay button now uses `--adyen-sdk-color-background-inverse-primary`, `--adyen-sdk-color-background-inverse-primary-hover` and `--adyen-sdk-color-background-inverse-primary-active`; the previous `--adyen-sdk-color-background-always-dark` and `--adyen-sdk-color-background-always-dark-active` overrides are deprecated but still applied to the pay button as fallbacks. (https://github.com/Adyen/adyen-web/pull/4259)

## Bug fixes

- Fixed: Postal code validation for several countries and IBAN validation to only check SEPA countries (https://github.com/Adyen/adyen-web/pull/4349)

- Fixed: The Donation and Voucher components now only render the nonprofit, instructions, and download links when their URLs use `http` or `https`. (https://github.com/Adyen/adyen-web/pull/4357)


