# -*- coding: utf-8 -*-
"""Erzeugt Logo-Dateien, Favicon-Satz und das Vorschaubild für soziale Medien.

Aufruf:  python _build/assets.py   (im Ordner website, nach build.py)
Braucht Google Chrome (rendert SVG/HTML zu PNG), Pillow und fontTools.
"""
import os
import subprocess
import tempfile
import pathlib

from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

import svg

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
TMP = pathlib.Path(tempfile.mkdtemp(prefix="aufraeumer_"))


def shot(html, out, w, h, transparent=False):
    page = TMP / (pathlib.Path(out).stem + ".html")
    page.write_text(html, encoding="utf-8")
    args = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
            f"--window-size={w},{h}", f"--screenshot={out}", "--virtual-time-budget=3000"]
    if transparent:
        args.append("--default-background-color=00000000")
    args.append(page.as_uri())
    subprocess.run(args, check=True, capture_output=True, timeout=120)


_fonts = {}


def text_path(text, size, weight, x, y, spacing=0.0, width=100):
    """Text als SVG-Pfad (Archivo), damit das Logo ohne Schriftdatei überall gleich aussieht."""
    key = (weight, width)
    if key not in _fonts:
        f = TTFont(str(ROOT / "fonts" / "archivo.woff2"))
        _fonts[key] = instancer.instantiateVariableFont(f, {"wght": weight, "wdth": width})
    f = _fonts[key]
    gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    k = size / upm
    out, cx = [], x
    for ch in text:
        g = cmap.get(ord(ch))
        if g is None:
            continue
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        d = pen.getCommands()
        if d:
            out.append(d)
        cx += gs[g].width * k + spacing
    return "".join(out), cx


def logo_svg(light=False):
    name_fill = "#FFFFFF" if light else "#0F2744"
    top_fill = "#9CC4F7" if light else "#1E6FD9"
    sub_fill = "#6FD397" if light else "#1F8A46"
    em = svg.emblem("l", 64)
    em = em[em.index(">") + 1:].replace("</svg>", "")
    d_top, _ = text_path("DER", 11, 700, 78, 15.5, 2.6)
    d_name, end = text_path("Aufräumer", 31, 800, 76.5, 43, -0.6)
    d_sub, _ = text_path("CUXHAVEN", 10, 800, 78, 61, 2.2)
    w = round(end + 6)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 64" width="{w * 4}" height="256" role="img" aria-label="Der Aufräumer Cuxhaven">'
            f'{em}<path d="{d_top}" fill="{top_fill}"/><path d="{d_name}" fill="{name_fill}"/>'
            f'<rect x="77.5" y="47" width="{end - 79:.1f}" height="3.6" rx="1.8" fill="#FFC533"/>'
            f'<path d="{d_sub}" fill="{sub_fill}"/></svg>'), w


def main():
    bilder = ROOT / "Bilder"
    # --- Logo (dunkel für helle Flächen, hell für dunkle Flächen)
    for light, name in ((False, "logo"), (True, "logo-hell")):
        s, w = logo_svg(light)
        (bilder / f"{name}.svg").write_text(s, encoding="utf-8")
        W, H = w * 4, 256
        shot('<body style="margin:0;background:transparent">' + s + '</body>',
             str(bilder / f"{name}.png"), W, H, transparent=True)

    # --- Emblem groß (transparent) als Grundlage
    em = (ROOT / "Bilder" / "emblem.svg").read_text(encoding="utf-8")
    big = TMP / "emblem512.png"
    shot(f'<body style="margin:0;background:transparent"><div style="width:512px;height:512px">{em}</div></body>', str(big), 512, 512, transparent=True)
    small_svg = svg.emblem_small()
    small = TMP / "small256.png"
    shot(f'<body style="margin:0;background:transparent"><div style="width:256px;height:256px">{small_svg}</div></body>', str(small), 256, 256, transparent=True)

    im_big = Image.open(big).convert("RGBA")
    im_small = Image.open(small).convert("RGBA")
    im_big.resize((512, 512), Image.LANCZOS).save(bilder / "emblem.png")
    # Apple-Touch-Icon: deckender Hintergrund, Emblem mit Rand
    touch = Image.new("RGBA", (180, 180), "#0F2744")
    e = im_big.resize((148, 148), Image.LANCZOS)
    touch.alpha_composite(e, (16, 16))
    touch.convert("RGB").save(ROOT / "apple-touch-icon.png")
    im_small.resize((32, 32), Image.LANCZOS).save(ROOT / "favicon-32x32.png")
    im_small.resize((16, 16), Image.LANCZOS).save(ROOT / "favicon-16x16.png")
    im_small.resize((48, 48), Image.LANCZOS).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

    # --- Vorschaubild 1200 x 630
    logo_light, _ = logo_svg(True)
    css = (ROOT / "css" / "style.css").as_uri()
    og = f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><link rel="stylesheet" href="{css}">
<style>html,body{{margin:0;width:1200px;height:630px;overflow:hidden}}
body{{background:radial-gradient(900px 520px at 88% 8%,rgba(30,111,217,.6),transparent 60%),radial-gradient(700px 480px at 4% 100%,rgba(47,168,90,.3),transparent 60%),linear-gradient(160deg,#0F2744,#0A1A2F);color:#fff;font-family:Manrope,sans-serif}}
.c{{position:absolute;left:64px;top:52px;bottom:52px;width:590px;display:flex;flex-direction:column;align-items:flex-start}}
.l svg{{height:84px;width:auto}}
h1{{color:#fff;font-size:55px;line-height:1.05;margin:44px 0 20px}}h1 em{{font-style:normal;color:#FFC533}}
p{{font-size:25px;font-weight:600;color:#C9D6E8;margin:0;line-height:1.35}}
.t{{margin-top:auto;background:#FFC533;color:#101B2B;font-family:Archivo;font-weight:800;font-size:30px;padding:14px 26px;border-radius:16px}}
.r{{position:absolute;right:56px;top:118px;width:470px;background:#fff;padding:10px;border-radius:28px;transform:rotate(2deg);box-shadow:0 30px 70px -20px rgba(0,0,0,.6)}}
.r .ba{{--pos:46%}}</style></head><body>
<div class="c"><div class="l">{logo_light}</div>
<h1>Entrümpelung &amp; Wohnungsauflösung in <em>Cuxhaven</em></h1>
<p>Diskret, besenrein, alles aus einer Hand.</p>
<div class="t">0157 561 873 95</div></div>
<div class="r"><div class="ba"><div class="ba-layer ba-after">{svg.room(True, "oa")}</div><div class="ba-layer ba-before">{svg.room(False, "ob")}</div>
<span class="ba-tag ba-tag-l">Vorher</span><span class="ba-tag ba-tag-r">Nachher</span><div class="ba-handle"><span></span></div></div></div>
</body></html>'''
    shot(og, str(bilder / "og-image.png"), 1200, 630)
    Image.open(bilder / "og-image.png").convert("RGB").quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(bilder / "og-image.png", optimize=True)
    print("Bilder fertig:", sorted(p.name for p in bilder.iterdir()))


if __name__ == "__main__":
    main()
