import 'dart:io';

import 'package:material_ui/material_ui.dart';

import '../platform.dart';
import 'widgets.dart';

/// The Telegram bot that sells dedicated V2ray national configs.
const v2rayNationalContact = '@MobinMeliConfigBot';

/// The Telegram chat opened from this page.
const v2rayNationalTelegramUrl = 'https://t.me/MobinMeliConfigBot';

/// The main message of the page.
const v2rayNationalMessage =
    'برای خرید کانفیگ ملی، پایدار و پرسرعت به ربات مجموعه پیام دهید:';

/// The button that opens the bot.
const v2rayNationalButton = 'ورود به ربات خرید کانفیگ';

/// The V2ray ملی page: a standalone promotional page, like About. It shows
/// the MobinVPN logo and name, the sales message, and the clickable Telegram
/// bot handle. It is not a VPN engine and has no server list or config.
class V2rayNationalPage extends StatelessWidget {
  const V2rayNationalPage({super.key});

  Future<void> _openTelegram(BuildContext context) async {
    // On Windows, try Telegram Desktop's own tg:// link first; if Telegram is
    // not installed, fall back to the web link. Android's https link opens
    // the Telegram app when installed, else the browser.
    if (Platform.isWindows) {
      try {
        await openUrl('tg://resolve?domain=MobinMeliConfigBot');
        return;
      } on Object {
        // Fall through to the web link.
      }
      if (!context.mounted) return;
    }
    await openLink(context, v2rayNationalTelegramUrl);
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final scheme = theme.colorScheme;
    final muted = theme.textTheme.bodyMedium?.copyWith(
      color: scheme.onSurfaceVariant,
      height: 1.7,
    );
    return Center(
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 560),
        child: ListView(
          padding: const EdgeInsets.fromLTRB(20, 28, 20, 32),
          children: [
            Card(
              child: Padding(
                padding: const EdgeInsets.symmetric(
                  horizontal: 24,
                  vertical: 28,
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.center,
                  children: [
                    const AppLogo(size: 104),
                    const SizedBox(height: 16),
                    Text(
                      'MobinVPN',
                      textDirection: TextDirection.ltr,
                      style: theme.textTheme.headlineSmall?.copyWith(
                        fontWeight: FontWeight.w800,
                        letterSpacing: 0.4,
                      ),
                    ),
                    const SizedBox(height: 16),
                    Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 14,
                        vertical: 10,
                      ),
                      decoration: BoxDecoration(
                        color: scheme.primaryContainer.withValues(alpha: 0.55),
                        borderRadius: BorderRadius.circular(14),
                      ),
                      child: Row(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          Icon(
                            Icons.bolt_rounded,
                            size: 18,
                            color: scheme.primary,
                          ),
                          const SizedBox(width: 8),
                          Flexible(
                            child: Text(
                              'V2ray ملی',
                              style: theme.textTheme.titleSmall?.copyWith(
                                fontWeight: FontWeight.w700,
                                color: scheme.onPrimaryContainer,
                              ),
                            ),
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(height: 22),
                    Text(
                      v2rayNationalMessage,
                      textAlign: TextAlign.center,
                      style: theme.textTheme.bodyLarge?.copyWith(
                        height: 1.9,
                        fontWeight: FontWeight.w500,
                      ),
                    ),
                    const SizedBox(height: 18),
                    // The bot handle itself: prominent, readable in both
                    // themes, and opens the Telegram chat when tapped.
                    Semantics(
                      button: true,
                      label: 'تلگرام $v2rayNationalContact',
                      child: Material(
                        color: scheme.primary,
                        borderRadius: BorderRadius.circular(16),
                        child: InkWell(
                          borderRadius: BorderRadius.circular(16),
                          onTap: () => _openTelegram(context),
                          child: Padding(
                            padding: const EdgeInsets.symmetric(
                              horizontal: 22,
                              vertical: 12,
                            ),
                            child: Wrap(
                              alignment: WrapAlignment.center,
                              crossAxisAlignment: WrapCrossAlignment.center,
                              spacing: 10,
                              runSpacing: 4,
                              children: [
                                Icon(
                                  Icons.smart_toy_rounded,
                                  size: 20,
                                  color: scheme.onPrimary,
                                ),
                                Text(
                                  v2rayNationalContact,
                                  textDirection: TextDirection.ltr,
                                  textAlign: TextAlign.center,
                                  style: theme.textTheme.titleMedium?.copyWith(
                                    color: scheme.onPrimary,
                                    fontWeight: FontWeight.w800,
                                    letterSpacing: 0.2,
                                  ),
                                ),
                              ],
                            ),
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(height: 16),
                    SizedBox(
                      width: double.infinity,
                      child: OutlinedButton.icon(
                        onPressed: () => _openTelegram(context),
                        icon: const Icon(Icons.forum_rounded, size: 20),
                        label: const Text(v2rayNationalButton),
                        style: OutlinedButton.styleFrom(
                          padding: const EdgeInsets.symmetric(vertical: 14),
                          textStyle: theme.textTheme.titleSmall?.copyWith(
                            fontWeight: FontWeight.w700,
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(height: 14),
                    Text(
                      'ربات رسمی فروش کانفیگ MobinVPN',
                      textAlign: TextAlign.center,
                      style: muted,
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
