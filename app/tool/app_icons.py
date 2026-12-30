"""Makes every icon and brand image of MobinVPN from its own symbol, which
it draws itself (mark()): a single continuous M-crest -- the M's two peaks
and the shield's pointed base in one rounded stroke -- with a glowing cyan
connection node in its centre. The tile is that mark, white, on a deep
indigo-to-cyan gradient rounded square (the app's violet accent and cyan
secondary), which reads on light and dark backgrounds alike.

Generated files:

- Android (android/app/src/main/res): adaptive icon background (gradient)
  and foreground (the mark) layers for Android 8+, legacy ic_launcher.png
  tiles, the status bar icon (drawable/ic_stat_logo.xml), the themed
  monochrome layer (drawable/ic_launcher_monochrome.xml), the splash logo
  (drawable-nodpi/launch_image.png), and the Android TV banner (320 x 180).
- macOS (macos/Runner/Assets.xcassets/AppIcon.appiconset): the tile in
  Apple's grid (rounded square of 824 in 1024, with shadow).
- Windows (windows/runner/resources/app_icon.ico): the tile in every size.
- The core (core/internal/desktop/appicon.ico, web icon.png).
- The Linux app icon (linux/runner/resources/app_icon.png).
- The app logo (assets/logo.png) and its SVG (assets/logo.svg).
- The tray icons (assets/tray and core/internal/desktop/tray): the tile
  with a state dot; busy frames pulse the dot.
- The documentation branding: docs/images/logo.png, logo.svg, banner.png
  (1600 x 400) and social-preview.png (1280 x 640).

Run from app/ after changing the symbol or the colours (needs Pillow):

    python tool/app_icons.py
"""
import os

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..')
CORE = os.path.join(APP, '..', 'core')
RES = os.path.join(APP, 'android', 'app', 'src', 'main', 'res')
DOCS = os.path.join(APP, '..', 'docs', 'images')

MASTER = 1024
K = 2  # the master is drawn at 2048 px and reduced, for smooth edges
DENSITY = {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}
WINDOWS_SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]
MACOS_SIZES = [16, 32, 64, 128, 256, 512, 1024]
TRAY_SIZES = [16, 20, 24, 32, 48, 64]

# The symbol on the 1024 grid, centred on (512, 512): M-crest points and the
# node at the bottom of the M's valley. The stroke has round caps and joins.
POINTS = [(300, 589), (300, 267), (512, 487), (724, 267), (724, 589), (512, 757)]
CLOSED = POINTS + [POINTS[0]]
STROKE = 96
NODE = (512, 487)
NODE_RING = (14, 24, 69)      # deep navy ring around the node
NODE_DOT = (34, 211, 238)     # cyan connection node

# The gradient of the tile: deep indigo, brand violet, then cyan.
C1, C2, C3 = (0x23, 0x1B, 0x73), (0x4F, 0x46, 0xE5), (0x12, 0xA8, 0xE0)
WHITE = (255, 255, 255, 255)

# The visible mark's share of the 108 dp adaptive canvas: about 70% of the
# middle 72 dp the launcher shows.
ART = 0.46
MARK_BOX = (POINTS[0][0] - STROKE // 2, POINTS[1][1] - STROKE // 2,
            POINTS[3][0] + STROKE // 2, POINTS[5][1] + STROKE // 2)
MARK_W = MARK_BOX[2] - MARK_BOX[0]

ADAPTIVE = '''<?xml version="1.0" encoding="utf-8"?>
<!-- The launcher icon on Android 8+: the mark over the gradient;
     the launcher crops both layers to its own shape. On Android 13+
     with themed icons, the monochrome layer in the theme's colors.
     Made by tool/app_icons.py. -->
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@mipmap/ic_launcher_background" />
    <foreground android:drawable="@mipmap/ic_launcher_foreground" />
    <monochrome android:drawable="@drawable/ic_launcher_monochrome" />
</adaptive-icon>
'''


def gradient(size, c1=C1, c2=C2, c3=C3):
    """A diagonal three-stop gradient on a size x size RGBA image."""
    w = h = size
    img = Image.new('RGB', (w, h))
    px = img.load()
    denom = 2 * (size - 1) if size > 1 else 1
    for y in range(h):
        for x in range(w):
            t = (x + y) / denom
            if t < 0.5:
                u = t * 2
                r, g, b = (round(c1[i] + (c2[i] - c1[i]) * u) for i in range(3))
            else:
                u = (t - 0.5) * 2
                r, g, b = (round(c2[i] + (c3[i] - c2[i]) * u) for i in range(3))
            px[x, y] = (r, g, b)
    return img.convert('RGBA')


def mark_alpha(size):
    """The mark (stroke and node) as an L mask on a size x size canvas,
    centred, with the node's ring and dot cut out so the background shows
    through the ring and the node stays a separate colour layer."""
    img = Image.new('L', (size, size), 0)
    d = ImageDraw.Draw(img)
    s = size / MASTER
    pts = [(x * s, y * s) for x, y in CLOSED]
    w = round(STROKE * s)
    d.line(pts, fill=255, width=w, joint='curve')
    r = w / 2
    for x, y in pts:
        d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    cx, cy = NODE[0] * s, NODE[1] * s
    rr = round(44 * s)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=0)
    return img


