import 'dart:async';
import 'dart:io';

import 'package:material_ui/material_ui.dart';

import '../core/v2ray_national.dart';

/// The V2ray ملی section: shows the servers from the independent feed,
/// measures their real latency, selects one, keeps a session timer, retries
/// automatically when the chosen server stops answering, and refreshes the
/// feed without touching the app itself.
///
/// This build provides the UI and the independent server-config update. It
/// does not include a V2ray tunnel engine yet, so "connect" means: pick a
/// server, confirm it answers, and keep watching it. No traffic is tunnelled
/// until the engine is added.
class V2rayNationalPage extends StatefulWidget {
  const V2rayNationalPage({super.key});

  @override
  State<V2rayNationalPage> createState() => _V2rayNationalPageState();
}

class _V2rayNationalPageState extends State<V2rayNationalPage> {
  V2rayNationalFeed? _feed;
  bool _loading = false;
  String? _error;

  /// Measured latency per server index; null means no answer.
  final Map<int, int?> _latency = {};
  bool _testing = false;

  int? _selected;
  bool _active = false;
  DateTime? _since;
  String _status = 'قطع';

  Timer? _ticker;
  Timer? _recover;

  @override
  void dispose() {
    _ticker?.cancel();
    _recover?.cancel();
    super.dispose();
  }

  Future<void> _load() async {
    setState(() {
      _loading = true;
      _error = null;
    });
    try {
      final feed = await fetchV2rayNationalFeed();
      if (!mounted) {
        return;
      }
      setState(() {
        _feed = feed;
        _loading = false;
        _latency.clear();
        if (_selected != null && _selected! >= feed.servers.length) {
          _selected = null;
          _active = false;
          _since = null;
          _status = 'قطع';
          _stopTimers();
        }
      });
      if (feed.servers.isNotEmpty) {
        unawaited(_pingAll());
      }
    } on Object catch (e) {
      if (!mounted) {
        return;
      }
      setState(() {
        _loading = false;
        _error = _describe(e);
      });
    }
  }

  String _describe(Object e) {
    if (e is SocketException || e is TimeoutException || e is TlsException) {
      return 'اتصال به منبع کانفیگ برقرار نشد. اینترنت را بررسی کنید.';
    }
    if (e is FormatException) {
      return e.message.toString();
    }
    if (e is HttpException) {
      return 'منبع کانفیگ پاسخ درست نداد (${e.message}).';
    }
    return 'دریافت کانفیگ‌ها انجام نشد.';
  }

  Future<void> _pingAll() async {
    final feed = _feed;
    if (feed == null || _testing) {
      return;
    }
    setState(() => _testing = true);
    for (var i = 0; i < feed.servers.length; i++) {
      final ms = await pingV2rayServer(feed.servers[i]);
      if (!mounted) {
        return;
      }
      setState(() => _latency[i] = ms);
    }
    if (mounted) {
      setState(() => _testing = false);
    }
  }

  void _stopTimers() {
    _ticker?.cancel();
    _ticker = null;
    _recover?.cancel();
    _recover = null;
  }

  void _startTimers() {
    _stopTimers();
    _ticker = Timer.periodic(const Duration(seconds: 1), (_) {
      if (mounted) {
        setState(() {});
      }
    });
    _recover = Timer.periodic(const Duration(seconds: 20), (_) {
      unawaited(_recoverOnce());
    });
  }

  Future<void> _recoverOnce() async {
    final feed = _feed;
    final current = _selected;
    if (!_active || feed == null || current == null) {
      return;
    }
    final ms = await pingV2rayServer(feed.servers[current]);
    if (!mounted) {
      return;
    }
    if (ms != null) {
      setState(() => _latency[current] = ms);
      return;
    }
    // Try the next reachable server automatically.
    setState(() => _status = 'بازیابی خودکار اتصال…');
    for (var step = 1; step < feed.servers.length; step++) {
      final next = (current + step) % feed.servers.length;
      final nextMs = await pingV2rayServer(feed.servers[next]);
      if (!mounted) {
        return;
      }
      if (nextMs != null) {
        setState(() {
          _selected = next;
          _latency[next] = nextMs;
          _since = DateTime.now();
          _status = 'متصل (بررسی‌شده)';
        });
        return;
      }
    }
    if (!mounted) {
      return;
    }
    setState(() {
      _active = false;
      _status = 'سرور پاسخ نداد؛ اتصال متوقف شد';
      _stopTimers();
    });
  }

  Future<void> _connect(int index) async {
    final feed = _feed;
    if (feed == null) {
      return;
    }
    setState(() {
      _selected = index;
      _status = 'در حال بررسی سرور…';
    });
    final ms = await pingV2rayServer(feed.servers[index]);
    if (!mounted) {
      return;
    }
    setState(() {
      _latency[index] = ms;
      if (ms == null) {
        _active = false;
        _since = null;
        _status = 'سرور در دسترس نیست';
      } else {
        _active = true;
        _since = DateTime.now();
        _status = 'متصل (بررسی‌شده)';
      }
    });
    if (_active) {
      _startTimers();
    }
  }

  void _disconnect() {
    _stopTimers();
    setState(() {
      _active = false;
      _since = null;
      _status = 'قطع';
    });
  }

