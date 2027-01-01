<!-- Source URL: https://docs.stripe.com/terminal/payments/stripe-reader-t600/accessories -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe Reader T600 accessories

Learn about the accessory line for Stripe Reader T600.
Available in: AT, AU, BE, BG, CA, CH, CY, CZ, DK, EE, ES, FI, FR, GB, HK, HR, HU, IE, IT, JP, LI, LT, LU, LV, MT, MY, NL, NO, NZ, PL, PT, RO, SE, SG, SI, SK, US
## T-bridge 

Stripe Reader T600 relies on USB Power Delivery (PD) to negotiate the correct voltage and power. Unlike other readers, T600 doesn’t have a battery to provide supplemental power.

The T-bridge is a devkit accessory for development environments where you need to connect the reader to a laptop (for example, Android Debug Bridge (adb) access). Not all laptops can provide the required PD power. The T-bridge connects an AC adapter to the **PD Input** port and allows a development machine to connect to the **PC/Mac** port while communicating with the reader.
![T-bridge devkit accessory](https://b.stripecdn.com/docs-statics-srv/assets/t-bridge.c173c864922ed18a9f6b43ed2c3d67fc.png)

A powered USB hub such as ([this example hub](https://www.amazon.com/dp/B095YKQBHM)) provides the same functionality. Devkit device types include T-bridges. Remove the reader packaging tray to find the T-bridge underneath.

## Reader Hub 

The Reader Hub provides drop-in I/O expansion to your POS configuration. The 10/100M LAN port provides physical Ethernet connectivity. The Reader Hub has 2x USB-A ports if you need USB connectivity between the reader and peripheral devices such as cash drawers, printers, or barcode scanners. The communication ports on the hub are activated when the Stripe Reader T600 is connected to the hub. Use of alternative hubs might result in unreliable communication with the Stripe Reader T600.

> The Reader Hub doesn’t connect your POS to peripheral devices, such as a barcode scanner or printer. It connects peripheral devices to your reader generally used for [Apps on Devices](https://docs.stripe.com/terminal/features/apps-on-devices/overview.md) development.

The Reader Hub provides power to Stripe Reader T600 and connected peripherals through a built-in 6 foot USB-C cable. We recommend using the power adapter supplied with Stripe Reader T600 for full power capabilities. If you need an additional or replacement power adapter, order one in the [Stripe Dashboard](https://dashboard.stripe.com/terminal/shop).

The Reader Hub can provide a total of one accessory shared between the two USB-A ports. Accessories that require high power, such as printers, must have their own power source. Different devices such as cell phones might require different charging protocols that aren’t supported by the Reader Hub.
![](https://b.stripecdn.com/docs-statics-srv/assets/usb-ethernet-hub-with-t600-front.d5e72c06f86a82adf7a627613fbbb743.png)

Reader Hub connected to Stripe Reader T600, front view
![](https://b.stripecdn.com/docs-statics-srv/assets/usb-ethernet-hub-with-t600-back.a88c15a8f979aa13b9743dea82b04005.png)

Reader Hub connected to Stripe Reader T600, back view

## T600 power adapter and USB-C cable 

Stripe Reader T600 includes a region-specific AC-to-USB-C power adapter. You can replace the adapter or order an additional adapter in the [Stripe Dashboard](https://dashboard.stripe.com/terminal/shop).
![](https://b.stripecdn.com/docs-statics-srv/assets/20W_power_adapter_US.43db55e11d4ffa48c08152e74e504fa5.png)

US adapter
![](https://b.stripecdn.com/docs-statics-srv/assets/20W_power_adapter_US_prong.35410d5b330a5e52f9d8288efd205ce4.png)

US adapter
![](https://b.stripecdn.com/docs-statics-srv/assets/20W_power_adapter_UK.95983bffb1b365225388ec30318364ab.png)

UK adapter
![](https://b.stripecdn.com/docs-statics-srv/assets/20W_power_adapter_UK_prong.c3c2f58ffd76c6f2b909c59ccd0397b7.png)

UK adapter
![](https://b.stripecdn.com/docs-statics-srv/assets/20W_power_adapter_EU.aa09ab63cad10e3b2dea49a0d0dde51b.png)

EU adapter
![](https://b.stripecdn.com/docs-statics-srv/assets/20W_power_adapter_EU_prong.2fca95fbce9ae947108bcd21128bce5a.png)

EU adapter
![](https://b.stripecdn.com/docs-statics-srv/assets/20W_power_adapter_AU.0798a8afe95230a651f094d1804b8bf0.png)

AU adapter
![](https://b.stripecdn.com/docs-statics-srv/assets/20W_power_adapter_AU_prong.2e45ec22a8bd08b47b664da911d75cc1.png)

AU adapter

Stripe Reader T600 also ships with a USB-C cable. You can replace the cable or order an additional cable in the [Dashboard](https://dashboard.stripe.com/terminal/shop).

## T600 Stand 

If you want to mount your reader vertically, you can remove the countertop base with four screws to reveal a 75mm x 75mm VESA footprint. Any stand with this VESA footprint is compatible with the reader.

## See also

- [Set up Stripe Reader T600](https://docs.stripe.com/terminal/payments/setup-reader/stripe-reader-t600.md)
- [Stripe Reader T600 reference](https://docs.stripe.com/terminal/readers/stripe-reader-t600.md)