def node_layers(size):
    """The node's ring and cyan dot on transparent, centred at NODE."""
    s = size / MASTER
    cx, cy = NODE[0] * s, NODE[1] * s
    ring = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ring)
    r1 = round(44 * s)
    dr.ellipse([cx - r1, cy - r1, cx + r1, cy + r1], fill=NODE_RING + (255,))
    dot = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dot)
    r2 = round(27 * s)
    dd.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=NODE_DOT + (255,))
    return ring, dot


def symbol(size):
    """The mark alone, white with its cyan node, transparent elsewhere."""
    mask = mark_alpha(size)
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    img.paste(Image.new('RGBA', (size, size), WHITE), (0, 0), mask)
    ring, dot = node_layers(size)
    img.alpha_composite(ring)
    img.alpha_composite(dot)
    return img


def _tile_master():
    """The full 2048 px master of the tile (rounded gradient square, mark,
    node, subtle glow and rim), to be reduced for every output."""
    n = MASTER * K
    out = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    mask = Image.new('L', (n, n), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, n - 1, n - 1], radius=round(n * 0.225), fill=255)
    out.paste(gradient(n), (0, 0), mask)

    # A soft highlight at the top-left, and a faint rim inside the edge.
    hl = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    ImageDraw.Draw(hl).ellipse(
        [-n * 0.25, -n * 0.35, n * 0.7, n * 0.55], fill=(255, 255, 255, 26))
    hl = hl.filter(ImageFilter.GaussianBlur(n * 0.08))
    out.alpha_composite(Image.composite(
        hl, Image.new('RGBA', (n, n), (0, 0, 0, 0)), mask))
    rim = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    inset = round(n * 0.018)
    ImageDraw.Draw(rim).rounded_rectangle(
        [inset, inset, n - 1 - inset, n - 1 - inset],
        radius=round(n * 0.21), outline=(255, 255, 255, 46),
        width=round(n * 0.009))
    out.alpha_composite(rim)

    # The mark: a subtle shadow, the white mark, then its node.
    mask_img = mark_alpha(n)
    shadow = mask_img.filter(ImageFilter.GaussianBlur(round(n * 0.025)))
    shadow_img = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    shadow_img.putalpha(shadow.point(lambda a: int(a * 0.30)))
    out.alpha_composite(shadow_img)
    out.paste(Image.new('RGBA', (n, n), WHITE), (0, 0), mask_img)
    ring, dot = node_layers(n)
    out.alpha_composite(ring)
    out.alpha_composite(dot)
    return out


_TILE_MASTER = None


def tile_art(size=MASTER):
    """The tile (rounded gradient square with the mark), [size] px."""
    global _TILE_MASTER
    if _TILE_MASTER is None:
        _TILE_MASTER = _tile_master()
    if size == MASTER:
        return _TILE_MASTER.resize((MASTER, MASTER), Image.LANCZOS)
    return _TILE_MASTER.resize((size, size), Image.LANCZOS)


