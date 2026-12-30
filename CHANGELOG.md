# Changelog

All notable changes to MobinVPN are recorded here.

## [1.0.24] — 2026-12-30

First MobinVPN-branded release, derived from the open-source ArmanVPN client
(GPL-3.0).

### Changed
- Full rebrand from ArmanVPN to **MobinVPN** across the Flutter app, Go core,
  Android (package `com.mobinkalantari.mobinkvpn`), Windows installer, Linux and
  macOS builds, localizations, and scripts.
- New MobinVPN logo, banner, social preview, SVG, Windows ICO, and Android
  launcher icons (adaptive + legacy).
- Persian app name set to **مبین وی‌پی‌ان**.
- App update repository and manifest point to `MobinKalantari/MobinVPN`.
- Signing environment variable standardized to `MOBIN_VPN_SIGNING_KEY`.

### Added
- **V2ray ملی** page: a standalone promotional page (like About) with the
  MobinVPN logo, brand, purchase message, a clickable `@Mobin27` handle, and an
  «ارتباط در تلگرام» button that opens `https://t.me/Mobin27` (Telegram app if
  installed, else the web page). It has no VPN engine, server list, or config
  feed.
- New documentation: `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`,
  `SECURITY.md`, and `NOTICE` attribution.

### Removed
- The earlier V2ray ملی server-feed module, feed files, and separate
  server-config workflow, because the section is promotional only.

### Notes
- Builds (APK/EXE/installer) are produced by GitHub Actions, not locally.
