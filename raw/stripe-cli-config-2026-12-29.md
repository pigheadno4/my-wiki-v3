<!-- Source URL: https://docs.stripe.com/cli/config -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## config

Set, unset, or list the configurable options for the Stripe CLI. You can also open the config file in your default editor.

All commands support the `--project-name` [global flag](https://docs.stripe.com/cli/flags.md). Each project can have its own unique set of options.

**Command:** `stripe config`

### Flags

- `-e, --edit`
  Opens the configuration file in your default editor.

- `--list`
  Lists all configured options (including defaults).

- `--set <option> <value>`
  Set a value for the specified configuration option.

- `--unset <option>`
  Unset the configuration option and remove the key-value pair from the configuration file.

### Examples

**Set a configuration option**

```sh
stripe config --set color on
```

**Unset a configuration option**

```sh
stripe config --unset color
```

**List the currently configured options**

```sh
stripe config --list
```

```
config_version = 2

[profiles.default]
  color = "on"
  device_name = "st-stripe1"
```