def mark_layer(size, share):
    """The mark alone, its larger side [share] of [size], centred on a
    transparent [size] x [size] layer (the adaptive foreground)."""
    full = symbol(MASTER)
    art = full.crop(full.getchannel('A').getbbox())
    scale = size * share / max(art.size)
    w, h = max(1, round(art.width * scale)), max(1, round(art.height * scale))
    layer = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    layer.alpha_composite(art.resize((w, h), Image.LANCZOS),
                          ((size - w) // 2, (size - h) // 2))
    return layer


def android_legacy(size):
    """Legacy launcher icon: the tile in the adaptive icon's visible middle
    (the mark at ART of 108 dp, cropped to the middle 72 dp), rounded."""
    canvas = round(size * 108 / 72)
    full = Image.new('RGBA', (canvas, canvas), (0, 0, 0, 0))
    bg = gradient(canvas)
    full.paste(bg, (0, 0), Image.new('L', (canvas, canvas), 255))
    full.alpha_composite(mark_layer(canvas, ART))
    # The visible middle 72 dp, then cropped to the icon's own square.
    cut = (canvas - size) // 2
    square = full.crop((cut, cut, cut + size, cut + size))
    mask = Image.new('L', (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, size - 1, size - 1], radius=round(size * 0.2), fill=255)
    out = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    out.paste(square, (0, 0), mask)
    return out


def android():
    for dpi, k in DENSITY.items():
        folder = os.path.join(RES, 'mipmap-' + dpi)
        os.makedirs(folder, exist_ok=True)
        px = round(108 * k)
        # The background is full-bleed (the launcher masks it).
        gradient(px).save(os.path.join(folder, 'ic_launcher_background.png'), optimize=True)
        mark_layer(px, ART).save(os.path.join(folder, 'ic_launcher_foreground.png'), optimize=True)
        android_legacy(round(48 * k)).save(os.path.join(folder, 'ic_launcher.png'), optimize=True)
    folder = os.path.join(RES, 'mipmap-anydpi-v26')
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, 'ic_launcher.xml'), 'w', newline='\n') as f:
        f.write(ADAPTIVE)
    # Splash screen logo (pre-Android 12; Android 12+ uses the app icon).
    splash = os.path.join(RES, 'drawable-nodpi')
    os.makedirs(splash, exist_ok=True)
    tile_art(256).save(os.path.join(splash, 'launch_image.png'), optimize=True)
    # Vector drawables for the status bar and themed icon.
    write_vector_icons()
    tv_banner()


def write_vector_icons():
    path = 'M' + ' L'.join('%d,%d' % p for p in POINTS) + ' Z'
    circle = ('M%d,%d m-%d,0 a%d,%d 0 1 0 %d,0 a%d,%d 0 1 0 -%d,0'
              % (NODE[0], NODE[1], 44, 44, 44, 88, 44, 44, 88))
    # Status bar icon: viewport 1024, mark enlarged around the centre.
    stat = '''<?xml version="1.0" encoding="utf-8"?>
<!-- The notification's small icon and the Quick Settings tile's: the
     M-crest mark (tool/app_icons.py), white on transparent. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="1024"
    android:viewportHeight="1024">
    <group
        android:pivotX="512"
        android:pivotY="512"
        android:scaleX="1.35"
        android:scaleY="1.35">
        <path
            android:strokeColor="#FFFFFFFF"
            android:strokeWidth="%d"
            android:strokeLineCap="round"
            android:strokeLineJoin="round"
            android:fillColor="#00000000"
            android:pathData="%s" />
        <path
            android:fillColor="#FFFFFFFF"
            android:pathData="M512,443 m-42,0 a42,42 0 1 0 84,0 a42,42 0 1 0 -84,0" />
    </group>
</vector>
''' % (STROKE, path)
    with open(os.path.join(RES, 'drawable', 'ic_stat_logo.xml'), 'w', newline='\n') as f:
        f.write(stat)
    # The themed monochrome layer: mark on the 108 dp adaptive canvas, at
    # ART of the canvas, centred.
    s = (ART * 108) / MARK_W
    t = 54 - s * 512
    mono = '''<?xml version="1.0" encoding="utf-8"?>
<!-- The launcher icon's monochrome layer (Android 13+ themed icons): the
     M-crest mark on the adaptive icon's 108 dp canvas, centered.
     Made by tool/app_icons.py. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <group
        android:translateX="%.3f"
        android:translateY="%.3f"
        android:scaleX="%.4f"
        android:scaleY="%.4f">
        <path
            android:strokeColor="#FFFFFFFF"
            android:strokeWidth="%d"
            android:strokeLineCap="round"
            android:strokeLineJoin="round"
            android:fillColor="#00000000"
            android:pathData="%s" />
    </group>
</vector>
''' % (t, t, s, s, STROKE, path)
    with open(os.path.join(RES, 'drawable', 'ic_launcher_monochrome.xml'), 'w', newline='\n') as f:
        f.write(mono)


