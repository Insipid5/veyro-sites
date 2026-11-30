#!/usr/bin/env python3
"""Reelquit brand assets: the E2 "speech-bubble R" mark (picked 29 Nov 2026).

The R is built from three shapes: a speech bubble (messages stay), a phone stem with a camera
dot, and a slanted leg with a pause sign (the feed is paused). White on a black tile for icons;
currentColor (glyph only) inside the site header and footer.

GLYPH is a 1:1 vector trace of the approved 1024 px app icon (reelfree-images/reelquit-icon-1024.png),
in that icon's 1024-unit space. Draw it with fill-rule evenodd (the dot and pause bars are holes).

Run: python3 _src/reelsblocker/brand.py         (PNGs need rsvg-convert)
     python3 _src/reelsblocker/brand.py --og    (og.png, needs Playwright)
Writes reelsblocker/assets/brand/*, reelsblocker/favicon.*, icon PNGs and _brand-out/android/."""
import os, subprocess

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
SITE_OUT = os.path.join(ROOT, "reelsblocker")
BRAND_OUT = os.path.join(SITE_OUT, "assets", "brand")
ANDROID_OUT = os.path.join(ROOT, "_brand-out", "android")

TILE, GLYPH_INK = "#0b0b0b", "#ffffff"
GLYPH = "M371.2 908.9C381.3 904.9 388.5 900.2 395.3 893C402.8 885.1 407.4 876.8 410 866.4C411.9 859 412 855 412 762.6C412 656.2 412.1 659.1 405.5 645.1C400.7 635 389.5 623.8 379 618.6C367.7 613.1 360.8 612 336 612C316.8 612 314.8 611.8 317.2 610.6C318.7 609.8 336.1 594.5 355.9 576.6L391.8 544.1L515.6 543.7C647.4 543.3 643 543.4 662 538.5C699.1 528.9 731 507.3 755.2 475.4C770.5 455.3 781.9 427.5 786.2 400C788 388.4 788 335.6 786.2 324C780.4 286.8 764.4 255.3 737.9 228.9C710.4 201.5 676.3 185.4 636.8 181.1C623.4 179.6 364.6 179.6 351.2 181.1C311.7 185.4 276.8 201.9 250 228.9C227.4 251.6 212.7 277.5 205.1 307.5C201.2 323.2 200.5 331.5 200.5 362C200.5 398.3 202.1 410.1 210 432.6C221.8 466.1 248.8 500.2 277.2 517.2C283.6 521 283.9 521.4 284.9 526.3C285.5 529.2 289.3 548.1 293.4 568.3C301.2 607.1 301.7 608.6 307.5 611C308.6 611.5 299.4 611.9 286 612C259 612 252.5 613 241 618.6C230.5 623.8 219.3 635 214.5 645.1C207.9 659.1 208 656.2 208 762.6C208 855 208.1 859 210 866.4C212.9 877.7 217.3 885.4 226 894.1C234.5 902.7 244.8 908.5 255.3 910.6C259.8 911.5 275.2 911.8 313 911.7L364.5 911.5L371.2 908.9ZM776.4 909.7C810.2 898 825.4 861.2 809.5 829.9C808.5 828 802.8 819.8 796.7 811.5C769.3 774.3 657.4 623.2 655.1 620.2C648.8 612.2 635.6 604.1 624.8 601.5C615.5 599.3 487.9 599.3 476.5 601.5C462.5 604.1 447.4 614.6 440.4 626.5C432.9 639.4 430.2 655.4 433.5 668.5C436.8 681.5 427.5 668.4 551.9 836.5C573 865.1 591.7 890.1 593.3 892C601.1 901 614 908.8 625 910.9C627.5 911.4 661.5 911.7 700.5 911.6C764.4 911.4 772 911.2 776.4 909.7ZM585.5 806.5C576 801.3 576 801.5 576 757.9C576 716.5 576 716.4 582.8 711.2C585.7 709 587.4 708.5 592 708.5C596.6 708.5 598.3 709 601.2 711.2C608 716.4 608 716.5 608 757.9C608 799.2 607.9 799.7 601.6 804.5C597 808 589.9 808.9 585.5 806.5ZM649.5 806.5C640 801.3 640 801.5 640 757.9C640 716.5 640 716.4 646.8 711.2C649.7 709 651.4 708.5 656 708.5C660.6 708.5 662.3 709 665.2 711.2C672 716.4 672 716.5 672 757.9C672 799.2 671.9 799.7 665.6 804.5C661 808 653.9 808.9 649.5 806.5ZM300 671.8C286.8 665.1 286.8 646.9 300 640.2C302.4 639 306 638 308 638C310 638 313.6 639 316 640.2C329.2 646.9 329.2 665.1 316 671.8C313.6 673 310 674 308 674C306 674 302.4 673 300 671.8Z"
GLYPH_BOX = (200, 180, 815, 911)           # tight bounds of the glyph in the 1024 space
GLYPH_VB = "138 176 740 740"               # square box around the glyph (for inline use)

