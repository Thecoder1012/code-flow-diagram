#!/usr/bin/env python3
"""Generates every SVG in this repository, in light and dark variants.

Run from the repository root:  python make_assets.py
No dependencies beyond the standard library. All output is written flat, beside
this file, so the repository stays folder-free.
"""

CH, BGF, NEU = "#D85A30", "#85B7EB", "#B4B2A9"
LAT_L, LAT_D = "#CECBF6", "#7F77DD"
TEAL, PEACH, GREYB = "#5DCAA5", "#F0997B", "#D3D1C7"

THEME = {
    "light": dict(text="#2f2f2c", muted="#73726c", faint="#a3a19a", line="#b4b2a9",
                  pale="#F4F2EC", card="#ffffff", dark="#2C2C2A", accent="#534AB7"),
    "dark":  dict(text="#e6e4da", muted="#a5a39a", faint="#77756e", line="#5F5E5A",
                  pale="#2a2a27", card="#1c1c1a", dark="#0b0b0b", accent="#AFA9EC"),
}

FONT = ('<style>text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",'
        'Helvetica,Arial,sans-serif}</style>')


def marker(T, ident="a"):
    return (f'<defs><marker id="{ident}" viewBox="0 0 10 10" refX="8" refY="5" '
            f'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
            f'<path d="M2 1L8 5L2 9" fill="none" stroke="{T["line"]}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round"/></marker></defs>')


def glyph(kind, x, y, T, size=48):
    k = size / 48.0
    s = f'stroke="{T["line"]}" stroke-width="0.6"'

    def person(fx, fy, c):
        return (f'<circle cx="{fx+24*k:.1f}" cy="{fy+16*k:.1f}" r="{6.5*k:.1f}" fill="{c}"/>'
                f'<rect x="{fx+15*k:.1f}" y="{fy+25*k:.1f}" width="{18*k:.1f}" '
                f'height="{16*k:.1f}" rx="{5.5*k:.1f}" fill="{c}"/>')

    if kind == "image":
        return f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{5*k:.1f}" fill="{BGF}" {s}/>' + person(x, y, CH)
    if kind == "cutout":
        return f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{5*k:.1f}" fill="{NEU}" {s}/>' + person(x, y, CH)
    if kind == "mask":
        return f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{5*k:.1f}" fill="{T["dark"]}" {s}/>' + person(x, y, "#ffffff")
    if kind == "latent":
        out = f'<rect x="{x}" y="{y+7*k:.1f}" width="{size}" height="{34*k:.1f}" rx="{4*k:.1f}" fill="{T["pale"]}" {s}/>'
        for i in range(1, 4):
            out += f'<line x1="{x+i*12*k:.1f}" y1="{y+7*k:.1f}" x2="{x+i*12*k:.1f}" y2="{y+41*k:.1f}" stroke="{LAT_D}" stroke-width="0.6"/>'
        for j in range(1, 3):
            out += f'<line x1="{x}" y1="{y+(7+j*11.3)*k:.1f}" x2="{x+size}" y2="{y+(7+j*11.3)*k:.1f}" stroke="{LAT_D}" stroke-width="0.6"/>'
        return out
    if kind == "tokens":
        on = {5, 6, 9, 10, 13}
        out = ""
        for i in range(16):
            r, q = divmod(i, 4)
            out += (f'<rect x="{x+q*12*k:.1f}" y="{y+r*12*k:.1f}" width="{10*k:.1f}" '
                    f'height="{10*k:.1f}" rx="{2.5*k:.1f}" fill="{CH if i in on else LAT_L}" {s}/>')
        return out
    if kind == "sequence":
        out, cx = "", x
        for w, f in zip([11, 14, 14, 9], [GREYB, TEAL, BGF, PEACH]):
            out += (f'<rect x="{cx:.1f}" y="{y+13*k:.1f}" width="{(w-1)*k:.1f}" '
                    f'height="{22*k:.1f}" rx="{2.5*k:.1f}" fill="{f}" {s}/>')
            cx += w * k
        out += f'<path d="M{x+39*k:.1f} {y+8*k:.1f} L{x+39*k:.1f} {y+40*k:.1f}" stroke="{CH}" stroke-width="1.6"/>'
        return out
    if kind == "bias":
        return (f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{4*k:.1f}" fill="{T["pale"]}" {s}/>'
                f'<rect x="{x+35*k:.1f}" y="{y}" width="{13*k:.1f}" height="{17*k:.1f}" fill="{PEACH}"/>'
                f'<rect x="{x+35*k:.1f}" y="{y+17*k:.1f}" width="{13*k:.1f}" height="{31*k:.1f}" fill="{NEU}"/>'
                f'<line x1="{x+35*k:.1f}" y1="{y}" x2="{x+35*k:.1f}" y2="{y+size}" stroke="{T["line"]}" stroke-width="0.6"/>')
    if kind == "layers":
        out = ""
        for i in range(5):
            out += (f'<rect x="{x}" y="{y+(3+i*10)*k:.1f}" width="{size}" height="{7*k:.1f}" '
                    f'rx="{2.5*k:.1f}" fill="{LAT_D if i == 2 else LAT_L}" {s}/>')
        return out
    if kind == "knob":
        return (f'<rect x="{x}" y="{y+20*k:.1f}" width="{size}" height="{9*k:.1f}" rx="{4.5*k:.1f}" fill="{LAT_L}" {s}/>'
                f'<rect x="{x}" y="{y+20*k:.1f}" width="{28*k:.1f}" height="{9*k:.1f}" rx="{4.5*k:.1f}" fill="{CH}"/>'
                f'<circle cx="{x+28*k:.1f}" cy="{y+24.5*k:.1f}" r="{7*k:.1f}" fill="{CH}" stroke="{T["card"]}" stroke-width="1.6"/>')
    if kind == "inert":
        return (f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{5*k:.1f}" fill="none" {s} stroke-dasharray="3.5 3.5"/>'
                f'<line x1="{x+13*k:.1f}" y1="{y+35*k:.1f}" x2="{x+35*k:.1f}" y2="{y+13*k:.1f}" stroke="{NEU}" stroke-width="2.2"/>')
    if kind == "receipt":
        out = f'<rect x="{x+6*k:.1f}" y="{y}" width="{36*k:.1f}" height="{size}" rx="{4*k:.1f}" fill="{T["card"]}" {s}/>'
        for j, w in enumerate([22, 22, 15]):
            out += (f'<line x1="{x+13*k:.1f}" y1="{y+(13+j*9)*k:.1f}" x2="{x+(13+w)*k:.1f}" '
                    f'y2="{y+(13+j*9)*k:.1f}" stroke="{NEU}" stroke-width="1.6"/>')
        return out
    return ""


