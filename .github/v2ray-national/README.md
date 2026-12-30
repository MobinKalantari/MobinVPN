# V2ray ملی — server config feed

This folder holds the independent server feed for the **V2ray ملی** section of
MobinVPN. Updating this file updates server configs only. It never changes the
app, its brand, its UI, or the app update manifest.

The app reads:

`https://raw.githubusercontent.com/MobinKalantari/MobinVPN/main/.github/v2ray-national/servers.json`

## Format

```json
{
  "updated": "2026-12-30",
  "contact": "@MobinKalantari",
  "notice": "optional note",
  "servers": [
    {
      "name": "Example server",
      "address": "vpn.example.com",
      "port": 443,
      "note": "optional note"
    }
  ]
}
```

Rules enforced by the app:

- `address`: host name or IP; letters, digits, `.`, `_`, `:`, `-` only.
- `port`: integer between `1` and `65535`.
- Invalid entries are skipped; the rest still load.
- The file must be at most 256 KB and is fetched over HTTPS.

Only add servers you are allowed to use and that you actually operate. The
connection engine for V2ray tunnels is not part of this build yet; this feed
only supplies the server list and metadata.
