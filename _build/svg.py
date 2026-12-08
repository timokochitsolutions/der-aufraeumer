# -*- coding: utf-8 -*-
"""Alle Grafiken der Website als SVG: Logo, Symbole, Vorher-nachher-Raum, Gebietskarte."""
import math

# ------------------------------------------------------------------ Symbole
_ICONS = {
    "box": '<path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5v-9Z"/><path d="M3 7.5 12 12l9-4.5M12 12v9"/>',
    "home": '<path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 10v9.5h13V10"/><path d="M10 19.5v-5h4v5"/>',
    "truck": '<path d="M2.5 6.5h11v10h-11z"/><path d="M13.5 9.5h4l3.5 3.5v3.5h-7.5"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "roller": '<rect x="3" y="4" width="14" height="5" rx="1.5"/><path d="M17 6.5h3v5h-8v3"/><rect x="10.5" y="14.5" width="3" height="6" rx="1"/>',
    "sparkle": '<path d="m12 4 1.9 5.1L19 11l-5.1 1.9L12 18l-1.9-5.1L5 11l5.1-1.9Z"/><path d="M19 3v3M17.5 4.5h3M5 17v3M3.5 18.5h3"/>',
    "building": '<path d="M4 20V6l7-3v17"/><path d="M11 9h9v11H4"/><path d="M14 12.5h3M14 16h3M7 9h1M7 12.5h1M7 16h1"/>',
    "phone": '<path d="M5 4h4l1.5 4.5L8 10a12 12 0 0 0 6 6l1.5-2.5L20 15v4a1.5 1.5 0 0 1-1.6 1.5A16 16 0 0 1 3.5 5.6 1.5 1.5 0 0 1 5 4Z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6.5L20.5 7"/>',
    "pin": '<path d="M12 21s-6.5-5.7-6.5-11a6.5 6.5 0 0 1 13 0c0 5.3-6.5 11-6.5 11Z"/><circle cx="12" cy="10" r="2.3"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.6 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10Z"/>',
    "shield": '<path d="M12 3 5 6v5.5c0 4.3 2.9 7.6 7 9.5 4.1-1.9 7-5.2 7-9.5V6l-7-3Z"/><path d="m9 12 2.2 2.2L15.2 10"/>',
    "tag": '<path d="M3.5 12.5V4.5h8l9 9-8 8-9-9Z"/><circle cx="8" cy="9" r="1.4"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "camera": '<path d="M4 8h3l1.5-2.5h7L17 8h3v11H4z"/><circle cx="12" cy="13.2" r="3.2"/>',
    "key": '<circle cx="8" cy="15.5" r="3.5"/><path d="m10.5 13 8.5-8.5M15.5 8l2.5 2.5M18 5.5l2 2"/>',
    "users": '<circle cx="9" cy="9" r="3"/><path d="M3.5 19c.5-3 2.7-4.8 5.5-4.8s5 1.8 5.5 4.8"/><path d="M15.5 6.5a2.8 2.8 0 0 1 0 5.4M17 14.6c2 .6 3.2 2.2 3.5 4.4"/>',
    "leaf": '<path d="M5 19c0-8 5-13 14-14 0 9-5 14-13 14"/><path d="M5 19c3-5 6-7.5 10-9.5"/>',
    "wrench": '<path d="M20 7.5a4.5 4.5 0 0 1-6.3 4.1l-7.200 7.200a1.900 1.900 0 0 1-2.700-2.700l7.200-7.200A4.500 4.500 0 0 1 16.500 4L14 6.500l1 2.500 2.500 1L20 7.500Z"/>',
    "hammer": '<path d="m13.500 6.500 4 4"/><path d="M12 8 4 16l2.500 2.500 8-8"/><path d="m12.500 5.500 3-2.500 5.500 5.500-2.500 3"/>',
    "door": '<path d="M6 20.500V4.500l9-1.500v19"/><path d="M15 5.500h3.500v15H4"/><path d="M11.500 12.500v1.500"/>',
    "layers": '<path d="m12 3.500 9 4.500-9 4.500-9-4.500 9-4.500Z"/><path d="m3 12.500 9 4.500 9-4.500M3 16.500 12 21l9-4.500"/>',
    "drop": '<path d="M12 3.500s6 6.200 6 10.500a6 6 0 0 1-12 0c0-4.300 6-10.500 6-10.500Z"/>',
    "window": '<rect x="4" y="3.500" width="16" height="17" rx="1.500"/><path d="M12 3.500v17M4 12h16"/>',
    "sofa": '<path d="M5 11V8a2.500 2.500 0 0 1 2.500-2.500h9A2.500 2.500 0 0 1 19 8v3"/><path d="M3 13a2 2 0 0 1 4 0v2h10v-2a2 2 0 0 1 4 0v5H3v-5Z"/><path d="M5.500 18v2M18.500 18v2"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="m6 6 12 12M18 6 6 18"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "star": '<path d="m12 3.500 2.600 5.400 5.900.800-4.300 4.100 1 5.900L12 16.900l-5.200 2.800 1-5.900-4.300-4.100 5.900-.800L12 3.500Z"/>',
    "stairs": '<path d="M3 20h5v-4h4v-4h4V8h5"/><path d="M3 20V9"/>',
    "plug": '<path d="M9 3.500v5M15 3.500v5M6.500 8.500h11v3a5.500 5.500 0 0 1-11 0v-3ZM12 17v3.500"/>',
}

