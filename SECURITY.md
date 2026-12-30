# Security Policy

## Reporting a vulnerability

Please report security issues privately through GitHub's security advisories
("Report a vulnerability" on the repository's Security tab) instead of opening
a public issue. Include the version, platform, clear steps, and any relevant
logs. Do not include passwords, tokens, or account data.

## Design notes

- The local core API listens on loopback and is protected by a per-run local
  token.
- App updates are validated (version manifest + SHA-256 + signature where a
  signing key is configured).
- The V2ray ملی page is informational only: it opens the official Telegram
  link and has no server list, config feed, or network requests of its own.
- No secrets, signing keys, or account tokens are shipped in the source tree.

## Supported versions

Security fixes are applied to the latest release on the `main` branch.
