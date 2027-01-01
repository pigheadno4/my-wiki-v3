<!-- Source URL: https://docs.stripe.com/cli/completion -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## completion

The Stripe CLI supports command autocompletion for Bash, fish, and zsh, on macOS and Linux. This command creates a new shell completion script, then prints instructions on how to add it to your profile.

> Autocompletion isn't supported on Windows.

**Command:** `stripe completion`

### Flags

- `--shell <platform>`
  Optional. The shell for which to generate the autodetection commands. If you don't use this flag, the CLI attempts to detect the platform automatically.
    - `bash`
      Use for Bash environments.
    - `fish`
      Use for fish environments.
    - `zsh`
      Use for zsh environments.

### Examples

**Basic usage**

```sh
stripe completion
```

**Specify a shell**

```sh
stripe completion --shell zsh
```
