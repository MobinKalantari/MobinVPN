import 'package:material_ui/material_ui.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mobin_vpn/ui/v2ray_national_page.dart';

void main() {
  for (final brightness in Brightness.values) {
    testWidgets('V2ray ملی page shows brand, message and bot ($brightness)', (
      tester,
    ) async {
      await tester.pumpWidget(
        MaterialApp(
          theme: ThemeData(brightness: brightness),
          home: const Scaffold(body: V2rayNationalPage()),
        ),
      );
      await tester.pumpAndSettle();

      expect(find.text('MobinVPN'), findsOneWidget);
      expect(find.text('V2ray ملی'), findsOneWidget);
      expect(
        find.text(
          'برای خرید کانفیگ ملی، پایدار و پرسرعت به ربات مجموعه پیام دهید:',
        ),
        findsOneWidget,
      );
      expect(find.text('@MobinMeliConfigBot'), findsOneWidget);
      expect(find.text('ورود به ربات خرید کانفیگ'), findsOneWidget);
      // The old personal handle and the Persian brand name must be gone.
      expect(find.textContaining('Mobin27'), findsNothing);
      expect(find.textContaining('مبین'), findsNothing);
      // No server list, feed, or VPN controls on this promotional page.
      expect(find.byType(ListTile), findsNothing);
      expect(find.text('اتصال'), findsNothing);
      expect(find.text('قطع اتصال'), findsNothing);
    });
  }

  for (final size in const [Size(320, 568), Size(360, 640), Size(480, 800)]) {
    testWidgets('V2ray ملی page fits a narrow phone screen ($size)', (
      tester,
    ) async {
      tester.view.physicalSize = size;
      tester.view.devicePixelRatio = 1;
      addTearDown(tester.view.reset);
      await tester.pumpWidget(
        const MaterialApp(home: Scaffold(body: V2rayNationalPage())),
      );
      await tester.pumpAndSettle();
      expect(tester.takeException(), isNull);
      expect(find.text('@MobinMeliConfigBot'), findsOneWidget);
      expect(find.text('ورود به ربات خرید کانفیگ'), findsOneWidget);
    });
  }
}
