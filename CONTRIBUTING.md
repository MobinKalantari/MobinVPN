# Contributing to MobinVPN

Thank you for your interest in MobinVPN. This is an independent, GPL-3.0
project.

## Ways to help

- Report bugs and connection problems with clear steps and logs (Settings → Logs).
- Improve translations in `app/lib/l10n/`.
- Improve the V2ray ملی server feed format and documentation.
- Build and test releases through GitHub Actions.

## Development

- App: Flutter/Dart in `app/` (`flutter analyze`, `flutter test`).
- Core: Go in `core/` (`go vet ./...`, `go test ./...`).
- Android: `app/android/` (Kotlin + Gradle + NDK).
- Windows: `app/windows/` (CMake + Inno Setup).

See `app/README.md` and `core/README.md` for build details.

## Pull requests

1. Keep changes focused and describe what they do and why.
2. Do not add or keep branding from the original project in user-facing text.
3. Do not commit secrets, signing keys, or personal tokens.
4. Keep legal notices, the `LICENSE`, and the attribution in `NOTICE`.
5. Make sure `flutter analyze` and `go vet`/`go test` pass in CI.

## Contact

Telegram: [@MobinKalantari](https://t.me/MobinKalantari)