def glyph_svg(ink="currentColor", cls=None, title=None):
    c = f' class="{cls}"' if cls else ""
    t = f"<title>{title}</title>" if title else ""
    aria = "" if title else ' aria-hidden="true" focusable="false"'
    return (f'<svg{c} xmlns="http://www.w3.org/2000/svg" viewBox="{GLYPH_VB}"{aria}>{t}'
            f'<path fill="{ink}" fill-rule="evenodd" d="{GLYPH}"/></svg>')

def tile_svg(rx=230, bleed=False):
    """The app icon: black rounded tile, white glyph. bleed=True = square, no rounding."""
    bg = (f'<rect width="1024" height="1024" fill="{TILE}"/>' if bleed
          else f'<rect width="1024" height="1024" rx="{rx}" fill="{TILE}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">{bg}'
            f'<path fill="{GLYPH_INK}" fill-rule="evenodd" d="{GLYPH}"/></svg>\n')

def png(svg, out, size):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), "-o", out], input=svg.encode(), check=True)

# Android adaptive icon: 108dp canvas, safe zone = 66dp circle. Glyph box 615 x 731 units,
# scaled so its diagonal fits inside the safe zone with a small margin.
def _android_transform():
    x0, y0, x1, y1 = GLYPH_BOX
    s = 52 / max(x1 - x0, y1 - y0) * 1.0       # tallest side = 52dp
    tx = 54 - (x0 + x1) / 2 * s
    ty = 54 - (y0 + y1) / 2 * s
    return tx, ty, s

def android_foreground_svg():
    tx, ty, s = _android_transform()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="108" height="108" viewBox="0 0 108 108">'
            f'<g transform="translate({tx:.3f} {ty:.3f}) scale({s:.5f})"><path fill="{GLYPH_INK}" fill-rule="evenodd" d="{GLYPH}"/></g></svg>\n')

def android_vector_xml():
    tx, ty, s = _android_transform()
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!-- Reelquit adaptive icon foreground (E2 speech-bubble R). 108dp canvas; glyph inside the 66dp safe zone. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
    <group android:translateX="{tx:.3f}" android:translateY="{ty:.3f}" android:scaleX="{s:.5f}" android:scaleY="{s:.5f}">
        <path android:fillColor="{GLYPH_INK}" android:fillType="evenOdd" android:pathData="{GLYPH}"/>
    </group>