def font(name, size):
    return ImageFont.truetype(os.path.join(APP, 'assets', 'fonts', name), size)


def centered_text(draw, xy, text, fnt, fill, spacing=0):
    """Draw text with optional letter spacing, centred on the x of xy and
    anchored at its top y."""
    if not spacing:
        left, top, right, bottom = draw.textbbox((0, 0), text, font=fnt)
        draw.text((xy[0] - (right - left) / 2 - left, xy[1] - top), text, font=fnt, fill=fill)
        return right - left
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = xy[0] - total / 2
    left, top, _, _ = draw.textbbox((0, 0), 'M', font=fnt)
    for ch, w in zip(text, widths):
        draw.text((x, xy[1] - top), ch, font=fnt, fill=fill)
        x += w + spacing
    return total


def tv_banner():
    """Android TV's banner (320 x 180): the tile and the name."""
    w, h = 320, 180
    out = Image.new('RGBA', (w, h), (0x0F, 0x15, 0x33, 255))
    d = ImageDraw.Draw(out)
    for y in range(h):
        t = y / (h - 1)
        c = tuple(round(a + (b - a) * t)
                  for a, b in zip((0x1B, 0x22, 0x52), (0x0B, 0x10, 0x27)))
        d.line([(0, y), (w, y)], fill=c + (255,))
    logo = tile_art(92)
    fnt = font('Inter/Inter-Bold.ttf', 33)
    name = 'MobinVPN'
    left, top, right, bottom = d.textbbox((0, 0), name, font=fnt)
    gap = 14
    x = (w - (logo.width + gap + right - left)) // 2
    out.alpha_composite(logo, (x, (h - logo.height) // 2))
    d.text((x + logo.width + gap - left, (h - (bottom - top)) // 2 - top),
           name, font=fnt, fill=WHITE)
    folder = os.path.join(RES, 'drawable-xhdpi')
    os.makedirs(folder, exist_ok=True)
    out.save(os.path.join(folder, 'banner.png'), optimize=True)


def crisp(art, size):
    image = art.resize((size, size), Image.LANCZOS)
    alpha = image.getchannel('A')
    rgb = image.convert('RGB').filter(
        ImageFilter.UnsharpMask(radius=0.6 if size <= 24 else 0.8, percent=110, threshold=0))
    rgb = ImageEnhance.Color(ImageEnhance.Contrast(rgb).enhance(1.04)).enhance(1.06)
    out = rgb.convert('RGBA')
    out.putalpha(alpha)
    return out


def write_ico(path, art):
    images = [crisp(art, n) if n <= 48 else art.resize((n, n), Image.LANCZOS)
              for n in WINDOWS_SIZES]
    images[-1].save(path, format='ICO', sizes=[(n, n) for n in WINDOWS_SIZES],
                    append_images=images[:-1])


def macos_icon():
    """The 1024 px macOS icon: the tile, 824 px with rounded corners, over
    a soft shadow."""
    size, body = 1024, 824
    off = (size - body) // 2
    mask = Image.new('L', (body, body), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, body - 1, body - 1], radius=round(body * 0.225), fill=255)
    shadow = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 96), (off, off + 12), mask)
    out = shadow.filter(ImageFilter.GaussianBlur(14))
    face = Image.new('RGBA', (body, body), (0, 0, 0, 0))
    face.paste(tile_art(MASTER).resize((body, body), Image.LANCZOS), (0, 0), mask)
    out.paste(face, (off, off), mask)
    return out


def macos():
    folder = os.path.join(APP, 'macos', 'Runner', 'Assets.xcassets', 'AppIcon.appiconset')
    big = macos_icon()
    for n in MACOS_SIZES:
        big.resize((n, n), Image.LANCZOS).save(
            os.path.join(folder, 'app_icon_%d.png' % n), optimize=True)


def windows():
    write_ico(os.path.join(APP, 'windows', 'runner', 'resources', 'app_icon.ico'),
              tile_art(MASTER))


def linux():
    tile_art(256).save(os.path.join(APP, 'linux', 'runner', 'resources', 'app_icon.png'),
                       optimize=True)


