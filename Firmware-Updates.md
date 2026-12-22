# Firmware Updates

Blipscope keeps itself up to date over the air (OTA) — there's nothing to plug in and no files to flash for normal use.

## How it works

Every firmware build carries a version number. Blipscope checks Valar Systems' [GitHub Releases](https://github.com/Valar-Systems/valar-scopes/releases) for the latest published version and compares it to what it's running. If the release is newer, it downloads the new firmware image, flashes it, and reboots into it automatically.

Blipscope checks for updates:

- **On every boot**, before it starts showing aircraft, and
- **Once a day** while it's left running, so always-on devices stay current without a restart.

Kits ship with firmware already installed and OTA enabled, so for most people updates simply arrive on their own.

## Related

- **[[Home]]** — feature overview
- [GitHub Releases](https://github.com/Valar-Systems/valar-scopes/releases) — published firmware versions