</vector>
'''

def build():
    os.makedirs(BRAND_OUT, exist_ok=True)
    w = lambda p, s: open(p, "w", encoding="utf-8").write(s)
    for old in ("reelquit-mark-dark.svg", "reelquit-wordmark.svg", "reelquit-wordmark-dark.svg",
                "reelquit-lockup.svg", "reelquit-lockup-dark.svg"):
        p = os.path.join(BRAND_OUT, old)
        if os.path.exists(p):
            os.remove(p)
    w(os.path.join(BRAND_OUT, "reelquit-mark.svg"), glyph_svg("#000000", title="Reelquit") + "\n")
    w(os.path.join(BRAND_OUT, "reelquit-icon.svg"), tile_svg())
    w(os.path.join(SITE_OUT, "favicon.svg"), tile_svg())
    png(tile_svg(), os.path.join(SITE_OUT, "favicon-16.png"), 16)
    png(tile_svg(), os.path.join(SITE_OUT, "favicon-32.png"), 32)
    png(tile_svg(bleed=True), os.path.join(SITE_OUT, "apple-touch-icon.png"), 180)   # iOS rounds it
    png(tile_svg(), os.path.join(SITE_OUT, "icon-192.png"), 192)
    png(tile_svg(), os.path.join(SITE_OUT, "icon-512.png"), 512)
    png(tile_svg(), os.path.join(BRAND_OUT, "reelquit-logo-512.png"), 512)   # JSON-LD Organization logo
    from PIL import Image
    ims = [Image.open(os.path.join(SITE_OUT, f"favicon-{n}.png")).convert("RGBA") for n in (16, 32)]
    ims[1].save(os.path.join(SITE_OUT, "favicon.ico"), sizes=[(16, 16), (32, 32)], append_images=[ims[0]])
    # Android adaptive icon pack (for the app; the app repo is not touched here).
    os.makedirs(os.path.join(ANDROID_OUT, "drawable"), exist_ok=True)
    fg = android_foreground_svg()
    w(os.path.join(ANDROID_OUT, "ic_launcher_foreground.svg"), fg)
    w(os.path.join(ANDROID_OUT, "drawable", "ic_launcher_foreground.xml"), android_vector_xml())
    os.makedirs(os.path.join(ANDROID_OUT, "values"), exist_ok=True)
    w(os.path.join(ANDROID_OUT, "values", "ic_launcher_background.xml"),
      f'<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">{TILE}</color>\n</resources>\n')
    os.makedirs(os.path.join(ANDROID_OUT, "mipmap-anydpi-v26"), exist_ok=True)
    adaptive = ('<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
                '    <background android:drawable="@color/ic_launcher_background"/>\n    <foreground android:drawable="@drawable/ic_launcher_foreground"/>\n'
                '    <monochrome android:drawable="@drawable/ic_launcher_foreground"/>\n</adaptive-icon>\n')
    w(os.path.join(ANDROID_OUT, "mipmap-anydpi-v26", "ic_launcher.xml"), adaptive)
    w(os.path.join(ANDROID_OUT, "mipmap-anydpi-v26", "ic_launcher_round.xml"), adaptive)
    body = fg.split(">", 1)[1].rsplit("</svg>", 1)[0]
    sq = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="18 18 72 72"><rect x="18" y="18" width="72" height="72" rx="14" fill="{TILE}"/>{body}</svg>'
    rd = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="18 18 72 72"><circle cx="54" cy="54" r="36" fill="{TILE}"/>{body}</svg>'
    for d, n in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)):
        png(sq, os.path.join(ANDROID_OUT, f"mipmap-{d}", "ic_launcher.png"), n)
        png(rd, os.path.join(ANDROID_OUT, f"mipmap-{d}", "ic_launcher_round.png"), n)
    png(tile_svg(bleed=True), os.path.join(ANDROID_OUT, "play-store-icon-512.png"), 512)

# ---------- og.png (1200 x 630, dark like the site) ----------
def og():
    from playwright.sync_api import sync_playwright
    fonts = os.path.join(SITE_OUT, "assets", "fonts")
    icon = tile_svg().replace('<svg ', '<svg class="ic" ')
    page = f'''<!doctype html><html><head><style>
@font-face{{font-family:D;src:url(file://{fonts}/dmsans.woff2);font-weight:400 700}}
html,body{{margin:0;width:1200px;height:630px;background:#000;color:#f3f2ec;overflow:hidden;font-family:D}}
.ic{{position:absolute;left:72px;top:72px;width:132px;height:132px;border-radius:30px;box-shadow:0 0 0 1px #2a2a2a}}
.wt{{position:absolute;left:228px;top:98px;font:700 76px/1 D;letter-spacing:-.045em}}
h1{{position:absolute;left:72px;top:262px;margin:0;font:700 78px/1.02 D;letter-spacing:-.04em}}
h1 em{{font-style:normal;color:#ff4f2e}}
p{{position:absolute;left:72px;bottom:62px;margin:0;font:400 28px/1.35 D;color:#a9a79f}}
.r{{position:absolute;right:72px;bottom:62px;text-align:right;font:600 28px/1.35 D}}.r span{{display:block;font-weight:400;color:#a9a79f}}
</style></head><body>{icon}<div class="wt">reelquit</div>
<h1>Stop the scroll.<br><em>Keep your messages.</em></h1>
<p>Blocks Reels, Shorts and For You on Android.</p>
<div class="r">Android app<span>reelsblocker.app</span></div></body></html>'''
    tmp = "/tmp/reelquit-og.html"
    open(tmp, "w").write(page)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        pg.goto("file://" + tmp); pg.wait_for_timeout(800)
        pg.screenshot(path=os.path.join(SITE_OUT, "og.png"))
        b.close()

if __name__ == "__main__":
    import sys
    build(); print("brand assets written")
    if "--og" in sys.argv:
        og(); print("og.png written")
