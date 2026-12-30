---
title: "GitHub: paypal/paypal-sdk-logos"
type: source
date_ingested: 2026-04-16
date_updated: 2026-12-30
original_format: github-repo
raw_files:
  - "github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/manifest.json"
  - "github/paypal/paypal-sdk-logos/supplements/2026-12-30-49d83f9-eb37657d/manifest.json"
  - "github/paypal/paypal-sdk-logos/supplements/2026-12-30-4c39c1e-8803ace0/manifest.json"
  - "github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/manifest.json"
  - "github-paypal-sdk-logos.md"
tags: [paypal, logos, svg, payment-methods, branding, javascript, github-repository]
---

## Overview

`paypal/paypal-sdk-logos` publishes `@paypal/sdk-logos`, a JSX/SVG rendering library for PayPal, Venmo, card, wallet, and local-payment-method artwork used by PayPal SDKs. The latest ingested revision is `@paypal/sdk-logos@2.3.8` at `49d83f95dd764202b6a0488c9a08a7854602f807` (December 10, 2026). Its default package import uses CDN `2.3.7` for external images, not the `2.3.8` directory named in source.

The prior source baseline is `@paypal/sdk-logos@2.3.7` at `4c39c1ec50b15dde3af99b524fb24ec8aa9fa11b`. This page preserves its complete policy-selected public source and the earlier `2.3.3` collection of 117 generated CDN SVGs. Repository: <https://github.com/paypal/paypal-sdk-logos>

## Evidence boundary

- A logo or renderer in this package proves that an SDK asset exists. It does not prove merchant eligibility, regional availability, payment-method enablement, buyer presentation, or transaction support.
- The Apache-2.0 license does not grant permission to use PayPal's or another owner's trade names, trademarks, service marks, or product names. Branding requirements remain separate from source-code licensing.
- The `2.3.7` and `2.3.8` source snapshots exclude generated `cdn/` history. The two supplements retain only the four PP monogram variants targeted by each compiled bundle, along with its entry point and bundle. Other generated assets need separate exact-SHA evidence.
- The legacy `2.3.3` raw evidence retains the exact generated CDN directory, so it remains authoritative for those 117 historical files.

## Grounding excerpts

> "Logos for PayPal SDKs."
>
> `raw/github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/files/README.md:16`

> "return `${CDN_BASE_URL}/${svgFilename}`;"
>
> `raw/github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/files/src/lib/util.js:62`

> "if (logoColorMap && (!logoColor || !logoColorMap[logoColor])) { logoColor = LOGO_COLOR.DEFAULT; }"
>
> `raw/github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/files/src/lib/util.js:56-58`

> "When changes are merged into the `main` branch, the GitHub Action will automatically create a new patch version and publish it to npm under the `latest` dist-tag."
>
> `raw/github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/files/CONTRIBUTING.md:120-121`

> "This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor"
>
> `raw/github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/files/LICENSE:138-140`

## Rendering API

The [source entry](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/src/index.js) exports logos and constants. The filename, color and CDN helpers are internal, not named root exports in these two bundles. Each family generally provides an inline SVG component, an external-image component, and a default alias to the inline component. The README demonstrates JSX-Pragmatic rendering to HTML, React rendering, and vanilla JavaScript rendering.

The shared `SVG` component has two output paths:

- With `cdnUrl`, it returns an `<img>` whose `src` is that URL.
- Without `cdnUrl`, it renders the JSX SVG to an HTML string, converts the string to a base64 data URI, and returns an `<img>`.

Generic logo images receive an empty `alt` value and CSS classes derived from the logo name and color. Card-brand images receive a capitalized brand name as `alt`. Individual PayPal, PayPal Credit, Pay Later, and Apple Pay implementations also define explicit accessible labels where required.

## CDN and color behavior

### Which CDN URL does the package use?

> [!warning] Contradiction: source and compiled CDN versions
> For package `2.3.7`, the `2.3.7` CDN base describes the **source**, not the default npm import. In both verified releases, the compiled external-image renderer targets the preceding patch's CDN directory. Check the shipped bundle for a package-root import, the constants for a build from source, or the explicit URL for a manually pinned image. Do not assume this offset for other versions.