# --------------------------------------------------------------------------- banner
def banner(mode):
    T = THEME[mode]
    w, h = 900, 260
    chain = ["image", "mask", "latent", "tokens", "sequence", "bias", "receipt"]
    g, gap, sz = len(chain), 42, 44
    total = g * sz + (g - 1) * gap
    x0, gy = (w - total) / 2, 168
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
         f'role="img" aria-label="code-flow-diagram">', FONT, marker(T)]
    p.append(f'<rect x="0" y="0" width="{w}" height="{h}" rx="18" fill="{T["pale"]}"/>')
    p.append(f'<text x="{w/2}" y="74" text-anchor="middle" font-size="42" font-weight="500" '
             f'fill="{T["text"]}" letter-spacing="-0.5">code-flow-diagram</text>')
    p.append(f'<text x="{w/2}" y="110" text-anchor="middle" font-size="16" fill="{T["muted"]}">'
             f'source code into an illustrated, drill-down flowchart</text>')
    p.append(f'<text x="{w/2}" y="134" text-anchor="middle" font-size="16" fill="{T["muted"]}">'
             f'that explains why each stage exists, not which function it calls</text>')
    for i, kind in enumerate(chain):
        x = x0 + i * (sz + gap)
        p.append(glyph(kind, x, gy, T, sz))
        if i < g - 1:
            p.append(f'<line x1="{x+sz+9:.1f}" y1="{gy+sz/2:.1f}" x2="{x+sz+gap-9:.1f}" '
                     f'y2="{gy+sz/2:.1f}" stroke="{T["line"]}" stroke-width="1.2" marker-end="url(#a)"/>')
    p.append(f'<text x="{w/2}" y="242" text-anchor="middle" font-size="12.5" fill="{T["faint"]}">'
             f'shape carries type, so colour is free to carry role</text>')
    p.append("</svg>")
    return "\n".join(p)


# ------------------------------------------------------------------------ procedure
STEPS = [("read every file", "no drawing yet"),
         ("name the artifacts", "what crosses each edge"),
         ("find the loop", "what is frozen, what moves"),
         ("draw and report", "diagram plus divergences")]