_WA = ('<path fill="currentColor" stroke="none" d="M12 2.500a9.500 9.500 0 0 0-8.100 14.400L2.500 21.500l4.700-1.300A9.500 9.500 0 1 0 12 2.500Zm0 1.800a7.700 7.700 0 1 1-4 14.300l-.300-.200-2.700.800.800-2.600-.200-.300A7.700 7.700 0 0 1 12 4.300Z'
       'M8.700 7.900c-.200 0-.500.100-.700.400-.300.300-1 1-1 2.300s1 2.700 1.100 2.800c.100.200 1.900 3 4.700 4.100 2.300.900 2.800.700 3.300.700.500-.100 1.600-.700 1.800-1.300.200-.600.200-1.200.200-1.300-.100-.100-.300-.200-.500-.300l-1.800-.900c-.300-.100-.400-.100-.600.100l-.800 1c-.100.200-.300.200-.500.100-.300-.100-1.100-.400-2.100-1.300-.800-.700-1.300-1.600-1.400-1.800-.200-.300 0-.400.100-.500l.400-.500c.100-.100.200-.300.300-.500.100-.200 0-.300 0-.500l-.800-1.900c-.200-.500-.400-.400-.600-.500h-.600Z"/>')


def icon(name, cls="ico"):
    if name == "whatsapp":
        inner = _WA
    else:
        inner = _ICONS[name]
    return (f'<svg class="{cls}" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')


# ------------------------------------------------------------------ Logo
def emblem(uid="e", size=48, cls="emblem"):
    """Rundes Emblem: Kugelbake (Wahrzeichen Cuxhavens) vor Sonne und Wellen."""
    return f'''<svg class="{cls}" viewBox="0 0 64 64" width="{size}" height="{size}" aria-hidden="true">
<defs><clipPath id="{uid}c"><circle cx="32" cy="32" r="30"/></clipPath>
<linearGradient id="{uid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B4E8C"/><stop offset="1" stop-color="#0F2744"/></linearGradient></defs>
<circle cx="32" cy="32" r="31" fill="#FFC533"/>
<circle cx="32" cy="32" r="28.500" fill="url(#{uid}g)"/>
<g clip-path="url(#{uid}c)">
<circle cx="44" cy="30" r="9.500" fill="#FFC533"/>
<g fill="none" stroke="#fff" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round">
<path d="M29 8.500v6"/>
<circle cx="29" cy="18.500" r="4.200"/>
<path d="M29 14.300v8.400M24.800 18.500h8.400"/>
<path d="M26.500 23.500 20 47M31.500 23.500 38 47"/>
<path d="M25.200 29h7.600M23.300 36h11.400M21.500 43h15"/>
<path d="m25.200 29 9.500 7M32.800 29l-9.500 7M23.300 36l13.200 7M34.700 36l-13.200 7"/>
</g>
<path d="M0 47c5-3 9-3 14 0s9 3 14 0 9-3 14 0 9 3 14 0 6-2 8-1v20H0Z" fill="#2FA85A"/>
<path d="M0 53c5-3 9-3 14 0s9 3 14 0 9-3 14 0 9 3 14 0 6-2 8-1v14H0Z" fill="#5CC9F5"/>
</g></svg>'''