| Package / commit | `src/constants.js` | `index.js` loads `dist/paypal-sdk-logos.js` | External PP image (default color) |
| --- | --- | --- | --- |
| `2.3.7` / `4c39c1e` | [`2.3.7`](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/files/src/constants.js#L69) | [Entry](../../../../raw/github/paypal/paypal-sdk-logos/supplements/2026-12-30-4c39c1e-8803ace0/files/index.js#L4) / [bundle: `2.3.6`](../../../../raw/github/paypal/paypal-sdk-logos/supplements/2026-12-30-4c39c1e-8803ace0/files/dist/paypal-sdk-logos.js#L1) | [`2.3.6/pp-rebrand-default.svg`](../../../../raw/github/paypal/paypal-sdk-logos/supplements/2026-12-30-4c39c1e-8803ace0/files/cdn/2.3.6/pp-rebrand-default.svg) |
| `2.3.8` / `49d83f9` | [`2.3.8`](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/src/constants.js#L69) | [Entry](../../../../raw/github/paypal/paypal-sdk-logos/supplements/2026-12-30-49d83f9-eb37657d/files/index.js#L4) / [bundle: `2.3.7`](../../../../raw/github/paypal/paypal-sdk-logos/supplements/2026-12-30-49d83f9-eb37657d/files/dist/paypal-sdk-logos.js#L1) | [`2.3.7/pp-rebrand-default.svg`](../../../../raw/github/paypal/paypal-sdk-logos/supplements/2026-12-30-49d83f9-eb37657d/files/cdn/2.3.7/pp-rebrand-default.svg) |

The [package manifest](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/package.json#L5) selects `index.js`. Both entry points say `module.exports = require("./dist/paypal-sdk-logos");`. The two 332,940-byte bundles differ by one byte: the final digit of the embedded CDN base changes from `https://www.paypalobjects.com/js-sdk-logos/2.3.6` to `https://www.paypalobjects.com/js-sdk-logos/2.3.7`. By contrast, the new source declares `const PACKAGE_VERSION = "2.3.8";`.

- [`PPRebrandLogoExternalImage`](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/src/logos/paypalRebrand/logo.jsx#L179) builds a [versioned URL](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/src/lib/util.js#L47). For black, blue, default and white, the retained SVG width stays `20`, height changes from `34` to `26.15`, and `viewBox` changes from `0 0 20 34` to `0 3.925 20 26.15`. The tighter crop removes vertical whitespace without changing any paths or fills.
- [`PPRebrandLogoInlineSVG`](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/src/logos/paypalRebrand/logo.jsx#L203) uses the [embedded artwork](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/src/logos/paypalRebrand/logo.jsx#L146) in both versions. The [default alias](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/src/logos/paypalRebrand/logo.jsx#L227) is `export const PPRebrandLogo = PPRebrandLogoInlineSVG;`. Both releases already use the tighter crop and render a [data URI](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/src/lib/components.jsx#L41).

For an external image, check the rendered `img.src` and the monogram's alignment in its container. The package upgrade does not rewrite a hard-coded image URL. These checks establish the URL selection and repository SVG dimensions, not a live CDN response, hosted SDK deployment or the final size under merchant CSS.

### Source URL and color fallback

The [`2.3.7` source constants](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/files/src/constants.js#L69) define this base URL (not the `2.3.7` compiled bundle URL):

```text
https://www.paypalobjects.com/js-sdk-logos/2.3.7
```

`getSVGFilename()` constructs either `<name>.svg` or `<name>-<color>.svg`. `getLogoCDNUrl()` appends that filename to the versioned CDN base. When a requested color is absent from a family's color map, both color selection and CDN URL generation fall back to `default`; an unavailable default raises an error.

The public color constants are `BLUE`, `BLACK`, `WHITE`, `MONOCHROME`, and `DEFAULT`. Actual support varies by family, so callers must not assume every logo has every color.

## Current logo surface

The [`2.3.7` source index](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/files/src/logos/index.js) is unchanged in [`2.3.8`](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/src/logos/index.js) and exports 30 top-level families:

- PayPal, Venmo, Apple Pay, PayPal Credit, card, and bank assets;
- Bancontact, BLIK, Boleto, EPS, Giropay, iDEAL, Itau, Mercado Pago, Multibanco, MyBank, OXXO, P24, Paidy, PayU, Satispay, SEPA, Sofort, Trustly, and WeChat Pay; and
- rebrand families for PayPal, Venmo, PayPal Credit, Pay Later, Bancontact, and the generic card glyph.

The card family exports Amex, CB Nationale, CUP, Diners, Discover, Elo, Hiper, JCB, Maestro, Mastercard, Visa, and generic original/rebrand card glyphs.

Rebrand-specific badge constants in `2.3.7` cover the PayPal rebrand badge, Credit rebrand badge, and Credit rebrand PP badge. The source also adds `PAYPAL_CREDIT_REBRAND` to the logo constants.

PayPal Credit selects a German-specific logo/CDN identity when the locale language is German. This is asset-selection behavior, not evidence of country eligibility. The old Venmo default artwork uses `#3D93CE`; the rebrand artwork uses `#008CFF` and has no black color mapping, so a black request follows the default fallback.

## Version-qualified history

### `2.3.3` retained baseline

The original collection at commit `bb24f9b` retained the README, constants, package and logo indexes, plus 117 generated SVGs under `raw/github-paypal-sdk-logos/cdn/2.3.3/`. Its CDN base is `https://www.paypalobjects.com/js-sdk-logos/2.3.3/`.

The source already contained the principal PayPal, Venmo, Credit, Pay Later, Bancontact, and card rebrand families. Therefore, later 2.3.x releases must not be described as initially adding those payment methods or rebrand families.

### `2.3.4` through `2.3.7`

The upstream changelog describes `2.3.4` as generated-CDN output. Releases `2.3.5`, `2.3.6`, and `2.3.7` refine whitespace or geometry and regenerate CDN packages: general logo whitespace in `2.3.5`, Venmo whitespace in `2.3.6`, and the PP monogram in `2.3.7`.

The current source also exposes badge constants/components absent from the retained `2.3.3` constants file. These are rendering-surface changes, not checkout eligibility changes.

### `2.3.8`: external monogram catches up to the inline version

The December 10, 2026 [changelog](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/CHANGELOG.md#L5) records CDN package generation. The [retained diff](../../../../tracking/github/repos/paypal/paypal-sdk-logos/comparisons/default-branch/4c39c1e--49d83f9/diff.patch) updates the package and source version, adds a [webpack override](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/package.json#L110) (`^4.47.0`) and leaves the runtime dependency list and logo components unchanged. The monogram spacing change dates to [`2.3.7`](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/CHANGELOG.md#L15); the default bundle switches to those external assets in `2.3.8`. No new payment method, renderer or color is introduced.

## Implementation notes

- `@paypal/sdk-constants` supplies card identifiers; JSX-Pragmatic and Belter supply rendering and SVG-to-base64 utilities.
- The npm package publishes `dist/` and `src/`; generated `cdn/` files are not listed in the npm `files` array.
- `VenmoRebrandLogoInlineSVG` passes the original `LOGO.VENMO` identity to `getLogoColors`, while its external form uses `LOGO.VENMO_REBRAND`. The helper uses that identity only in an error message, so the retained code does not show a rendering difference, but the inconsistency is relevant during source-level debugging.
- The [contributor guide](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/files/CONTRIBUTING.md#L120) describes an automatic patch on merge to `main`. Treat this as documented intent, not proof of the trigger or publication. The retained manifest uses `standard-version` with a post-bump logo generation hook. CDN generation and deployment are separate steps, including internal staging, SDK-team approval, deployment, and verification.

## Related

- Company: [[paypal]]
- Payment-method context: [[paypal-apm]]
- Checkout runtime and eligibility: [[paypal-checkout]]
- Repository history: [[changelog-github-paypal-sdk-logos]]

## Raw Sources

- [2.3.8 exact-SHA snapshot](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-12-30-49d83f9/manifest.json) - 105 files at `49d83f9`. [Comparison](../../../../tracking/github/repos/paypal/paypal-sdk-logos/comparisons/default-branch/4c39c1e--49d83f9/comparison.json) with `4c39c1e`: three changed, 102 unchanged.
- [2.3.8 supplement](../../../../raw/github/paypal/paypal-sdk-logos/supplements/2026-12-30-49d83f9-eb37657d/manifest.json) - `index.js`, compiled bundle and four `cdn/2.3.7/pp-rebrand-*.svg` files. [Work-item attachment](../../../../tracking/github/repos/paypal/paypal-sdk-logos/evidence-attachments/github-04782f86d7f7d050ba5a/attachment.json).
- [2.3.7 supplement](../../../../raw/github/paypal/paypal-sdk-logos/supplements/2026-12-30-4c39c1e-8803ace0/manifest.json) - prior entry point, bundle and four `cdn/2.3.6/pp-rebrand-*.svg` files at `4c39c1e`.

- [2.3.7 exact-SHA snapshot](../../../../raw/github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/manifest.json) - 105 policy-selected source and documentation files at `4c39c1e`.
- [Legacy 2.3.3 collection](../../../../raw/github-paypal-sdk-logos.md) - retained source indexes and 117 generated CDN SVG files.