def procedure(mode):
    T = THEME[mode]
    w, h, bw, bh, gap = 900, 170, 188, 74, 38
    x0 = (w - (4 * bw + 3 * gap)) / 2
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
         f'role="img" aria-label="Four step procedure">', FONT, marker(T)]
    for i, (title, sub) in enumerate(STEPS):
        x = x0 + i * (bw + gap)
        last = i == 3
        p.append(f'<rect x="{x}" y="34" width="{bw}" height="{bh}" rx="12" '
                 f'fill="{LAT_L if last else T["pale"]}" stroke="{T["accent"] if last else T["line"]}" '
                 f'stroke-width="{1.2 if last else 0.6}"/>')
        p.append(f'<text x="{x+bw/2}" y="66" text-anchor="middle" font-size="15" font-weight="500" '
                 f'fill="{"#26215C" if last else T["text"]}">{title}</text>')
        p.append(f'<text x="{x+bw/2}" y="88" text-anchor="middle" font-size="12.5" '
                 f'fill="{"#3C3489" if last else T["muted"]}">{sub}</text>')
        p.append(f'<circle cx="{x+18}" cy="{34+bh-16}" r="9" fill="none" stroke="{T["line"]}" stroke-width="0.6"/>')
        p.append(f'<text x="{x+18}" y="{34+bh-12}" text-anchor="middle" font-size="11" '
                 f'fill="{T["muted"]}">{i+1}</text>')
        if not last:
            p.append(f'<line x1="{x+bw+8}" y1="71" x2="{x+bw+gap-8}" y2="71" stroke="{T["line"]}" '
                     f'stroke-width="1.4" marker-end="url(#a)"/>')
    p.append(f'<text x="{w/2}" y="146" text-anchor="middle" font-size="13" fill="{T["muted"]}">'
             f'steps one to three happen before a single box is placed</text>')
    p.append("</svg>")
    return "\n".join(p)


# ----------------------------------------------------------------------- vocabulary
VOCAB = [("image", "image in a scene"), ("cutout", "subject on flat grey"),
         ("mask", "segmentation"), ("latent", "latent array"),
         ("tokens", "tokens, subset marked"), ("sequence", "sequence with regions"),
         ("bias", "matrix as structure"), ("layers", "repeated layers"),
         ("knob", "scalar strength"), ("inert", "disabled / passthrough"),
         ("receipt", "written artifact"), ("", "")]


def vocabulary(mode):
    T = THEME[mode]
    cols, cw, ch = 4, 216, 116
    rows = 3
    w, h = 24 + cols * cw, 24 + rows * ch
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
         f'role="img" aria-label="Shape vocabulary">', FONT]
    for i, (kind, label) in enumerate(VOCAB):
        if not kind:
            continue
        r, c = divmod(i, cols)
        x, y = 12 + c * cw, 12 + r * ch
        p.append(f'<rect x="{x}" y="{y}" width="{cw-14}" height="{ch-14}" rx="12" '
                 f'fill="{T["card"]}" stroke="{T["line"]}" stroke-width="0.6" stroke-opacity="0.55"/>')
        p.append(glyph(kind, x + (cw - 14) / 2 - 24, y + 20, T))
        p.append(f'<text x="{x+(cw-14)/2}" y="{y+92}" text-anchor="middle" font-size="13" '
                 f'fill="{T["muted"]}">{label}</text>')
    p.append("</svg>")
    return "\n".join(p)