def core():
    desktop = os.path.join(CORE, 'internal', 'desktop')
    write_ico(os.path.join(desktop, 'appicon.ico'), tile_art(MASTER))
    tile_art(192).save(os.path.join(CORE, 'internal', 'service', 'web', 'icon.png'),
                       optimize=True)


def svg_document():
    """The tile as a standalone SVG (1024 x 1024, transparent outside the
    rounded square), matching tool/app_icons.py."""
    path = 'M' + ' L'.join('%d %d' % p for p in POINTS) + ' Z'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <defs>
    <linearGradient id="tile" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#231B73"/>
      <stop offset="0.5" stop-color="#4F46E5"/>
      <stop offset="1" stop-color="#12A8E0"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.2" cy="0.15" r="0.75">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.14"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="mark" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FFFFFF"/>
      <stop offset="1" stop-color="#D9E4FF"/>
    </linearGradient>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="14" stdDeviation="18" flood-color="#0B1030" flood-opacity="0.35"/>
    </filter>
  </defs>
  <rect width="1024" height="1024" rx="230" fill="url(#tile)"/>
  <rect width="1024" height="1024" rx="230" fill="url(#glow)"/>
  <rect x="18" y="18" width="988" height="988" rx="214" fill="none" stroke="#FFFFFF" stroke-opacity="0.18" stroke-width="9"/>
  <path d="{path}" fill="none" stroke="url(#mark)" stroke-width="{STROKE}"
        stroke-linecap="round" stroke-linejoin="round" filter="url(#shadow)"/>
  <circle cx="{NODE[0]}" cy="{NODE[1]}" r="44" fill="#0E1845"/>
  <circle cx="{NODE[0]}" cy="{NODE[1]}" r="27" fill="#22D3EE"/>
