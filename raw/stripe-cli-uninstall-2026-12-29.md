<!-- Source URL: https://docs.stripe.com/cli/uninstall -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Uninstall the Stripe CLI

Before uninstalling, run [stripe logout --all](https://docs.stripe.com/cli/logout.md) to remove your login credentials. Then delete the CLI installation directory and [configuration files](https://docs.stripe.com/cli/config.md) using the commands for your operating system.

The recommended installer puts the CLI in `~/.stripe/bin` on macOS and Linux, or `%USERPROFILE%\.stripe\bin` on Windows. If you set `STRIPE_INSTALL_DIR` during installation, use that directory instead.

Configuration files are in `~/.config/stripe` on macOS and Linux, or `%USERPROFILE%\.config\stripe` on Windows. If you set `XDG_CONFIG_HOME`, the commands use the `stripe` directory inside it.

> If you installed the CLI using an [alternate method](https://github.com/stripe/stripe-cli#installation), uninstall the same way.
