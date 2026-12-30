# Changelog

All notable changes to MobinVPN are recorded here.

## [1.0.24] — 2026-12-30

First MobinVPN-branded release, derived from the open-source ArmanVPN client
(GPL-3.0).

### Changed
- Full rebrand from ArmanVPN to **MobinVPN** across the Flutter app, Go core,
  Android (package `com.mobinkalantari.mobinkvpn`), Windows installer, Linux and
  macOS builds, localizations, and scripts.
- New MobinVPN logo: an M-crest with a cyan connection node on an indigo-to-cyan
  tile. The logo is now used for the app icon, Android adaptive and themed
  icons, splash screen, Windows ICO, macOS icon, Linux icon, tray icons, web
  panel icon, README logo, banner, and social preview. Every asset is generated
  by `app/tool/app_icons.py` and the mark also exists as SVG.
- The brand name is always written **MobinVPN** (English) in the UI, including
  the Persian localization; no Persian brand name is shown.
- App update repository and manifest point to `MobinKalantari/MobinVPN`.
- Signing environment variable standardized to `MOBIN_VPN_SIGNING_KEY`.

### Added
- **V2ray ملی** page: a standalone promotional page (like About) with the
  MobinVPN logo and name, the purchase message, the clickable Telegram bot
  `@MobinMeliConfigBot`, and the «ورود به ربات خرید کانفیگ» button that opens
  `https://t.me/MobinMeliConfigBot` (Telegram app if installed, else the web
  page). It has no VPN engine, server list, or config feed.
- Android `<queries>` entries for `https`, `http`, and `tg` links so opening
  the Telegram bot and web pages works on Android 11 and later.
- New documentation: `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`,
  `SECURITY.md`, and `NOTICE` attribution.

### Removed
- The earlier V2ray ملی server-feed module, feed files, and separate
  server-config workflow, because the section is promotional only.
- Personal creator names and handles from public app screens, docs, and
  installer metadata. The GPL-3.0 license and the original project attribution
  in `NOTICE` are preserved.

### Notes
- Builds (APK/EXE/installer) are produced by GitHub Actions, not locally.
