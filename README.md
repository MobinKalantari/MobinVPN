<div align="center">

<img src="docs/images/banner.png" alt="MobinVPN" width="100%">

<img src="docs/images/logo.png" width="112" alt="MobinVPN">

# MobinVPN · مبین وی‌پی‌ان

**مبین وی‌پی‌ان؛ تجربه‌ای متفاوت از اتصال، سرعت و پایداری.**

[![Release](https://img.shields.io/github/v/release/MobinKalantari/MobinVPN?style=flat-square&label=Version)](https://github.com/MobinKalantari/MobinVPN/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/MobinKalantari/MobinVPN/total?style=flat-square&logo=github&label=Downloads)](https://github.com/MobinKalantari/MobinVPN/releases)
[![License](https://img.shields.io/github/license/MobinKalantari/MobinVPN?style=flat-square&label=License)](LICENSE)
[![Telegram](https://img.shields.io/badge/Contact-%40MobinKalantari-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/MobinKalantari)

</div>

---

## معرفی

**MobinVPN (مبین وی‌پی‌ان)** یک کلاینت VPN رایگان و متن‌باز است؛ ساخته‌شده بر پایهٔ هستهٔ متن‌باز ArmanVPN/Firefox VPN (مجوز GPL-3.0) و بازطراحی‌شده با هویت، رابط کاربری، سیستم آپدیت و مخزن اختصاصی MobinVPN.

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

**V2ray ملی؛ راهکاری برای تجربه اتصال سریع‌تر و پایدارتر به اینترنت، با تمرکز بر بهینه‌سازی ارتباط و حفظ اتصال در شرایط اختلال شبکه. عملکرد این سرویس به زیرساخت و دسترسی مسیرهای ارتباطی بستگی دارد.**

در این نسخه، بخش **V2ray ملی** شامل موارد زیر است:

- نمایش سرورها از یک فایل کانفیگ مستقل
- دریافت و به‌روزرسانی مستقل کانفیگ‌ها (جدا از آپدیت برنامه)
- نمایش وضعیت، سرور انتخاب‌شده و زمان اتصال
- اندازه‌گیری تأخیر واقعی (بررسی TCP)
- تلاش خودکار برای حفظ/بازیابی اتصال و جابه‌جایی به سرور دیگر

> **صادقانه:** این نسخه فقط **رابط کاربری و سیستم به‌روزرسانی مستقل کانفیگ** بخش V2ray ملی را دارد. موتور تونل واقعی V2ray (پروتکل vless/vmess/xray) هنوز پیاده‌سازی نشده است؛ بنابراین «اتصال» در این بخش فعلاً به‌معنای بررسی دسترسی و انتخاب سرور است و ترافیک از تونل عبور نمی‌کند. عملکرد در زمان قطع کامل اینترنت بین‌الملل فقط با زیرساخت مناسب و تأیید عملی قابل ارائه است.

فایل کانفیگ و قالب آن: [`.github/v2ray-national/README.md`](.github/v2ray-national/README.md)

ارتباط: [@MobinKalantari](https://t.me/MobinKalantari)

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

MobinVPN **دو سیستم آپدیت کاملاً مستقل** دارد:

1. **آپدیت برنامه:** مرجع آن GitHub Releases مخزن MobinVPN است. نسخهٔ برنامه با مانیفست و امضای SHA-256 بررسی می‌شود و فایل خراب پذیرفته نمی‌شود. اگر نصب ناموفق باشد، برنامه به نسخهٔ سالم قبلی برمی‌گردد.
2. **آپدیت سرورها (V2ray ملی):** از فایل مستقل `.github/v2ray-national/servers.json` خوانده می‌شود و هیچ تغییری در نام، لوگو، رابط کاربری، تنظیمات یا نسخهٔ برنامه ایجاد نمی‌کند. گردش‌کار جداگانه: `.github/workflows/server-config.yml`.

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

- شناسهٔ ارتباطی: [@MobinKalantari](https://t.me/MobinKalantari)
- گیت‌هاب رسمی: https://github.com/MobinKalantari/MobinVPN