</svg>
'''


def brand_docs():
    os.makedirs(DOCS, exist_ok=True)
    tile_art(512).save(os.path.join(APP, 'assets', 'logo.png'), optimize=True)
    tile_art(512).save(os.path.join(DOCS, 'logo.png'), optimize=True)
    svg = svg_document()
    for folder in (os.path.join(APP, 'assets'), DOCS):
        with open(os.path.join(folder, 'logo.svg'), 'w', newline='\n') as f:
            f.write(svg)

    # Banner: 1600 x 400.
    bw, bh = 1600, 400
    banner = Image.new('RGBA', (bw, bh), (7, 10, 24, 255))
    bd = ImageDraw.Draw(banner)
    for y in range(bh):
        t = y / (bh - 1)
        c = tuple(round(a + (b - a) * t)
                  for a, b in zip((0x10, 0x15, 0x3A), (0x07, 0x0A, 0x18)))
        bd.line([(0, y), (bw, y)], fill=c + (255,))
    # A faint network of lines and nodes behind the brand.
    nodes = [(1010, 90), (1160, 206), (1320, 142), (1430, 286), (1195, 330), (900, 300),
             (1510, 98), (780, 130)]
    edges = [(0, 1), (1, 2), (2, 3), (1, 4), (4, 3), (5, 1), (2, 6)]
    layer = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for a, b in edges:
        ld.line([nodes[a], nodes[b]], fill=(120, 150, 255, 55), width=2)
    for x, y in nodes:
        ld.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(90, 210, 255, 150))
    banner.alpha_composite(layer)
    logo = tile_art(208)
    banner.alpha_composite(logo, (140, 96))
    word = font('Inter/Inter-Bold.ttf', 104)
    sub = font('Inter/Inter-Medium.ttf', 31)
    bd.text((400, 104), 'MobinVPN', font=word, fill=WHITE)
    bd.text((404, 240), 'Secure. Fast. Private.', font=sub, fill=(160, 180, 235, 255))
    bd.rounded_rectangle([404, 300, 520, 307], radius=3, fill=(34, 211, 238, 255))
    banner.save(os.path.join(DOCS, 'banner.png'), optimize=True)

    # Social preview: 1280 x 640.
    sw, sh = 1280, 640
    social = Image.new('RGBA', (sw, sh), (7, 10, 24, 255))
    sd = ImageDraw.Draw(social)
    for y in range(sh):
        t = y / (sh - 1)
        c = tuple(round(a + (b - a) * t)
                  for a, b in zip((0x11, 0x16, 0x40), (0x07, 0x0A, 0x18)))
        sd.line([(0, y), (sw, y)], fill=c + (255,))
    nodes = [(120, 110), (250, 220), (390, 150), (520, 300), (940, 120), (1110, 260),
             (1180, 130), (1010, 420), (200, 470), (1150, 510)]
    edges = [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (5, 7), (8, 1), (9, 7)]
    layer = Image.new('RGBA', (sw, sh), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for a, b in edges:
        ld.line([nodes[a], nodes[b]], fill=(120, 150, 255, 50), width=2)
    for x, y in nodes:
        ld.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(90, 210, 255, 130))
    social.alpha_composite(layer)
    logo = tile_art(270)
    social.alpha_composite(logo, ((sw - logo.width) // 2, 82))
    centered_text(sd, (sw // 2, 392), 'MobinVPN', font('Inter/Inter-Bold.ttf', 92), WHITE)
    centered_text(sd, (sw // 2, 520), 'Secure. Fast. Private.', font('Inter/Inter-Medium.ttf', 30),
                  (160, 180, 235, 255), spacing=1)
    social.save(os.path.join(DOCS, 'social-preview.png'), optimize=True)


DOT_GOOD, DOT_BAD = (63, 225, 176), (226, 40, 80)
DOT_SET = (96, 165, 250)


def tray_icon(dot=None, pulse=None):
    """A tray icon (80 px): the tile with a state dot at its lower right;
    pulse (0..1) draws a ring for the connecting frames."""
    n = 320
    img = tile_art(n)
    d = ImageDraw.Draw(img)
    if dot:
        x, y = round(n * 0.78), round(n * 0.78)
        r = round(n * 0.125)
        d.ellipse([x - r - 6, y - r - 6, x + r + 6, y + r + 6], fill=C1 + (255,))
        d.ellipse([x - r, y - r, x + r, y + r], fill=dot + (255,))
    if pulse is not None:
        cx, cy = round(NODE[0] * n / MASTER), round(NODE[1] * n / MASTER)
        r = round(n * (0.075 + 0.05 * pulse))
        d.ellipse([cx - r, cy - r, cx + r, cy + r],
                  outline=(255, 255, 255, int(160 + 95 * pulse)), width=round(n * 0.022))
    return img.resize((80, 80), Image.LANCZOS)


def save_ico(path, big):
    images = [big.resize((n, n), Image.LANCZOS) for n in TRAY_SIZES]
    images[-1].save(path, format='ICO', sizes=[(n, n) for n in TRAY_SIZES],
                    append_images=images[:-1])


def tray():
    app = os.path.join(APP, 'assets', 'tray')
    for old in os.listdir(app):
        os.remove(os.path.join(app, old))
    icons = {
        'off': tray_icon(),
        'on': tray_icon(dot=DOT_GOOD),
        'idle': tray_icon(dot=DOT_GOOD),
        'error': tray_icon(dot=DOT_BAD),
    }
    for frame in range(1, 5):
        icons['busy%d' % frame] = tray_icon(pulse=(frame - 1) / 3)
    for name, big in icons.items():
        save_ico(os.path.join(app, name + '.ico'), big)
        big.resize((64, 64), Image.LANCZOS).save(
            os.path.join(app, name + '.png'), optimize=True)
    folder = os.path.join(CORE, 'internal', 'desktop', 'tray')
    os.makedirs(folder, exist_ok=True)
    states = {
        'running': tray_icon(dot=DOT_GOOD),
        'set': tray_icon(dot=DOT_SET),
        'running-asleep': tray_icon(dot=tuple(round(c * 0.5 + 135 * 0.5) for c in DOT_GOOD)),
        'set-asleep': tray_icon(dot=tuple(round(c * 0.5 + 135 * 0.5) for c in DOT_SET)),
        'waiting': tray_icon(pulse=0.5),
        'error': tray_icon(dot=DOT_BAD),
        'off': tray_icon(),
    }
    for name, big in states.items():
        save_ico(os.path.join(folder, name + '.ico'), big)
        big.resize((32, 32), Image.LANCZOS).save(
            os.path.join(folder, name + '.png'), optimize=True)


def main():
    android()
    macos()
    windows()
    linux()
    core()
    brand_docs()
    tray()
    print('icons and brand images generated')


if __name__ == '__main__':
    main()