# ------------------------------------------------------------------- output preview
def preview(mode):
    T = THEME[mode]
    w, h = 900, 400
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
         f'role="img" aria-label="Preview of the generated output">', FONT, marker(T)]

    def pill(x, y, label, sub, fill, stroke, tc):
        return (f'<rect x="{x}" y="{y}" width="188" height="50" rx="10" fill="{fill}" '
                f'stroke="{stroke}" stroke-width="0.7"/>'
                f'<text x="{x+94}" y="{y+21}" text-anchor="middle" font-size="13.5" '
                f'font-weight="500" fill="{tc}">{label}</text>'
                f'<text x="{x+94}" y="{y+39}" text-anchor="middle" font-size="11.5" '
                f'fill="{T["muted"]}">{sub}</text>')

    p.append(f'<text x="40" y="28" font-size="12.5" fill="{T["faint"]}">stage map</text>')
    p.append(pill(40, 42, "preflight", "refuse bad configs", T["pale"], T["line"], T["text"]))
    p.append(pill(40, 104, "install", "open the seams", T["pale"], T["line"], T["text"]))
    p.append(f'<line x1="134" y1="94" x2="134" y2="100" stroke="{T["line"]}" stroke-width="1.2" marker-end="url(#a)"/>')
    p.append(f'<rect x="26" y="170" width="216" height="200" rx="14" fill="none" '
             f'stroke="{T["line"]}" stroke-width="0.8" stroke-dasharray="5 4"/>')
    p.append(f'<text x="40" y="190" font-size="11.5" fill="{T["muted"]}">once per hop</text>')
    p.append(f'<line x1="134" y1="156" x2="134" y2="196" stroke="{T["line"]}" stroke-width="1.2" marker-end="url(#a)"/>')
    p.append(pill(40, 200, "set anchor", "who to look like", "#EEEDFE", LAT_D, "#26215C"))
    p.append(pill(40, 258, "forward + mask", "the actual lever", "#FAECE7", CH, "#712B13"))
    p.append(pill(40, 316, "close hop", "disarm, advance", T["pale"], T["line"], T["text"]))
    p.append(f'<line x1="134" y1="252" x2="134" y2="256" stroke="{T["line"]}" stroke-width="1.2"/>')
    p.append(f'<line x1="134" y1="310" x2="134" y2="314" stroke="{T["line"]}" stroke-width="1.2"/>')
    p.append(f'<path d="M242 341 L262 341 L262 225 L242 225" fill="none" stroke="{T["line"]}" '
             f'stroke-width="1.2" stroke-dasharray="4 4" marker-end="url(#a)"/>')

    p.append(f'<path d="M282 225 L330 225" fill="none" stroke="{T["accent"]}" stroke-width="1.4" marker-end="url(#a)"/>')
    p.append(f'<text x="306" y="216" text-anchor="middle" font-size="11.5" fill="{T["accent"]}">click</text>')

    p.append(f'<rect x="346" y="20" width="514" height="360" rx="16" fill="{T["card"]}" '
             f'stroke="{T["line"]}" stroke-width="0.7"/>')
    p.append(f'<text x="370" y="46" font-size="12.5" fill="{T["faint"]}">stage detail</text>')

    def chip(y, kind, label, txt):
        s = (f'<rect x="370" y="{y}" width="466" height="56" rx="10" fill="none" '
             f'stroke="{T["line"]}" stroke-width="0.7" stroke-dasharray="4 3"/>')
        s += glyph(kind, 384, y + 10, T, 36)
        s += f'<text x="434" y="{y+22}" font-size="11.5" fill="{T["faint"]}">{label}</text>'
        s += f'<text x="434" y="{y+40}" font-size="13" fill="{T["text"]}">{txt}</text>'
        return s

    def node(y, kind, title, sub, fill, stroke, tc):
        s = (f'<rect x="370" y="{y}" width="466" height="60" rx="10" fill="{fill}" '
             f'stroke="{stroke}" stroke-width="0.7"/>')
        s += glyph(kind, 386, y + 12, T, 36)
        s += f'<text x="440" y="{y+25}" font-size="13.5" font-weight="500" fill="{tc}">{title}</text>'
        s += f'<text x="440" y="{y+44}" font-size="11.5" fill="{T["muted"]}">{sub}</text>'
        return s

    p.append(chip(58, "tokens", "in", "labelled anchor patches, plus the last keyframe"))
    p.append(f'<line x1="603" y1="118" x2="603" y2="134" stroke="{T["line"]}" stroke-width="1.2" marker-end="url(#a)"/>')
    p.append(node(138, "knob", "Arm the controller for this call", "Set the strength; discard any stale bias",
                  "#EEEDFE", LAT_D, "#26215C"))
    p.append(f'<line x1="603" y1="200" x2="603" y2="216" stroke="{T["line"]}" stroke-width="1.2" marker-end="url(#a)"/>')
    p.append(node(220, "bias", "Push the background out of reach", "Zero after softmax, so the scene cannot leak",
                  "#FAECE7", CH, "#712B13"))
    p.append(f'<line x1="603" y1="282" x2="603" y2="298" stroke="{T["line"]}" stroke-width="1.2" marker-end="url(#a)"/>')
    p.append(chip(302, "image", "out", "a keyframe that kept the subject, not the room"))
    p.append("</svg>")
    return "\n".join(p)


if __name__ == "__main__":
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    for mode in ("light", "dark"):
        for name, fn in (("banner", banner), ("procedure", procedure),
                         ("vocabulary", vocabulary), ("preview", preview)):
            with open(os.path.join(here, f"{name}-{mode}.svg"), "w") as f:
                f.write(fn(mode))
    print("wrote 8 svg assets")
