#!/usr/bin/env python3
"""Reelquit brand assets: the Q-stop mark, the REELQUIT wordmark and the lockup.

The mark is a heavy ring (the reel, the loop) whose tail is a flat stop bar: the Q of
"quit" read as "the loop ends here". Its geometry is hand-written below on a 48-unit grid,
with no masks, so it converts 1:1 to an Android VectorDrawable.

The wordmark is Archivo Black (SIL OFL 1.1) set in caps and outlined to paths, with the Q
rebuilt from the O plus the same cut-and-bar as the mark.

Run: python3 _src/reelsblocker/brand.py   (needs fontTools + brotli; PNGs need rsvg-convert)
Writes reelsblocker/assets/brand/*, reelsblocker/favicon.*, icon PNGs and _brand-out/android/.
lib.py imports MARK_SYMBOL / WORD_SYMBOL from here for the inline header, hero and footer."""
import os, subprocess, io

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
SITE_OUT = os.path.join(ROOT, "reelsblocker")
BRAND_OUT = os.path.join(SITE_OUT, "assets", "brand")
ANDROID_OUT = os.path.join(ROOT, "_brand-out", "android")
FONT = os.path.join(SITE_OUT, "assets", "fonts", "archivo-black.woff2")

PAPER, INK, SIGNAL = "#f6f5f0", "#000000", "#2632e0"
PAPER_D, INK_D, SIGNAL_D = "#000000", "#f3f2ec", "#8a93ff"

# ---------- mark (48 x 48 grid) ----------
# Ring: centre (22,21), outer r 18, inner r 9. The bottom-right corner (x > 17.5, y > 30.5)
# is cut away, leaving a 2.5-unit gap around the stop bar (x 20..45, y 33..41).
# Outer circle meets y=30.5 at x=37.29 and x=17.5 at y=38.43.
RING = ("M17.5 38.43A18 18 0 1 1 37.29 30.5H17.5Z"
        "M31 21A9 9 0 1 0 13 21A9 9 0 1 0 31 21Z")
BAR = "M24 33H41A4 4 0 0 1 41 41H24A4 4 0 0 1 24 33Z"
MARK_BOX = (4, 3, 45, 41)          # tight bounds of ring + bar

def mark_svg(ink=INK, acc=SIGNAL, size=None, pad=0.0, bg=None, rx=0):
    """Mark centred in a square viewBox. pad = share of the box left empty on each side."""
    x0, y0, x1, y1 = MARK_BOX
    w, h = x1 - x0, y1 - y0
    side = max(w, h) / (1 - 2 * pad)
    vx, vy = x0 - (side - w) / 2, y0 - (side - h) / 2
    vb = f"{vx:g} {vy:g} {side:g} {side:g}"
    dims = f' width="{size}" height="{size}"' if size else ""
    back = f'<rect x="{vx:g}" y="{vy:g}" width="{side:g}" height="{side:g}" rx="{rx * side:g}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{dims}>{back}'
            f'<path fill="{ink}" fill-rule="evenodd" d="{RING}"/><path fill="{acc}" d="{BAR}"/></svg>\n')

# ---------- wordmark ----------
def _glyphs():
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f = TTFont(FONT)
    gs, cmap = f.getGlyphSet(), f.getBestCmap()
    CAP = 688
    # Advance tweaks (font units): tight display tracking, Q widened for its bar.
    track = -18
    word, x, parts = "REELQUIT", -74, []   # start at R's stem so the mark aligns flush left
    q = None
    for ch in word:
        g = gs[cmap[ord("O" if ch == "Q" else ch)]]
        pen = SVGPathPen(gs, ntos=lambda v: f"{round(v, 1):g}")
        g.draw(TransformPen(pen, (1, 0, 0, -1, x, CAP)))
        d = pen.getCommands()
        if ch == "Q":
            q = (x, d)
            adv = g.width + 100
        else:
            parts.append(d)
            adv = g.width
        x += adv + track
    width = x - track - 27                 # trim T's right side bearing
    return parts, q, width, CAP