def emblem_small():
    """Vereinfachtes Emblem für sehr kleine Größen (Favicon 16/32 px)."""
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<circle cx="32" cy="32" r="32" fill="#0F2744"/>
<circle cx="46" cy="27" r="10" fill="#FFC533"/>
<g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
<circle cx="28" cy="16" r="6"/>
<path d="M24 24 16 48M32 24l8 24M20 36h16"/>
</g>
<path d="M2 48c7-4 12-4 20 0s13 4 20 0 13-4 20 0v16H2Z" fill="#2FA85A"/>
</svg>'''


# ------------------------------------------------------------------ Vorher-nachher-Raum
def _box(x, y, w, h, rot=0, tone=0):
    fills = ["#C99B5B", "#BC8D4E", "#D3A96C"]
    f = fills[tone % 3]
    cx, cy = x + w / 2, y + h / 2
    return (f'<g transform="rotate({rot} {cx} {cy})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{f}" stroke="#8F6A38" stroke-width="2"/>'
            f'<rect x="{cx - 6}" y="{y}" width="12" height="{h}" fill="#E6CFA2" opacity=".75"/>'
            f'<path d="M{x} {y + h * .28}h{w}" stroke="#8F6A38" stroke-width="1.500" opacity=".6"/></g>')


def _bag(cx, cy, rx, ry, fill="#2C3440"):
    return (f'<path d="M{cx - rx} {cy + ry * .9}c-{rx * .2} -{ry * 1.300} {rx * .5} -{ry * 1.800} {rx} -{ry * 1.800}s{rx * 1.200} {ry * .5} {rx} {ry * 1.800}Z" fill="{fill}"/>'
            f'<path d="M{cx - 7} {cy - ry * .95}l7 -13 8 13Z" fill="{fill}"/>'
            f'<path d="M{cx - rx * .45} {cy - ry * .2}c{rx * .2} {ry * .4} {rx * .1} {ry * .7} 0 {ry}" stroke="#4A5564" stroke-width="2" fill="none" stroke-linecap="round"/>')


def _star(x, y, r, fill="#FFC533"):
    s = r * .28
    return (f'<path d="M{x} {y - r}l{s} {r - s} {r - s} {s} -{r - s} {s} -{s} {r - s} -{s} -{r - s} -{r - s} -{s} {r - s} -{s}Z" fill="{fill}"/>')


def room(clean, uid):
    wall = "#F3EFE5" if clean else "#CDBF9F"
    wall2 = "#E7E1D2" if clean else "#B9AA88"
    floor = "#D2A56E" if clean else "#8C6E4F"
    floor_line = "#B98C55" if clean else "#6F563C"
    base = "#FFFFFF" if clean else "#A99A7C"
    frame = "#FFFFFF" if clean else "#B5A88C"
    label = "Nachher: leerer, besenreiner Raum" if clean else "Vorher: vollgestellter Raum vor der Entrümpelung"
    o = [f'<svg viewBox="0 0 640 440" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{label}">']
    o.append(f'<defs><linearGradient id="{uid}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wall}"/><stop offset="1" stop-color="{wall2}"/></linearGradient>'
             f'<linearGradient id="{uid}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD0FF"/><stop offset="1" stop-color="#E4F4FF"/></linearGradient></defs>')
    o.append(f'<rect width="640" height="300" fill="url(#{uid}w)"/>')
    o.append(f'<rect y="300" width="640" height="140" fill="{floor}"/>')
    for i in range(-9, 10):
        o.append(f'<path d="M{320 + i * 44} 300 {320 + i * 100} 440" stroke="{floor_line}" stroke-width="1.500" opacity=".7"/>')
    o.append(f'<path d="M0 336h640M0 384h640" stroke="{floor_line}" stroke-width="1" opacity=".35"/>')
    o.append(f'<rect y="290" width="640" height="11" fill="{base}"/><path d="M0 301h640" stroke="#000" stroke-opacity=".12" stroke-width="2"/>')

    # Fenster
    if clean:
        o.append(f'<rect x="56" y="46" width="188" height="170" rx="4" fill="{frame}"/><rect x="66" y="56" width="168" height="150" fill="url(#{uid}s)"/>')
        o.append('<circle cx="196" cy="92" r="17" fill="#FFD866"/><path d="M82 150c10-13 30-13 37-2 9-7 24-3 26 8H80c-2-2 0-4 2-6Z" fill="#fff" opacity=".95"/>')
        o.append(f'<path d="M150 56v150M66 131h168" stroke="{frame}" stroke-width="7"/>')
        o.append('<path d="M66 206 20 440h330L234 206Z" fill="#fff" opacity=".2"/>')
    else:
        o.append(f'<rect x="56" y="46" width="188" height="170" rx="4" fill="{frame}"/><rect x="66" y="56" width="168" height="150" fill="#A9B4AE"/>')
        o.append('<path d="M70 190c30-40 60-10 90-60s50-30 70-60" stroke="#8F9A93" stroke-width="14" fill="none" opacity=".5"/>')
        o.append(f'<path d="M150 56v150M66 131h168" stroke="{frame}" stroke-width="7"/>')
        for k in range(7):
            o.append(f'<path d="M64 {62 + k * 11} 236 {74 + k * 13}" stroke="#8C7F64" stroke-width="5" stroke-linecap="round"/>')
        o.append('<path d="M236 74 250 200" stroke="#6F644E" stroke-width="2"/>')
    o.append(f'<rect x="46" y="214" width="208" height="11" rx="3" fill="{frame}"/><path d="M46 225h208" stroke="#000" stroke-opacity=".12" stroke-width="2"/>')

    # Tür
    door = "#FFFFFF" if clean else "#A08D6C"
    o.append(f'<rect x="498" y="88" width="104" height="212" fill="{frame}"/><rect x="506" y="96" width="88" height="204" fill="{door}"/>')
    o.append(f'<rect x="516" y="108" width="68" height="78" rx="2" fill="none" stroke="#000" stroke-opacity=".1" stroke-width="2"/><rect x="516" y="198" width="68" height="90" rx="2" fill="none" stroke="#000" stroke-opacity=".1" stroke-width="2"/>')
    o.append('<circle cx="518" cy="196" r="5" fill="#C9A24A"/>')

    # Deckenlampe
    o.append('<path d="M330 0v34" stroke="#5B6470" stroke-width="2"/>')
    if clean:
        o.append('<path d="M306 60c0-16 10-26 24-26s24 10 24 26Z" fill="#fff" stroke="#D9D2C2" stroke-width="2"/><circle cx="330" cy="62" r="5" fill="#FFE08A"/>')
    else:
        o.append('<circle cx="330" cy="42" r="8" fill="#E9E2C6" stroke="#8C7F64" stroke-width="2"/>')

    if clean:
        # Glanz, Besen, Pflanze, Funkeln
        o.append('<path d="M360 300 300 440h70l40-140ZM470 300l-10 140h36l14-140Z" fill="#fff" opacity=".16"/>')
        o.append('<path d="M452 112 438 292" stroke="#B9824A" stroke-width="6" stroke-linecap="round"/>')
        o.append('<path d="M420 286h38l8 34h-56Z" fill="#F2B632"/><path d="M420 286h38" stroke="#C9302C" stroke-width="6"/><path d="M418 300v20M428 298v22M438 298v22M448 298v22M458 300v20" stroke="#C98F1B" stroke-width="2"/>')
        o.append('<path d="M196 214h30l-4-22h-22Z" fill="#C8643C"/><path d="M211 192c-2-18-14-24-22-22 2 10 10 18 22 22ZM211 192c0-20 10-30 20-30 2 12-6 24-20 30ZM211 192c-8-10-6-26 0-34 6 8 8 24 0 34Z" fill="#2FA85A"/>')
        for (x, y, r, c) in [(300, 150, 16, "#FFC533"), (372, 214, 9, "#FFC533"), (120, 352, 12, "#fff"), (426, 380, 15, "#fff"), (560, 60, 11, "#FFC533"), (250, 396, 8, "#FFC533"), (584, 356, 9, "#fff")]:
            o.append(_star(x, y, r, c))
    else:
        # Flecken, Spinnweben, Tapete
        o.append('<ellipse cx="420" cy="70" rx="60" ry="26" fill="#000" opacity=".07"/><ellipse cx="300" cy="250" rx="80" ry="22" fill="#000" opacity=".06"/><ellipse cx="610" cy="40" rx="40" ry="30" fill="#000" opacity=".07"/>')
        o.append('<path d="M0 0 62 48M0 0 20 70M0 0 84 16M14 50c12 2 28-6 36-14M30 22c4 10 2 22-4 30M52 10c4 14 2 24-6 32" stroke="#fff" stroke-width="1.200" fill="none" opacity=".75"/>')
        o.append('<path d="M640 0v70l-40-30 10-40Z" fill="#B3A27F"/><path d="M600 40 640 70" stroke="#8C7F64" stroke-width="1.500"/>')
        # schiefes Bild
        o.append('<g transform="rotate(-11 310 120)"><rect x="278" y="92" width="64" height="52" fill="#6E5338"/><rect x="285" y="99" width="50" height="38" fill="#9DB2A8"/><path d="M285 130l14-14 10 9 12-16 14 21v7h-50Z" fill="#6F8F7E"/></g>')
        # Schrank
        o.append('<rect x="372" y="104" width="112" height="196" rx="3" fill="#6E5338"/><rect x="380" y="112" width="46" height="180" fill="#5A432C"/><path d="M430 112l56 16v178l-56-14Z" fill="#7F6142" stroke="#4E3A26" stroke-width="2"/><circle cx="438" cy="206" r="3.500" fill="#D7B56D"/>')
        o.append('<path d="M386 150c8 30 4 70 10 110M402 140c-4 36 6 80 2 124" stroke="#B4544C" stroke-width="9" stroke-linecap="round" opacity=".9"/><path d="M414 146c2 30-4 60 2 100" stroke="#4C7A9B" stroke-width="9" stroke-linecap="round"/>')
        # Teppichrolle
        o.append('<g transform="rotate(13 500 250)"><rect x="486" y="150" width="30" height="190" rx="14" fill="#9B3D3D"/><ellipse cx="501" cy="156" rx="15" ry="7" fill="#C56A5E"/><ellipse cx="501" cy="156" rx="7" ry="3" fill="#7A2C2C"/><path d="M486 210h30M486 270h30" stroke="#7A2C2C" stroke-width="3"/></g>')
        # Stehlampe
        o.append('<path d="M128 306 100 168" stroke="#4A4F57" stroke-width="5" stroke-linecap="round"/><path d="M70 172l56-12-14-46-30 7Z" fill="#D9C7A0" stroke="#8C7F64" stroke-width="2"/><ellipse cx="130" cy="308" rx="22" ry="6" fill="#4A4F57"/>')
        # Sofa
        o.append('<rect x="150" y="212" width="214" height="70" rx="16" fill="#6B5361"/><rect x="140" y="246" width="234" height="66" rx="14" fill="#7E6472"/><rect x="132" y="232" width="34" height="84" rx="12" fill="#6B5361"/><rect x="348" y="232" width="34" height="84" rx="12" fill="#6B5361"/>')
        o.append('<path d="M258 250v58" stroke="#5A4551" stroke-width="2"/><path d="M196 268l16 10-12 8" stroke="#E8DCC0" stroke-width="3" fill="none"/><rect x="150" y="312" width="10" height="12" fill="#3B2E36"/><rect x="354" y="312" width="10" height="12" fill="#3B2E36"/>')
        # Kartons hinten/auf Sofa
        o.append(_box(176, 196, 76, 56, -5, 1))
        o.append(_box(268, 204, 66, 50, 6, 2))
        o.append(_box(214, 152, 62, 48, 3, 0))
        # umgedrehter Stuhl
        o.append('<g stroke="#5A432C" stroke-width="5" stroke-linecap="round" fill="none"><path d="M300 150l-8-44M336 158l10-42M292 106l54 10"/></g><path d="M288 150l56 12-4 16-56-12Z" fill="#7F6142"/>')
        # Kartons vorn
        o.append(_box(22, 298, 96, 76, 0, 0))
        o.append(_box(38, 236, 74, 64, -5, 2))
        o.append(_box(396, 322, 100, 78, -3, 1))
        o.append(_box(428, 262, 76, 62, 5, 0))
        o.append(_box(538, 334, 92, 86, 3, 2))
        o.append(_box(104, 346, 104, 80, 4, 1))
        # Müllsäcke
        o.append(_bag(262, 372, 50, 40))
        o.append(_bag(332, 396, 40, 32, "#343D4A"))
        o.append(_bag(592, 300, 34, 28, "#343D4A"))
        # Fernseher, Zeitungen, Eimer, Kleinkram
        o.append('<rect x="196" y="392" width="78" height="54" rx="5" fill="#333941"/><rect x="204" y="400" width="52" height="40" rx="3" fill="#62717A"/><path d="M210 432l20-24" stroke="#fff" stroke-opacity=".25" stroke-width="5"/>')
        o.append('<g stroke="#8C7F64" stroke-width="1"><rect x="360" y="418" width="58" height="8" fill="#E8E1CF"/><rect x="364" y="410" width="56" height="8" fill="#DAD2BD"/><rect x="358" y="402" width="58" height="8" fill="#EDE7D6"/></g>')
        o.append('<path d="M500 404h40l-5 36h-30Z" fill="#4C7A9B"/><path d="M500 404c0-16 40-16 40 0" fill="none" stroke="#2F4E64" stroke-width="3"/>')
        o.append('<circle cx="150" cy="432" r="6" fill="#B4544C"/><rect x="430" y="412" width="22" height="6" rx="3" fill="#D7B56D" transform="rotate(20 440 415)"/><path d="M560 430l24-8" stroke="#5A432C" stroke-width="5" stroke-linecap="round"/>')
        o.append('<rect width="640" height="440" fill="#3A2F1D" opacity=".1"/>')
    o.append('</svg>')
    return "".join(o)


# ------------------------------------------------------------------ Gebietskarte
_K = 480.0
_LON0, _LAT0 = 8.28, 53.96
_COS = math.cos(math.radians(53.6))


def _p(lon, lat):
    return round((lon - _LON0) * _COS * _K, 1), round((_LAT0 - lat) * _K, 1)


def _poly(pts):
    return "M" + " L".join(f"{x} {y}" for x, y in (_p(a, b) for a, b in pts)) + "Z"


def area_map():
    W, H = 600, 440
    main = [(8.95, 52.9), (8.80, 53.08), (8.62, 53.17), (8.50, 53.25), (8.48, 53.36), (8.54, 53.48), (8.575, 53.55),
            (8.52, 53.65), (8.50, 53.74), (8.55, 53.82), (8.62, 53.872), (8.71, 53.874), (8.80, 53.846), (8.92, 53.832),
            (9.05, 53.836), (9.28, 53.846), (9.38, 53.77), (9.47, 53.69), (9.56, 53.62), (9.75, 53.555), (9.95, 53.525),
            (10.4, 53.48), (10.4, 52.9)]
    west = [(8.0, 52.9), (8.86, 52.9), (8.72, 53.07), (8.55, 53.16), (8.44, 53.25), (8.42, 53.37), (8.48, 53.48),
            (8.50, 53.545), (8.40, 53.60), (8.0, 53.62)]
    north = [(8.98, 54.1), (9.02, 53.97), (9.14, 53.898), (9.30, 53.888), (9.42, 53.80), (9.52, 53.72), (9.61, 53.65),
             (9.78, 53.588), (9.95, 53.556), (10.4, 53.52), (10.4, 54.1)]
    o = [f'<svg class="map" viewBox="0 0 {W} {H}" role="img" aria-label="Karte des Einsatzgebiets: von Cuxhaven über Otterndorf und Bremerhaven bis Stade und Hamburg">']
    o.append(f'<defs><clipPath id="mapclip"><rect width="{W}" height="{H}" rx="22"/></clipPath>'
             '<pattern id="mapwave" width="36" height="14" patternUnits="userSpaceOnUse"><path d="M0 7c6-5 12-5 18 0s12 5 18 0" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.400"/></pattern></defs>')
    o.append(f'<g clip-path="url(#mapclip)"><rect width="{W}" height="{H}" fill="#CFE6F8"/><rect width="{W}" height="{H}" fill="url(#mapwave)"/>')
    for pts in (west, north):
        o.append(f'<path d="{_poly(pts)}" fill="#E9EFE2" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>')
    o.append(f'<path d="{_poly(main)}" fill="#F3F6EA" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>')
    cx, cy = _p(8.70, 53.862)
    for r, op in ((108, .3), (216, .16), (330, .1)):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFC533" fill-opacity="{op}" stroke="#0F2744" stroke-opacity=".3" stroke-dasharray="4 6"/>')
    # Strecken ab Cuxhaven
    for lon, lat in ((8.58, 53.55), (9.14, 53.70), (9.476, 53.60), (9.99, 53.55)):
        x, y = _p(lon, lat)
        o.append(f'<path class="map-route" d="M{cx} {cy} L{x} {y}" stroke="#0F2744" stroke-opacity=".35" stroke-width="1.600" stroke-dasharray="2 7" stroke-linecap="round"/>')
    o.append('<g font-family="Manrope,Arial,sans-serif" font-size="11" font-weight="700" fill="#5D7FA3" letter-spacing="2">')
    x, y = _p(8.33, 53.86); o.append(f'<text x="{x}" y="{y}">NORDSEE</text>')
    x, y = _p(9.19, 53.868); o.append(f'<text x="{x}" y="{y}" font-size="9" transform="rotate(-2 {x} {y})">ELBE</text>')
    x, y = _p(8.435, 53.40); o.append(f'<text x="{x}" y="{y}" font-size="9" transform="rotate(-80 {x} {y})">WESER</text>')
    o.append('</g>')
    places = [  # Name, lon, lat, dx, dy, Anker, groß
        ("Otterndorf", 8.90, 53.808, 8, 14, "start", 0),
        ("Nordholz", 8.61, 53.78, -8, 4, "end", 0),
        ("Dorum", 8.57, 53.69, -8, 4, "end", 0),
        ("Bad Bederkesa", 8.84, 53.63, 8, 4, "start", 0),
        ("Hemmoor", 9.14, 53.70, 8, 4, "start", 0),
        ("Bremervörde", 9.14, 53.485, 8, 4, "start", 0),
        ("Stade", 9.476, 53.60, 8, 12, "start", 0),
        ("Bremerhaven", 8.58, 53.55, 9, 5, "start", 1),
        ("Hamburg", 9.99, 53.55, 0, 18, "middle", 1),
        ("Bremen", 8.80, 53.08, 9, 4, "start", 1),
    ]
    o.append('<g font-family="Manrope,Arial,sans-serif" font-weight="700" fill="#0F2744">')
    for name, lon, lat, dx, dy, anc, big in places:
        x, y = _p(lon, lat)
        r = 4.500 if big else 3
        fs = 12.500 if big else 10.500
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#0F2744" stroke="#fff" stroke-width="1.500"/>'
                 f'<text x="{x + dx}" y="{y + dy}" font-size="{fs}" text-anchor="{anc}" paint-order="stroke" stroke="#F3F6EA" stroke-width="3" stroke-linejoin="round">{name}</text>')
    o.append('</g>')
    o.append(f'<circle class="map-pulse" cx="{cx}" cy="{cy}" r="9" fill="#FFC533" opacity=".6"/>'
             f'<circle cx="{cx}" cy="{cy}" r="7.500" fill="#FFC533" stroke="#0F2744" stroke-width="2.500"/>'
             f'<g transform="translate({cx + 14} {cy - 22})"><rect width="96" height="26" rx="13" fill="#0F2744"/>'
             '<text x="48" y="17.500" text-anchor="middle" font-family="Archivo,Arial,sans-serif" font-size="13" font-weight="800" fill="#fff">Cuxhaven</text></g>')
    o.append('</g></svg>')
    return "".join(o)