  String _duration(DateTime since) {
    final d = DateTime.now().difference(since);
    String two(int n) => n.toString().padLeft(2, '0');
    return '${two(d.inHours)}:${two(d.inMinutes % 60)}:${two(d.inSeconds % 60)}';
  }

  String _latencyText(int index) {
    if (_testing && !_latency.containsKey(index)) {
      return '…';
    }
    final ms = _latency[index];
    if (ms == null) {
      return 'بی‌پاسخ';
    }
    return '$ms میلی‌ثانیه';
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final muted = theme.textTheme.bodySmall?.copyWith(
      color: theme.colorScheme.onSurfaceVariant,
    );
    final feed = _feed;
    final servers = feed?.servers ?? const <V2rayNationalServer>[];
    final chosen = _selected != null && _selected! < servers.length
        ? servers[_selected!]
        : null;
    return ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Text('V2ray ملی', style: theme.textTheme.headlineSmall),
        const SizedBox(height: 8),
        Card(
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  v2rayNationalDescription,
                  style: theme.textTheme.bodyMedium,
                ),
                const SizedBox(height: 8),
                Text('ارتباط: $v2rayNationalContact', style: muted),
              ],
            ),
          ),
        ),
        const SizedBox(height: 12),
        Card(
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Icon(
                      Icons.info_outline_rounded,
                      size: 18,
                      color: theme.colorScheme.primary,
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        'این بخش رابط کاربری و به‌روزرسانی مستقل کانفیگ را فراهم می‌کند؛ موتور تونل واقعی V2ray در این نسخه فعال نیست و «اتصال» به‌معنای بررسی دسترسی و انتخاب سرور است.',
                        style: muted,
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 10),
                Wrap(
                  spacing: 8,
                  runSpacing: 8,
                  children: [
                    FilledButton.icon(
                      onPressed: _loading ? null : _load,
                      icon: const Icon(Icons.refresh_rounded, size: 18),
                      label: const Text('دریافت کانفیگ‌ها'),
                    ),
                    OutlinedButton.icon(
                      onPressed: servers.isEmpty || _testing
                          ? null
                          : () => _pingAll(),
                      icon: const Icon(Icons.speed_rounded, size: 18),
                      label: const Text('تست تأخیر'),
                    ),
                  ],
                ),
                if (_error != null) ...[
                  const SizedBox(height: 8),
                  Text(_error!, style: muted),
                ],
              ],
            ),
          ),
        ),
        const SizedBox(height: 12),
        Card(
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text('وضعیت اتصال', style: theme.textTheme.titleSmall),
                const SizedBox(height: 8),
                _row('وضعیت', _status),
                _row('سرور', chosen?.name ?? '—'),
                _row(
                  'مدت اتصال',
                  _active && _since != null ? _duration(_since!) : '—',
                ),
                _row(
                  'تأخیر',
                  _selected != null ? _latencyText(_selected!) : '—',
                ),
                _row('سرعت', '—'),
                const SizedBox(height: 10),
                Row(
                  children: [
                    Expanded(
                      child: _active
                          ? OutlinedButton.icon(
                              onPressed: _disconnect,
                              icon: const Icon(
                                Icons.power_settings_new_rounded,
                                size: 18,
                              ),
                              label: const Text('قطع اتصال'),
                            )
                          : FilledButton.icon(
                              onPressed: _selected == null
                                  ? null
                                  : () => _connect(_selected!),
                              icon: const Icon(
                                Icons.power_settings_new_rounded,
                                size: 18,
                              ),
                              label: const Text('اتصال'),
                            ),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ),
        const SizedBox(height: 16),
        Text('سرورها', style: theme.textTheme.titleSmall),
        const SizedBox(height: 8),
        if (_loading)
          const Padding(
            padding: EdgeInsets.all(24),
            child: Center(child: CircularProgressIndicator()),
          )
        else if (servers.isEmpty)
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Text(
                'هنوز سروری در فایل کانفیگ نیست. کانفیگ‌ها را به‌روزرسانی کنید یا سرورها را در منبع قرار دهید.',
                style: muted,
              ),
            ),
          )
        else
          Card(
            child: Column(
              children: [
                for (var i = 0; i < servers.length; i++) ...[
                  if (i > 0) const Divider(height: 1),
                  ListTile(
                    selected: _selected == i,
                    leading: const Icon(Icons.hub_rounded),
                    title: Text(servers[i].name),
                    subtitle: Text(
                      servers[i].note.isEmpty
                          ? '${servers[i].address}:${servers[i].port}'
                          : '${servers[i].address}:${servers[i].port} · ${servers[i].note}',
                    ),
                    trailing: Text(_latencyText(i), style: muted),
                    onTap: () => _connect(i),
                  ),
                ],
              ],
            ),
          ),
      ],
    );
  }

  Widget _row(String label, String value) => Padding(
    padding: const EdgeInsets.symmetric(vertical: 3),
    child: Row(
      children: [
        Expanded(
          child: Text(label, style: Theme.of(context).textTheme.bodyMedium),
        ),
        Text(
          value,
          style: Theme.of(context).textTheme.bodyMedium?.copyWith(
            fontWeight: FontWeight.w600,
          ),
        ),
      ],
    ),
  );
}