def wordmark_parts():
    """Returns (ink path d, Q-bowl path d, bar path d, clip path d, viewBox w, h)."""
    parts, (qx, qd), width, cap = _glyphs()
    # O bounds in font units: x 45..788, y -12..700  ->  svg y = cap - y
    ox0, ox1 = qx + 45, qx + 788
    bottom = cap + 12                      # svg y of the O's lowest point
    bar_h = 164
    bar_y = bottom - 40 - bar_h / 2        # same proportions as the mark's tail
    bar_x0, bar_x1 = qx + 380, ox1 + 104
    gap = 52
    r = bar_h / 2
    bar = (f"M{bar_x0 + r:g} {bar_y:g}H{bar_x1 - r:g}A{r:g} {r:g} 0 0 1 {bar_x1 - r:g} {bar_y + bar_h:g}"
           f"H{bar_x0 + r:g}A{r:g} {r:g} 0 0 1 {bar_x0 + r:g} {bar_y:g}Z")
    cx, cy = bar_x0 - gap, bar_y - gap     # cut corner
    vb_w, vb_h = width + 2, bottom + 4 if bar_y + bar_h < bottom else bar_y + bar_h + 4
    clip = f"M-50 -50H{vb_w:g}V{vb_h:g}H-50Z M{cx:g} {cy:g}H{vb_w:g}V{vb_h:g}H{cx:g}Z"
    return " ".join(parts), qd, bar, clip, vb_w, vb_h

def wordmark_svg(ink=INK, acc=SIGNAL, uid="rqw"):
    ink_d, q_d, bar_d, clip_d, w, h = wordmark_parts()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -16 {w:g} {h + 16:g}">'
            f'<title>Reelquit</title><defs><clipPath id="{uid}c"><path clip-rule="evenodd" d="{clip_d}"/></clipPath></defs>'
            f'<path fill="{ink}" d="{ink_d}"/><path fill="{ink}" clip-path="url(#{uid}c)" d="{q_d}"/>'
            f'<path fill="{acc}" d="{bar_d}"/></svg>\n')

def lockup_svg(ink=INK, acc=SIGNAL, uid="rql"):
    ink_d, q_d, bar_d, clip_d, w, h = wordmark_parts()
    # mark height = 1.3 x cap height, sitting on the optical centre of the caps
    m = 1.3 * 700 / 38                      # scale from 48-grid to font units
    mx0, my0, mx1, my1 = MARK_BOX
    mh = (my1 - my0) * m
    ty = (700 - mh) / 2 - my0 * m - 10
    tx = -mx0 * m
    mark_w = (mx1 - mx0) * m
    gapx = 230
    total_w = mark_w + gapx + w
    top = min(ty + my0 * m, -16)
    bot = max(ty + my1 * m, h)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {top:g} {total_w:g} {bot - top:g}">'
            f'<title>Reelquit</title><defs><clipPath id="{uid}c"><path clip-rule="evenodd" d="{clip_d}"/></clipPath></defs>'
            f'<g transform="translate({tx:g} {ty:g}) scale({m:g})"><path fill="{ink}" fill-rule="evenodd" d="{RING}"/><path fill="{acc}" d="{BAR}"/></g>'
            f'<g transform="translate({mark_w + gapx:g} 0)"><path fill="{ink}" d="{ink_d}"/>'
            f'<path fill="{ink}" clip-path="url(#{uid}c)" d="{q_d}"/><path fill="{acc}" d="{bar_d}"/></g></svg>\n')

# Inline <symbol>s for the site: ink = currentColor, bar = var(--signal).
def symbols():
    ink_d, q_d, bar_d, clip_d, w, h = wordmark_parts()
    return (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
            f'<clipPath id="rq-qc"><path clip-rule="evenodd" d="{clip_d}"/></clipPath>'
            f'<symbol id="rq-mark" viewBox="2 0 46 46"><path fill="currentColor" fill-rule="evenodd" d="{RING}"/><path fill="var(--signal)" d="{BAR}"/></symbol>'
            f'<symbol id="rq-word" viewBox="0 -16 {w:g} {h + 16:g}"><path fill="currentColor" d="{ink_d}"/>'
            f'<path fill="currentColor" clip-path="url(#rq-qc)" d="{q_d}"/><path fill="var(--signal)" d="{bar_d}"/></symbol>'
            f'</defs></svg>'), (w, h + 16)

