<div align="center">

<img src="docs/images/banner.png" alt="MobinVPN" width="100%">

<img src="docs/images/logo.png" width="112" alt="MobinVPN">

# MobinVPN

**MobinVPN — تجربه‌ای متفاوت از اتصال، سرعت و پایداری.**

[![Release](https://img.shields.io/github/v/release/MobinKalantari/MobinVPN?style=flat-square&label=Version)](https://github.com/MobinKalantari/MobinVPN/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/MobinKalantari/MobinVPN/total?style=flat-square&logo=github&label=Downloads)](https://github.com/MobinKalantari/MobinVPN/releases)
[![License](https://img.shields.io/github/license/MobinKalantari/MobinVPN?style=flat-square&label=License)](LICENSE)
[![Telegram](https://img.shields.io/badge/Bot-%40MobinMeliConfigBot-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/MobinMeliConfigBot)

</div>

---

## معرفی

**MobinVPN** یک کلاینت VPN رایگان و متن‌باز است؛ ساخته‌شده بر پایهٔ هستهٔ متن‌باز ArmanVPN/Firefox VPN (مجوز GPL-3.0) و بازطراحی‌شده با هویت، رابط کاربری، سیستم آپدیت و مخزن اختصاصی MobinVPN.

این برنامه از حساب Firefox/Mozilla استفاده می‌کند و ترافیک را از سرورهای Mozilla (روی زیرساخت Fastly) با تونل‌های امن **HTTP/1.1، HTTP/2 و HTTP/3** عبور می‌دهد. برای **اندروید، ویندوز، لینوکس و مک**؛ رایگان و بدون تبلیغ.

> این یک پروژهٔ مستقل و غیررسمی است و هیچ وابستگی به Mozilla یا Fastly ندارد. (به بخش [مجوز و انتساب](#مجوز-و-انتساب) نگاه کنید.)

<p align="center"><img src="docs/images/social-preview.png" width="720" alt="MobinVPN"></p>

## امکانات

- ✈️ چندسکویی: اندروید، ویندوز، لینوکس و مک
- 📺 پشتیبانی از Android TV با کنترل از راه دور
- ⭐ رابط کاربری ساده، مدرن، فارسی و راست‌چین
- 🆓 رایگان؛ هر حساب Firefox ماهانه حجم مشخصی دارد
- 🌐 انتخاب سرور با تست تأخیر، یا انتخاب خودکار بهترین سرور
- ⚡ اتصال پایدار روی HTTP/1.1، HTTP/2 و HTTP/3
- 🦊 اثر انگشت TLS شبیه Firefox (uTLS)
- 🔀 مسیریابی هوشمند (تقسیم ترافیک) برای سایت‌ها و برنامه‌ها
- 🧱 عبور از شبکهٔ فیلترشده: فرگمنت TLS، پروکسی بالادستی و رله
- 💾 پشتیبان‌گیری و ورود از فایل
- 🔒 DNS رمزنگاری‌شده (DNS over HTTPS)
- 🌍 ۱۵ زبان، از جمله فارسی، انگلیسی، عربی، چینی و روسی
- 🌙 تم روشن و تیره
- 🔄 به‌روزرسانی خودکار برنامه

## بخش V2ray ملی

بخش **V2ray ملی** یک صفحهٔ مستقل و تبلیغاتی داخل برنامه است؛ مشابه صفحهٔ «درباره ما» و بدون موتور اتصال، سرور یا فید کانفیگ. در این صفحه لوگوی MobinVPN و هویت بصری برنامه نمایش داده می‌شود و متن زیر آمده است:

> برای خرید کانفیگ ملی، پایدار و پرسرعت به ربات مجموعه پیام دهید:

آیدی ربات: [@MobinMeliConfigBot](https://t.me/MobinMeliConfigBot)

با کلیک روی آیدی یا دکمهٔ «ورود به ربات خرید کانفیگ»، لینک `https://t.me/MobinMeliConfigBot` باز می‌شود: در صورت نصب بودن تلگرام در اپلیکیشن تلگرام و در غیر این صورت در نسخهٔ وب.

## دانلود

همهٔ خروجی‌ها در صفحهٔ [Releases](https://github.com/MobinKalantari/MobinVPN/releases/latest) منتشر می‌شوند.

| سیستم | فایل |
|---|---|
| اندروید | `MobinVPN-Android-universal.apk` (همهٔ گوشی‌ها) · `MobinVPN-Android-arm64-v8a.apk` · `MobinVPN-Android-armeabi-v7a.apk` · `MobinVPN-Android-x86_64.apk` |
| Windows (نصب‌کننده) | `MobinVPN-Windows-Setup-x64.exe` |
| Windows (پرتابل) | `MobinVPN-Windows-x64.zip` |
| لینوکس | `MobinVPN-Linux-x86_64.AppImage` · `MobinVPN-Linux-x86_64.deb` · `MobinVPN-Linux-x86_64.rpm` |
| هستهٔ لینوکس | `mobin-vpn-core-linux-amd64.tar.gz` |

**کدام فایل را دانلود کنم؟**

- **اندروید:** اگر مطمئن نیستید، نسخهٔ **universal** را بگیرید؛ روی همهٔ گوشی‌ها نصب می‌شود.
- **ویندوز:** **Setup** نصب‌کنندهٔ معمولی است؛ **Portable** نیازی به نصب ندارد.

## راهنمای نصب و استفاده

1. فایل مناسب سیستم خود را دانلود و نصب کنید.
2. برنامه را باز کنید و زبان و کشور خود را انتخاب کنید (در اولین اجرا).
3. در بخش **حساب‌ها** یک حساب Firefox اضافه کنید.
4. در بخش **سرورها** سرور پیشنهادی، سریع‌ترین، یا یک کشور را انتخاب کنید.
5. دکمهٔ اتصال را بزنید. برای قطع، همان دکمه را دوباره بزنید.

## راهنمای به‌روزرسانی

MobinVPN یک سیستم به‌روزرسانی مستقل دارد که فقط به GitHub Releases و مانیفست اختصاصی مخزن MobinVPN وابسته است:

- نسخهٔ فعلی برنامه با آخرین نسخهٔ منتشرشده مقایسه می‌شود.
- شمارهٔ نسخه و توضیحات تغییرات نسخهٔ جدید نمایش داده می‌شود.
- لینک دانلود معتبر برای همان سیستم‌عامل ارائه می‌شود.
- فایل دانلودی با مانیفست، SHA-256 و امضای دیجیتال (در صورت تنظیم کلید امضا) بررسی می‌شود و فایل خراب یا دست‌کاری‌شده پذیرفته نمی‌شود.
- اگر نصب ناموفق باشد، برنامه به نسخهٔ سالم قبلی برمی‌گردد.

این سیستم کاملاً مستقل است؛ هیچ داده‌ای از سرورها، کانفیگ‌ها یا صفحهٔ V2ray ملی روی نسخه، برند یا رابط کاربری برنامه اثر ندارد.

## راهنمای توسعه

- **اپ:** Flutter/Dart در پوشهٔ `app/`
- **هسته:** Go در پوشهٔ `core/`
- **اندروید:** Gradle + Kotlin + NDK در `app/android/`
- **ویندوز:** CMake + Inno Setup در `app/windows/`
- **بیلد خودکار:** `.github/workflows/build.yml` — تست، ساخت ویندوز/اندروید/لینوکس/مک و انتشار در Releases با تگ `v<version>`.

```bash
# تست‌ها و تحلیل (CI همین‌ها را اجرا می‌کند)
cd core && go vet ./... && go test ./...
cd app && flutter pub get && flutter analyze && flutter test
```

جزئیات بیشتر: [`app/README.md`](app/README.md) و [`core/README.md`](core/README.md).

## مستندات

- [CHANGELOG.md](CHANGELOG.md) — تاریخچهٔ تغییرات
- [CONTRIBUTING.md](CONTRIBUTING.md) — راهنمای مشارکت
- [SECURITY.md](SECURITY.md) — گزارش مسئلهٔ امنیتی

## مجوز و انتساب

این پروژه تحت **GNU General Public License v3.0 (GPL-3.0)** منتشر می‌شود. فایل [LICENSE](LICENSE) را ببینید.

این نرم‌افزار از پروژهٔ متن‌باز **ArmanVPN** (بر پایهٔ Firefox VPN) مشتق شده و مطابق مفاد GPL-3.0 به MobinVPN تغییر نام و تغییر داده شده است (اعلان تغییرات لازم طبق GPLv3 در [NOTICE](NOTICE) ثبت شده است). مجوز و انتساب پروژهٔ اصلی حفظ شده است.

قدردانی از پروژه‌های متن‌باز استفاده‌شده: Flutter، Go، quic-go، uTLS، sing-tun، gVisor، Aether، hev-socks5-tunnel، v2ray-rules-dat، iran-hosted-domains.

## ارتباط

- ربات فروش کانفیگ: [@MobinMeliConfigBot](https://t.me/MobinMeliConfigBot)
- گیت‌هاب رسمی: https://github.com/MobinKalantari/MobinVPN
