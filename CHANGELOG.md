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
- **V2ray ملی** section in the app: server list from an independent feed,
  real TCP latency test, session timer, automatic reconnect/switch, and a
  refresh-config action.
- Independent server-config feed (`.github/v2ray-national/servers.json`) and a
  separate CI workflow (`.github/workflows/server-config.yml`), fully separate
  from the app build/release workflow.
- New documentation: `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`,
  `SECURITY.md`, and `NOTICE` attribution.

### Notes
- The V2ray ملی section ships the **UI and independent config update** only.
  A real V2ray tunnel engine is not included in this release yet.
- Builds (APK/EXE/installer) are produced by GitHub Actions, not locally.