# ---------- favicon / icons ----------
FAVICON_SVG = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="3 1 44 44">'
               f'<style>.i{{fill:{INK}}}.a{{fill:{SIGNAL}}}@media (prefers-color-scheme:dark){{.i{{fill:{INK_D}}}.a{{fill:{SIGNAL_D}}}}}</style>'
               f'<path class="i" fill-rule="evenodd" d="{RING}"/><path class="a" d="{BAR}"/></svg>\n')

def android_foreground_svg():
    # 108dp canvas, safe zone = circle of 66dp diameter at the centre. Mark scaled so its
    # farthest point (bar end) stays ~4dp inside the safe zone.
    s = 1.3
    x0, y0, x1, y1 = MARK_BOX
    tx = 54 - (x0 + x1) / 2 * s
    ty = 54 - (y0 + y1) / 2 * s
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="108" height="108" viewBox="0 0 108 108">'
            f'<g transform="translate({tx:g} {ty:g}) scale({s:g})"><path fill="{INK}" fill-rule="evenodd" d="{RING}"/>'
            f'<path fill="{SIGNAL}" d="{BAR}"/></g></svg>\n'), (tx, ty, s)

def android_vector_xml():
    _, (tx, ty, s) = android_foreground_svg()
    return f'''<?xml version="1.0" encoding="utf-8"?>
<!-- Reelquit adaptive icon foreground. 108dp canvas; mark sits inside the 66dp safe zone. -->
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
    <group android:translateX="{tx:g}" android:translateY="{ty:g}" android:scaleX="{s:g}" android:scaleY="{s:g}">
        <path android:fillColor="{INK}" android:fillType="evenOdd" android:pathData="{RING}"/>
        <path android:fillColor="{SIGNAL}" android:pathData="{BAR}"/>
    </group>
</vector>
'''

def png(svg, out, size):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), "-o", out], input=svg.encode(), check=True)

def full_icon(size_pad=0.2, rounded=0.0):
    """Paper square, black ring, blue bar (store / touch / PWA icons)."""
    return mark_svg(INK, SIGNAL, pad=size_pad, bg=PAPER, rx=rounded)

