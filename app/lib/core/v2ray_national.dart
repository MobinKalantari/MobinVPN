import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

/// The independent feed of V2ray ملی servers. It is separate from the app
/// update manifest (app_info.dart): updating server configs never changes
/// the app, its brand, or its own release version.
const v2rayNationalFeedUrl = String.fromEnvironment(
  'V2RAY_NATIONAL_FEED_URL',
  defaultValue:
      'https://raw.githubusercontent.com/MobinKalantari/MobinVPN/main/.github/v2ray-national/servers.json',
);

/// The product description shown in the V2ray ملی section.
const v2rayNationalDescription =
    'V2ray ملی؛ راهکاری برای تجربه اتصال سریع‌تر و پایدارتر به اینترنت، با تمرکز بر بهینه‌سازی ارتباط و حفظ اتصال در شرایط اختلال شبکه. عملکرد این سرویس به زیرساخت و دسترسی مسیرهای ارتباطی بستگی دارد.';

/// The contact handle for this section.
const v2rayNationalContact = '@MobinKalantari';

/// One server entry from the feed.
class V2rayNationalServer {
  const V2rayNationalServer({
    required this.name,
    required this.address,
    required this.port,
    this.note = '',
  });

  final String name;
  final String address;
  final int port;
  final String note;

  /// Parses and validates one entry; null when it is not valid.
  static V2rayNationalServer? fromJson(Object? value) {
    if (value is! Map<String, Object?>) {
      return null;
    }
    final address = value['address'];
    final port = value['port'];
    if (address is! String) {
      return null;
    }
    final trimmed = address.trim();
    if (trimmed.isEmpty ||
        !RegExp(r'^[A-Za-z0-9._:-]+$').hasMatch(trimmed)) {
      return null;
    }
    if (port is! int || port < 1 || port > 65535) {
      return null;
    }
    final name = value['name'];
    final note = value['note'];
    return V2rayNationalServer(
      name: name is String && name.trim().isNotEmpty ? name.trim() : trimmed,
      address: trimmed,
      port: port,
      note: note is String ? note.trim() : '',
    );
  }
}

/// The parsed feed: its servers and its metadata.
class V2rayNationalFeed {
  const V2rayNationalFeed({
    required this.servers,
    required this.updated,
    required this.contact,
    required this.notice,
  });

  final List<V2rayNationalServer> servers;
  final String updated;
  final String contact;
  final String notice;
}

/// Fetches the server feed independently of the app update check. HTTPS only
/// (plain HTTP is allowed only for loopback tests). The response is size
/// limited and every entry is validated before use.
Future<V2rayNationalFeed> fetchV2rayNationalFeed({
  String? url,
  String? proxy,
}) async {
  final target = url ?? v2rayNationalFeedUrl;
  final uri = Uri.tryParse(target);
  final loopback =
      uri != null && (uri.host == 'localhost' || uri.host == '127.0.0.1');
  if (uri == null ||
      uri.host.isEmpty ||
      !(uri.scheme == 'https' || (uri.scheme == 'http' && loopback))) {
    throw const FormatException('نشانی منبع کانفیگ معتبر نیست.');
  }
  final client = HttpClient()
    ..connectionTimeout = const Duration(seconds: 15)
    ..findProxy = (_) => proxy == null ? 'DIRECT' : 'PROXY $proxy; DIRECT';
  try {
    final req = await client.getUrl(uri).timeout(const Duration(seconds: 20));
    req.headers.set(HttpHeaders.acceptHeader, 'application/json');
    req.headers.set(HttpHeaders.userAgentHeader, 'MobinVPN-v2ray-national');
    final res = await req.close().timeout(const Duration(seconds: 20));
    if (res.statusCode != 200) {
      throw HttpException('HTTP ${res.statusCode}');
    }
    final bytes = BytesBuilder(copy: false);
    await for (final chunk in res.timeout(const Duration(seconds: 20))) {
      if (bytes.length + chunk.length > 256 * 1024) {
        throw const FormatException('فایل کانفیگ بیش از حد بزرگ است.');
      }
      bytes.add(chunk);
    }
    final json = jsonDecode(utf8.decode(bytes.takeBytes()));
    if (json is! Map<String, Object?>) {
      throw const FormatException('ساختار فایل کانفیگ درست نیست.');
    }
    final rawList = json['servers'];
    final servers = <V2rayNationalServer>[];
    if (rawList is List) {
      for (final item in rawList) {
        final server = V2rayNationalServer.fromJson(item);
        if (server != null) {
          servers.add(server);
        }
      }
    }
    final updated = json['updated'];
    final contact = json['contact'];
    final notice = json['notice'];
    return V2rayNationalFeed(
      servers: List.unmodifiable(servers),
      updated: updated is String ? updated : '',
      contact: contact is String ? contact : v2rayNationalContact,
      notice: notice is String ? notice : '',
    );
  } finally {
    client.close(force: true);
  }
}

/// Measures real TCP reachability and latency to [server] in milliseconds.
/// Returns null when the server does not answer within [timeout].
///
/// This is a reachability/latency check only: this build does not ship a
/// V2ray tunnel engine, so no traffic is tunnelled through the server.
Future<int?> pingV2rayServer(
  V2rayNationalServer server, {
  Duration timeout = const Duration(seconds: 5),
}) async {
  final watch = Stopwatch()..start();
  Socket? socket;
  try {
    socket = await Socket.connect(
      server.address,
      server.port,
      timeout: timeout,
    );
    watch.stop();
    return watch.elapsedMilliseconds;
  } on Object {
    return null;
  } finally {
    socket?.destroy();
  }
}