def build():
    os.makedirs(BRAND_OUT, exist_ok=True)
    w = lambda p, s: open(p, "w", encoding="utf-8").write(s)
    w(os.path.join(BRAND_OUT, "reelquit-mark.svg"), mark_svg(INK, SIGNAL))
    w(os.path.join(BRAND_OUT, "reelquit-mark-dark.svg"), mark_svg(INK_D, SIGNAL_D))
    w(os.path.join(BRAND_OUT, "reelquit-wordmark.svg"), wordmark_svg(INK, SIGNAL))
    w(os.path.join(BRAND_OUT, "reelquit-wordmark-dark.svg"), wordmark_svg(INK_D, SIGNAL_D))
    w(os.path.join(BRAND_OUT, "reelquit-lockup.svg"), lockup_svg(INK, SIGNAL))
    w(os.path.join(BRAND_OUT, "reelquit-lockup-dark.svg"), lockup_svg(INK_D, SIGNAL_D))
    w(os.path.join(SITE_OUT, "favicon.svg"), FAVICON_SVG)
    # Small favicons: rounded paper tile so the black ring reads on dark tab bars too.
    tile = mark_svg(INK, SIGNAL, pad=0.1, bg=PAPER, rx=0.22)
    png(tile, os.path.join(SITE_OUT, "favicon-16.png"), 16)
    png(tile, os.path.join(SITE_OUT, "favicon-32.png"), 32)
    png(full_icon(0.2), os.path.join(SITE_OUT, "apple-touch-icon.png"), 180)
    png(full_icon(0.22), os.path.join(SITE_OUT, "icon-192.png"), 192)
    png(full_icon(0.22), os.path.join(SITE_OUT, "icon-512.png"), 512)
    png(full_icon(0.16), os.path.join(BRAND_OUT, "reelquit-logo-512.png"), 512)   # JSON-LD Organization logo
    from PIL import Image
    ims = [Image.open(os.path.join(SITE_OUT, f"favicon-{n}.png")).convert("RGBA") for n in (16, 32)]
    ims[1].save(os.path.join(SITE_OUT, "favicon.ico"), sizes=[(16, 16), (32, 32)], append_images=[ims[0]])
    # Android adaptive icon pack (for the app team; the app repo is not touched).
    os.makedirs(ANDROID_OUT, exist_ok=True)
    fg, _ = android_foreground_svg()
    w(os.path.join(ANDROID_OUT, "ic_launcher_foreground.svg"), fg)
    os.makedirs(os.path.join(ANDROID_OUT, "drawable"), exist_ok=True)
    w(os.path.join(ANDROID_OUT, "drawable", "ic_launcher_foreground.xml"), android_vector_xml())
    os.makedirs(os.path.join(ANDROID_OUT, "values"), exist_ok=True)
    w(os.path.join(ANDROID_OUT, "values", "ic_launcher_background.xml"),
      f'<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">{PAPER}</color>\n</resources>\n')
    os.makedirs(os.path.join(ANDROID_OUT, "mipmap-anydpi-v26"), exist_ok=True)
    adaptive = ('<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
                '    <background android:drawable="@color/ic_launcher_background"/>\n    <foreground android:drawable="@drawable/ic_launcher_foreground"/>\n'
                '    <monochrome android:drawable="@drawable/ic_launcher_foreground"/>\n</adaptive-icon>\n')
    w(os.path.join(ANDROID_OUT, "mipmap-anydpi-v26", "ic_launcher.xml"), adaptive)
    w(os.path.join(ANDROID_OUT, "mipmap-anydpi-v26", "ic_launcher_round.xml"), adaptive)
    # Legacy square + round launcher PNGs (full 108 canvas cropped to the 72dp visible area).
    fg_body = fg.split(">", 1)[1].rsplit("</svg>", 1)[0]
    sq = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="18 18 72 72"><rect x="18" y="18" width="72" height="72" rx="14" fill="{PAPER}"/>{fg_body}</svg>')
    rd = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="18 18 72 72"><circle cx="54" cy="54" r="36" fill="{PAPER}"/>{fg_body}</svg>')
    for d, n in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)):
        png(sq, os.path.join(ANDROID_OUT, f"mipmap-{d}", "ic_launcher.png"), n)
        png(rd, os.path.join(ANDROID_OUT, f"mipmap-{d}", "ic_launcher_round.png"), n)
    # Play Store icon: 512 full-bleed square (Play applies its own mask), same proportions as the adaptive icon.
    play = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="18 18 72 72"><rect x="18" y="18" width="72" height="72" fill="{PAPER}"/>{fg_body}</svg>')
    png(play, os.path.join(ANDROID_OUT, "play-store-icon-512.png"), 512)

if __name__ == "__main__":
    build()
    print("brand assets written")

# ---------- og.png (needs Playwright; run: python3 brand.py --og) ----------
def og():
    from playwright.sync_api import sync_playwright
    fonts = os.path.join(SITE_OUT, "assets", "fonts")
    wm = wordmark_svg(INK, SIGNAL, uid="og")
    page = f'''<!doctype html><html><head><style>
@font-face{{font-family:A;src:url(file://{fonts}/archivo-black.woff2)}}
@font-face{{font-family:D;src:url(file://{fonts}/dmsans.woff2);font-weight:400 700}}
html,body{{margin:0;width:1200px;height:630px;background:{PAPER};color:{INK};overflow:hidden}}
.w{{position:absolute;left:64px;right:64px;top:70px}}.w svg{{width:100%;height:auto;display:block}}
h1{{position:absolute;left:64px;top:318px;margin:0;font:400 64px/1.02 A;letter-spacing:-.02em}}
p{{position:absolute;left:64px;bottom:56px;margin:0;font:400 27px/1.35 D;color:#55544e}}
.r{{position:absolute;right:64px;bottom:56px;text-align:right;font:600 27px/1.35 D}}.r span{{display:block;font-weight:400;color:#55544e}}
</style></head><body><div class="w">{wm}</div>
<h1>Quit the feed.<br>Keep your friends.</h1>
<p>Blocks Reels, Shorts and For You on Android.<br>Messages keep working.</p>
<div class="r">Coming soon to Google Play<span>reelsblocker.app</span></div></body></html>'''
    tmp = "/tmp/reelquit-og.html"
    open(tmp, "w").write(page)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        pg.goto("file://" + tmp); pg.wait_for_timeout(800)
        pg.screenshot(path=os.path.join(SITE_OUT, "og.png"))
        b.close()

if __name__ == "__main__" and "--og" in __import__("sys").argv:
    og()
    print("og.png written")
