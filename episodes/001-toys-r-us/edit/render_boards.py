#!/usr/bin/env python3
"""Draw one 1280x720 board per shot in timeline.json (animatic v1). Boards show the END state of each
shot (all builds complete). Burned-in slate: shot ID, type, scene, cue words. Timecode is added by ffmpeg."""
import json, os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(EP)); FONTS = os.path.join(ROOT, "motion/public/fonts")
OUT = os.path.join(HERE, "boards"); os.makedirs(OUT, exist_ok=True)
W, H = 1280, 720
C = dict(deep="#042C53", ink="#0C447C", night="#021A33", amber="#EF9F27", amberHot="#FFB648", cream="#F1EFE8",
         muted="#B5D4F4", grid="#1A4F85", blue="#378ADD", red="#E0574F", paper="#F4F1E8", paperInk="#1B2430")
SCENES = {"01": "Hook", "02": "Thesis", "03": "The climb", "04": "The cracks", "05": "The fork in the road", "06": "The way out",
          "07": "Let's do the math", "08": "Still a giant", "09": "Myth vs number", "10": "The Amazon deal", "11": "The end", "12": "The lesson"}

_fc = {}
def F(kind, size):
    key = (kind, size)
    if key not in _fc:
        if kind.startswith("lora"):
            f = ImageFont.truetype(os.path.join(FONTS, "Lora-Variable.ttf"), size)
            try: f.set_variation_by_axes([700 if kind == "lora_b" else 500])
            except Exception: pass
        else:
            f = ImageFont.truetype(os.path.join(FONTS, {"reg": "Inter-Regular.otf", "med": "Inter-Medium.otf", "semi": "Inter-SemiBold.otf",
                                                    "bold": "Inter-Bold.otf", "xb": "Inter-ExtraBold.otf", "black": "Inter-Black.otf"}[kind]), size)
        _fc[key] = f
    return _fc[key]

def hexa(h, a=255):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)

def backdrop():
    # radial glow ink -> deep -> night, plus faint grid
    img = Image.new("RGB", (W, H), C["night"])
    glow = Image.new("RGB", (W // 4, H // 4), C["night"])
    px = glow.load(); cx, cy = W / 8, H / 8 * 0.85
    a, b, n = hexa(C["ink"]), hexa(C["deep"]), hexa(C["night"])
    for y in range(H // 4):
        for x in range(W // 4):
            d = math.hypot((x - cx) / (W / 4 * 0.7), (y - cy) / (H / 4 * 0.6))
            if d < 0.45: t = d / 0.45; c = [a[i] + (b[i] - a[i]) * t for i in range(3)]
            else: t = min(1, (d - 0.45) / 0.55); c = [b[i] + (n[i] - b[i]) * t for i in range(3)]
            px[x, y] = tuple(int(v) for v in c)
    img = glow.resize((W, H), Image.BICUBIC)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g, "RGBA")
    for x in range(0, W, 64): d.line([(x, 0), (x, H)], fill=hexa(C["grid"], 34))
    for y in range(0, H, 64): d.line([(0, y), (W, y)], fill=hexa(C["grid"], 34))
    img = Image.alpha_composite(img.convert("RGBA"), g)
    return vignette(img)

def vignette(img):
    v = Image.new("L", (W // 8, H // 8), 0); p = v.load()
    for y in range(H // 8):
        for x in range(W // 8):
            d = math.hypot((x - W / 16) / (W / 16), (y - H / 16) / (H / 16))
            p[x, y] = int(max(0, min(1, (d - 0.62) / 0.5)) * 150)
    v = v.resize((W, H), Image.BICUBIC)
    black = Image.new("RGBA", (W, H), (0, 0, 0, 255)); black.putalpha(v)
    return Image.alpha_composite(img.convert("RGBA"), black)

BG = None

def text_w(d, s, f): return d.textlength(s, font=f)

def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(d, t, f) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def fit(d, s, kind, size, maxw, maxlines=2, minsize=28):
    while size > minsize:
        f = F(kind, size); ls = wrap(d, s, f, maxw)
        if len(ls) <= maxlines: return f, ls
        size -= 4
    f = F(kind, minsize); return f, wrap(d, s, f, maxw)

def center_lines(d, lines, f, y, fill, gap=1.12):
    lh = f.size * gap
    for i, l in enumerate(lines):
        d.text((W / 2, y + i * lh), l, font=f, fill=fill, anchor="ma")
    return y + len(lines) * lh

def source(d, s, light=False):
    if not s: return
    d.text((64, H - 78), "SOURCE  " + s, font=F("med", 15), fill=hexa("#5F6B78" if light else C["muted"], 210))

def ai_tag(d):
    t = "AI-generated image"; f = F("med", 13); w = text_w(d, t, f)
    d.rounded_rectangle([W - 64 - w - 20, 52, W - 64, 76], 6, fill=(0, 0, 0, 120))
    d.text((W - 64 - w - 10, 64), t, font=f, fill=hexa(C["cream"], 200), anchor="lm")

def cover(path, dim=0.0):
    im = Image.open(path).convert("RGB")
    s = max(W / im.width, H / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2; im = im.crop((x, y, x + W, y + H))
    if dim: im = ImageEnhance.Brightness(im).enhance(1 - dim)
    return vignette(im)

def placeholder(s):
    im = Image.new("RGBA", (W, H), hexa("#1E242B")); d = ImageDraw.Draw(im, "RGBA")
    for i in range(-H, W, 28): d.line([(i, 0), (i + H, H)], fill=hexa("#262D35"), width=10)
    d.rectangle([40, 40, W - 40, H - 40], outline=hexa("#5A6470"), width=2)
    d.text((W / 2, 200), s["pid"], font=F("black", 96), fill=hexa("#8A96A3"), anchor="mm")
    d.text((W / 2, 262), "STILL TO BE MADE (owner)", font=F("bold", 18), fill=hexa(C["amber"]), anchor="mm")
    f, ls = fit(d, s.get("desc", ""), "lora", 30, 900, 3, 24)
    center_lines(d, ls, f, 300, hexa("#C9D1DA"))
    return im

def callout(d, c):
    kick, text, src = c.get("kicker", ""), c.get("text", ""), c.get("source", "")
    f, ls = fit(d, text, "lora_b", 40, 620, 2, 30)
    h = 28 + (30 if kick else 0) + len(ls) * f.size * 1.15 + (28 if src else 0) + 18
    x0, y1 = 64, H - 104; y0 = y1 - h
    d.rounded_rectangle([x0, y0, x0 + 680, y1], 10, fill=hexa(C["night"], 205))
    d.rectangle([x0, y0, x0 + 6, y1], fill=hexa(C["amber"]))
    y = y0 + 22
    if kick: d.text((x0 + 30, y), kick.upper(), font=F("bold", 17), fill=hexa(C["amber"])); y += 32
    for l in ls: d.text((x0 + 30, y), l, font=f, fill=hexa(C["cream"])); y += f.size * 1.15
    if src: d.text((x0 + 30, y + 6), "Source: " + src, font=F("med", 14), fill=hexa(C["muted"], 220))

# ---------------- type renderers
def r_still(s):
    im = cover(s["img"], s.get("dim", 0.0)) if s.get("img") else placeholder(s)
    d = ImageDraw.Draw(im, "RGBA")
    if s.get("img") and not str(s.get("pid", "")).startswith("R"): ai_tag(d)
    if s.get("credit"): d.text((W - 24, H - 22), s["credit"], font=F("med", 14), fill=hexa(C["muted"], 200), anchor="rs")
    if s.get("callout"): callout(d, s["callout"])
    if s.get("overlay"):
        f, ls = fit(d, s["overlay"], "lora_b", 56, 1000, 2)
        d.rectangle([0, H / 2 - 70, W, H / 2 + 70], fill=(0, 0, 0, 120)); center_lines(d, ls, f, H / 2 - f.size * 0.6 * len(ls), hexa(C["cream"]))
    if s.get("lower"):
        d.rounded_rectangle([64, H - 160, W - 64, H - 104], 10, fill=hexa(C["night"], 215))
        d.text((92, H - 132), s["lower"], font=F("semi", 24), fill=hexa(C["cream"]), anchor="lm")
        d.ellipse([W - 130, H - 150, W - 94, H - 114], fill=hexa(C["red"]))
    if s.get("endscreen"): endscreen(d, s)
    return im

def endscreen(d, s):
    # YouTube end-screen safe layout: two video slots + subscribe circle (placeholders)
    for x in (676, 676):
        pass
    d.rectangle([0, 0, W, H], fill=(2, 26, 51, 120))
    d.text((64, 84), s.get("question", ""), font=F("lora_b", 44), fill=hexa(C["cream"]))
    d.text((64, 140), s.get("question2", ""), font=F("reg", 24), fill=hexa(C["muted"]))
    for i, (x, y) in enumerate([(676, 250), (676, 470)]):
        d.rounded_rectangle([x, y, x + 540, y + 190], 10, outline=hexa(C["amber"]), width=3)
        d.text((x + 270, y + 95), ["END-SCREEN: next video", "END-SCREEN: best-for-viewer"][i], font=F("bold", 20), fill=hexa(C["amber"]), anchor="mm")
    d.ellipse([200, 360, 400, 560], outline=hexa(C["amber"]), width=3)
    d.text((300, 460), "SUBSCRIBE", font=F("bold", 20), fill=hexa(C["amber"]), anchor="mm")

def r_number(s):
    st = s.get("style", "")
    if st == "overlay":
        im = cover(s["bgimg"], 0.55); d = ImageDraw.Draw(im, "RGBA")
    else:
        im = BG.copy(); d = ImageDraw.Draw(im, "RGBA")
    if st == "equation": return eq(im, d, s)
    if st == "split": return split(im, d, s)
    if st == "checklist": return checklist(im, d, s)
    if st == "backwardR":
        f = F("black", 130); x = W / 2
        parts = ["Toys ", "R", " Us"]; tw = sum(text_w(d, p, f) for p in parts); x0 = x - tw / 2
        d.text((x0, 300), "Toys ", font=f, fill=hexa(C["cream"]), anchor="ls"); x0 += text_w(d, "Toys ", f)
        r = Image.new("RGBA", (int(text_w(d, "R", f)) + 10, 200), (0, 0, 0, 0)); ImageDraw.Draw(r).text((5, 160), "R", font=f, fill=hexa(C["amber"]), anchor="ls")
        im.alpha_composite(r.transpose(Image.FLIP_LEFT_RIGHT), (int(x0) - 5, 140)); x0 += text_w(d, "R", f)
        d.text((x0, 300), " Us", font=f, fill=hexa(C["cream"]), anchor="ls")
        d.text((W / 2, 370), s.get("sub", ""), font=F("lora", 34), fill=hexa(C["muted"]), anchor="ma")
        d.text((W / 2, 430), "type treatment only — no logo", font=F("med", 16), fill=hexa(C["muted"], 160), anchor="ma")
        return im
    if st == "stamp" or st == "sting":
        f = F("black", 120 if st == "sting" else 100)
        d.text((W / 2, H / 2 - 40), s["big"], font=f, fill=hexa(C["amber"] if st == "sting" else C["cream"]), anchor="mm")
        if st == "stamp":
            bb = d.textbbox((W / 2, H / 2 - 40), s["big"], font=f, anchor="mm"); d.rectangle([bb[0] - 30, bb[1] - 24, bb[2] + 30, bb[3] + 24], outline=hexa(C["amber"]), width=6)
        d.text((W / 2, H / 2 + 70), s.get("sub", ""), font=F("lora_b", 44), fill=hexa(C["muted"]), anchor="mm")
        return im
    if st == "endscreen":
        d.text((64, 84), s["big"], font=F("lora_b", 48), fill=hexa(C["cream"]))
        d.text((64, 146), s.get("sub", ""), font=F("lora", 30), fill=hexa(C["muted"]))
        endscreen_slots(d); return im
    big = s.get("big", "")
    if st in ("statement", "title", "overlay"):
        f, ls = fit(d, big, "lora_b", 76 if st != "title" else 92, 1060, 3, 40)
        y = H / 2 - (len(ls) * f.size * 1.12) / 2 - (30 if s.get("sub") else 0)
        y = center_lines(d, ls, f, y, hexa(C["cream"]))
        if st == "title": d.rectangle([W / 2 - 60, y + 12, W / 2 + 60, y + 16], fill=hexa(C["amber"])); y += 30
        if s.get("sub"):
            f2, l2 = fit(d, s["sub"], "lora", 38, 1000, 2, 26); center_lines(d, l2, f2, y + 18, hexa(C["muted"]))
    else:
        f, ls = fit(d, big, "black", 150, 1120, 1, 70)
        center_lines(d, ls, f, 170, hexa(C["amber"]))
        y = 170 + f.size * 1.15
        if s.get("sub"):
            f2, l2 = fit(d, s["sub"], "lora", 40, 1000, 2, 26); y = center_lines(d, l2, f2, y + 20, hexa(C["cream"]))
        if s.get("sub2"):
            f3, l3 = fit(d, s["sub2"], "reg", 26, 1000, 2, 20); center_lines(d, l3, f3, y + 16, hexa(C["muted"]))
    source(d, s.get("source", ""))
    return im

def endscreen_slots(d):
    for i, (x, y) in enumerate([(676, 250), (676, 470)]):
        d.rounded_rectangle([x, y, x + 540, y + 190], 10, outline=hexa(C["amber"]), width=3)
        d.text((x + 270, y + 95), ["END-SCREEN: next video", "END-SCREEN: best-for-viewer"][i], font=F("bold", 20), fill=hexa(C["amber"]), anchor="mm")
    d.ellipse([200, 360, 400, 560], outline=hexa(C["amber"]), width=3)
    d.text((300, 460), "SUBSCRIBE", font=F("bold", 20), fill=hexa(C["amber"]), anchor="mm")

def eq(im, d, s):
    rows = s["rows"]; y = H / 2 - len(rows) * 70 / 2 - 20
    for i, (a, b) in enumerate(rows):
        last = a.startswith("=") or (i == len(rows) - 1 and len(rows) == 2)
        if a.startswith("="): d.line([(220, y - 10), (W - 220, y - 10)], fill=hexa(C["cream"], 160), width=2)
        f = F("semi", 34); col = hexa(C["amber"] if last else C["cream"])
        d.text((220, y + 22), a, font=f, fill=col, anchor="lm")
        d.text((W - 220, y + 22), b, font=F("black", 46), fill=col, anchor="rm"); y += 76
    if s.get("footnote"): d.text((W / 2, y + 30), s["footnote"], font=F("reg", 20), fill=hexa(C["muted"]), anchor="ma")
    source(d, s.get("source", "")); return im

def split(im, d, s):
    d.line([(W / 2, 150), (W / 2, H - 150)], fill=hexa(C["muted"], 120), width=2)
    for i, t in enumerate([s.get("left", ""), s.get("right", "")]):
        if not t: continue
        f, ls = fit(d, t, "lora_b", 44, 500, 4, 28); cx = W / 4 if i == 0 else 3 * W / 4
        y = H / 2 - len(ls) * f.size * 1.15 / 2
        for l in ls: d.text((cx, y), l, font=f, fill=hexa(C["cream"] if i == 0 else C["amber"]), anchor="ma"); y += f.size * 1.15
    source(d, s.get("source", "")); return im

def checklist(im, d, s):
    y = 200
    for a, b in s["rows"]:
        fatal = b == "fatal"
        d.text((240, y), a, font=F("lora_b", 48), fill=hexa(C["cream"]), anchor="lm")
        d.text((W - 240, y), b.upper(), font=F("black", 40), fill=hexa(C["red"] if fatal else C["muted"]), anchor="rm"); y += 120
    return im

def r_doc(s):
    im = BG.copy(); d = ImageDraw.Draw(im, "RGBA")
    x0, y0, x1, y1 = 190, 90, W - 190, H - 120
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([x0 + 10, y0 + 14, x1 + 10, y1 + 14], fill=(0, 0, 0, 140))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([x0, y0, x1, y1], fill=hexa(C["paper"]))
    d.text((x0 + 48, y0 + 40), s["label"].upper(), font=F("bold", 17), fill=hexa("#6B7480"))
    d.line([(x0 + 48, y0 + 72), (x1 - 48, y0 + 72)], fill=hexa("#C9C3B4"), width=2)
    y = y0 + 110; sz = 36 if s.get("style") != "fields" else 30
    while sz > 22 and max(text_w(d, "".join(g[0] for g in ln), F("lora", sz)) for ln in s["lines"]) > (x1 - x0 - 96): sz -= 2
    f = F("lora", sz)
    for ln in s["lines"]:
        x = x0 + 48
        for seg, hl in ln:
            w = text_w(d, seg, f)
            if hl: d.rectangle([x - 2, y + 6, x + w + 2, y + f.size + 8], fill=hexa(C["amber"], 150))
            d.text((x, y), seg, font=f, fill=hexa(C["paperInk"])); x += w
        y += f.size * 1.6
    if s.get("note"): d.text((x0 + 48, y1 - 46), "⚑ " + s["note"], font=F("semi", 16), fill=hexa("#B0441F"))
    source(d, s.get("source", "")); return im

# ---------------- charts
def axis_title(d, s, t=None):
    if s.get("title") or t: d.text((96, 70), (s.get("title") or t), font=F("lora_b", 34), fill=hexa(C["cream"]))
    if s.get("unit") and s["chart"] not in ("line", "debtbar") and s.get("unit") != s.get("title"): d.text((96, 114), s["unit"], font=F("med", 18), fill=hexa(C["muted"]))

def colr(name): return hexa(C.get(name, C["cream"]))

def money(v, unit):
    if "$B" in unit: return f"${v:g}B"
    if "$M" in unit: return f"−${abs(v):g}M" if v < 0 else f"${v:g}M"
    if "%" in unit: return f"{v:g}%"
    return f"{v:,g}"

def r_chart(s):
    im = BG.copy(); d = ImageDraw.Draw(im, "RGBA"); ch = s["chart"]; unit = s.get("unit", "")
    axis_title(d, s)
    if ch == "compare":
        bars = s["bars"]; mx = max(b[1] for b in bars); y = 230
        for name, v, c in bars:
            L = 760 * v / mx
            d.text((96, y - 34), name, font=F("semi", 24), fill=hexa(C["cream"]))
            d.rectangle([96, y, 96 + L, y + 70], fill=colr(c))
            d.text((96 + L + 18, y + 35), money(v, unit), font=F("black", 44), fill=colr(c), anchor="lm"); y += 160
        if s.get("gap"):
            d.text((W - 96, 560), s["gap"], font=F("black", 40), fill=hexa(C["amberHot"]), anchor="rm")
        if s.get("label"): d.text((W - 96, 560), s["label"], font=F("black", 60), fill=hexa(C["amberHot"]), anchor="rm")
    elif ch in ("bars", "two_points"):
        pts = s.get("bars") or [[a, b, "cream"] for a, b in s["points"]]
        mx = max(abs(p[1]) for p in pts); n = len(pts); base = 560; top = 200; bw = min(140, 760 / n * 0.62)
        span = 920; x0 = 180
        neg = any(p[1] < 0 for p in pts)
        if neg: base = 330
        d.line([(x0 - 30, base), (x0 + span, base)], fill=hexa(C["muted"], 140), width=2)
        for i, p in enumerate(pts):
            name, v, c = p[0], p[1], (p[2] if len(p) > 2 else "cream")
            cx = x0 + span * (i + 0.5) / n; hgt = (base - top) * abs(v) / mx * (0.9 if not neg else 0.6)
            col = colr(c) if c != "dashed" else hexa(C["amber"], 90)
            if v >= 0: d.rectangle([cx - bw / 2, base - hgt, cx + bw / 2, base], fill=col)
            else: d.rectangle([cx - bw / 2, base, cx + bw / 2, base + hgt], fill=hexa(C["red"]))
            if c == "dashed": d.rectangle([cx - bw / 2, base - hgt, cx + bw / 2, base], outline=hexa(C["amber"]), width=3)
            vy = base - hgt - 14 if v >= 0 else base + hgt + 40
            d.text((cx, vy), (p[3] if len(p) > 3 else money(v, unit)), font=F("black", 30), fill=hexa(C["cream"]), anchor="ms")
            d.text((cx, (base + 36) if v >= 0 else base - 14), name, font=F("semi", 20), fill=hexa(C["muted"]), anchor="ms")
        if s.get("bracket"):
            a, b, t = s["bracket"]; xa = x0 + span * (a + 0.1) / n; xb = x0 + span * (b + 0.9) / n
            d.line([(xa, 172), (xb, 172)], fill=hexa(C["amberHot"]), width=3); d.line([(xa, 172), (xa, 190)], fill=hexa(C["amberHot"]), width=3); d.line([(xb, 172), (xb, 190)], fill=hexa(C["amberHot"]), width=3)
            d.text(((xa + xb) / 2, 160), t, font=F("black", 36), fill=hexa(C["amberHot"]), anchor="ms")
        if s.get("total"): d.text((W - 96, 150), s["total"], font=F("black", 40), fill=hexa(C["amberHot"]), anchor="rs")
        if s.get("label"): d.text((W - 96, 150), s["label"], font=F("black", 44), fill=hexa(C["amberHot"]), anchor="rs")
        if s.get("footnote"): d.text((W - 96, 642), s["footnote"], font=F("reg", 18), fill=hexa(C["muted"]), anchor="rs")
    elif ch == "line":
        pts = s["points"]; x0, x1, yb, yt = 220, 1060, 540, 230
        mn, mx = 500, 750; P = [(x0 + (x1 - x0) * i / (len(pts) - 1), yb - (yb - yt) * (v - mn) / (mx - mn)) for i, (_, v) in enumerate(pts)]
        d.line(P, fill=hexa(C["amber"]), width=6)
        for (lab, v), (x, y) in zip(pts, P):
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=hexa(C["amber"])); d.text((x, y - 24), f"{v}", font=F("black", 40), fill=hexa(C["cream"]), anchor="ms")
            d.text((x, yb + 40), lab, font=F("semi", 22), fill=hexa(C["muted"]), anchor="ms")
        if s.get("peak"): d.text((W - 96, 150), s["peak"], font=F("black", 36), fill=hexa(C["amberHot"]), anchor="rs")
    elif ch == "share":
        yrs = s["years"]; ser = s["series"]; x0 = 200; gw = 420; base = 560; mx = 20
        d.line([(x0 - 40, base), (x0 + gw * len(yrs) + 40, base)], fill=hexa(C["muted"], 140), width=2)
        for gi, yr in enumerate(yrs):
            gx = x0 + gw * gi + 60
            for si, (name, vals, c) in enumerate(ser):
                v = vals[gi]; hgt = 330 * v / mx; bx = gx + si * 150
                d.rectangle([bx, base - hgt, bx + 120, base], fill=colr(c))
                d.text((bx + 60, base - hgt - 14), f"{v}%", font=F("black", 30), fill=hexa(C["cream"]), anchor="ms")
            d.text((gx + 135, base + 40), yr, font=F("semi", 24), fill=hexa(C["muted"]), anchor="ms")
        lx = W - 380
        for si, (name, vals, c) in enumerate(ser):
            d.rectangle([lx, 80 + si * 40, lx + 22, 102 + si * 40], fill=colr(c)); d.text((lx + 34, 91 + si * 40), name, font=F("semi", 22), fill=hexa(C["cream"]), anchor="lm")
        if s.get("flag"): d.text((W - 96, 640), s["flag"], font=F("lora_b", 32), fill=hexa(C["amberHot"]), anchor="rs")
    elif ch == "grouped":
        gr = s["groups"]; x0 = 170; gw = 320; base = 560; mx = 500
        d.line([(x0 - 30, base), (x0 + gw * len(gr) + 10, base)], fill=hexa(C["muted"], 140), width=2)
        for gi, (lab, a, b) in enumerate(gr):
            gx = x0 + gw * gi + 40
            for si, (v, c) in enumerate([(a, "cream"), (b, "amber")]):
                hgt = 330 * v / mx; bx = gx + si * 110
                d.rectangle([bx, base - hgt, bx + 95, base], fill=colr(c)); d.text((bx + 47, base - hgt - 12), f"${v}M", font=F("bold", 24), fill=hexa(C["cream"]), anchor="ms")
            d.text((gx + 100, base + 38), lab, font=F("semi", 22), fill=hexa(C["muted"]), anchor="ms")
        lx = W - 380
        for si, (name, c) in enumerate(zip(s["names"], ["cream", "amber"])):
            d.rectangle([lx, 80 + si * 40, lx + 22, 102 + si * 40], fill=colr(c[1])); d.text((lx + 34, 91 + si * 40), name, font=F("semi", 22), fill=hexa(C["cream"]), anchor="lm")
    elif ch == "waterfall":
        st = s["steps"]; base = 560; sc = 380 / 800; x = 170; run = 0
        d.line([(140, base), (1140, base)], fill=hexa(C["muted"], 140), width=2)
        for i, (lab, v) in enumerate(st):
            if i == 0: a, b = 0, v; run = v; col = colr("cream")
            elif lab == "Left": a, b = 0, v; col = hexa(C["amberHot"])
            else: a, b = run + v, run; run += v; col = hexa(C["red"])
            d.rectangle([x, base - b * sc, x + 170, base - a * sc], fill=col)
            d.text((x + 85, base - b * sc - 14), (f"−${abs(v)}M" if v < 0 else f"${v}M"), font=F("black", 30), fill=hexa(C["cream"]), anchor="ms")
            d.text((x + 85, base + 38), lab, font=F("semi", 22), fill=hexa(C["muted"]), anchor="ms"); x += 240
        if s.get("footnote"): d.text((W - 96, 640), s["footnote"], font=F("reg", 18), fill=hexa(C["muted"]), anchor="rs")
    elif ch == "debtbar":
        x0, x1, y = 120, 1160, 330; tot, due = s["total"], s["due"]; xd = x0 + (x1 - x0) * due / tot
        d.rectangle([x0, y, x1, y + 90], fill=hexa(C["blue"], 200)); d.rectangle([x0, y, xd, y + 90], fill=hexa(C["red"]))
        d.text((96, 70), "Debt, early 2017", font=F("lora_b", 34), fill=hexa(C["cream"]))
        d.text((x0, y - 20), "≈ $4.8B in total", font=F("bold", 28), fill=hexa(C["cream"]), anchor="ls")
        d.text(((x0 + xd) / 2, y + 45), "$2.15B due FY2018–19", font=F("black", 28), fill=hexa(C["cream"]), anchor="mm")
        d.text(((xd + x1) / 2, y + 45), "later", font=F("semi", 26), fill=hexa(C["cream"]), anchor="mm")
    source(d, s.get("source", "")); return im

# ---------------- diagrams
def r_diagram(s):
    im = BG.copy(); d = ImageDraw.Draw(im, "RGBA"); g = s["diagram"]
    if g == "timeline":
        a, b = s["years"]; x0, x1, y = 140, 1140, 400
        X = lambda yr: x0 + (x1 - x0) * (yr - a) / (b - a)
        d.line([(x0, y), (x1, y)], fill=hexa(C["muted"], 200), width=4)
        myrs = [m[0] for m in s["marks"]]
        for yr in (a, b):
            if all(abs(yr - m) > 3 for m in myrs): d.text((X(yr), y + 50), str(yr), font=F("semi", 24), fill=hexa(C["muted"]), anchor="ms")
        for k, (yr, lab, c) in enumerate(s["marks"]):
            xx = X(yr); col = hexa(C["amberHot"] if c == "pulse" else (C["red"] if c == "red" else C.get(c, C["cream"])))
            d.ellipse([xx - 14, y - 14, xx + 14, y + 14], fill=col)
            if c == "pulse": d.ellipse([xx - 30, y - 30, xx + 30, y + 30], outline=col, width=3)
            ty = y - 70 - k * 75
            d.line([(xx, y - 18), (xx, ty + 10)], fill=col, width=2)
            d.text((xx, ty), lab, font=F("lora_b", 32), fill=col, anchor="ms")
            d.text((xx, y + 50), str(yr), font=F("semi", 22), fill=col, anchor="ms")
    elif g == "icons":
        n = s["n"]; cols = 26; r = 11
        for i in range(n):
            cx = 150 + (i % cols) * 38; cy = 190 + (i // cols) * 46
            d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], 4, outline=hexa(C["muted"], 150), width=2)
            d.line([(cx - r + 4, cy + r - 4), (cx + r - 4, cy - r + 4)], fill=hexa(C["red"], 200), width=2)
            if i >= 146: d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], 4, outline=hexa(C["amber"]), width=2)
        d.text((W / 2, 560), s["label"], font=F("lora_b", 34), fill=hexa(C["cream"]), anchor="ms")
    elif g == "stacks":
        st = s["stage"]
        d.text((W / 2, 110), "Leveraged buyout", font=F("lora_b", 40), fill=hexa(C["cream"]), anchor="ms")
        bx = 240; d.rectangle([bx, 380, bx + 220, 480], fill=hexa(C["blue"])); d.text((bx + 110, 430), "Buyers’ own money", font=F("bold", 20), fill=hexa(C["cream"]), anchor="mm")
        d.rectangle([bx, 180, bx + 220, 380], fill=hexa(C["red"], 220)); d.text((bx + 110, 280), "Borrowed", font=F("bold", 24), fill=hexa(C["cream"]), anchor="mm")
        cx = 820; d.rounded_rectangle([cx, 260, cx + 260, 480], 12, outline=hexa(C["cream"]), width=4); d.text((cx + 130, 510), "The company", font=F("bold", 24), fill=hexa(C["cream"]), anchor="ma")
        if st >= 2:
            d.rectangle([cx + 20, 140, cx + 240, 260], fill=hexa(C["red"], 220)); d.text((cx + 130, 200), "The debt sits here", font=F("bold", 22), fill=hexa(C["cream"]), anchor="mm")
            d.line([(bx + 230, 280), (cx - 10, 200)], fill=hexa(C["amberHot"]), width=4); d.polygon([(cx - 10, 200), (cx - 34, 190), (cx - 28, 214)], fill=hexa(C["amberHot"]))
        else:
            d.line([(bx + 230, 430), (cx - 10, 370)], fill=hexa(C["muted"]), width=3)
    elif g == "stamp":
        d.text((W / 2, 250), "IPO filing · Form S-1 · 2010", font=F("lora_b", 36), fill=hexa(C["muted"]), anchor="ms")
        stamp = Image.new("RGBA", (700, 220), (0, 0, 0, 0)); sd = ImageDraw.Draw(stamp)
        sd.rectangle([10, 10, 690, 210], outline=hexa(C["red"]), width=10); sd.text((350, 115), s["text"], font=F("black", 88), fill=hexa(C["red"]), anchor="mm")
        stamp = stamp.rotate(-7, expand=True, resample=Image.BICUBIC); im.alpha_composite(stamp, (int(W / 2 - stamp.width / 2), 280)); d = ImageDraw.Draw(im, "RGBA")
        d.text((W / 2, 600), s.get("sub", ""), font=F("semi", 26), fill=hexa(C["cream"]), anchor="ms")
    elif g == "map":
        d.text((96, 80), "1,691 stores · early 2017", font=F("lora_b", 36), fill=hexa(C["cream"]))
        tot = s["us"] + s["abroad"]; x0, x1 = 96, W - 96; xm = x0 + (x1 - x0) * s["us"] / tot
        d.rectangle([x0, 260, xm - 4, 380], fill=hexa(C["amber"])); d.rectangle([xm + 4, 260, x1, 380], fill=hexa(C["blue"]))
        d.text(((x0 + xm) / 2, 320), f"{s['us']} in the U.S.", font=F("black", 36), fill=hexa(C["night"]), anchor="mm")
        d.text(((xm + x1) / 2, 320), f"{s['abroad']} abroad", font=F("black", 36), fill=hexa(C["cream"]), anchor="mm")
        d.text((W / 2, 470), f"+ {s['licensed']} more under license", font=F("lora", 34), fill=hexa(C["muted"]), anchor="ms")
        d.text((W / 2, 520), "(final: world map with dots)", font=F("med", 16), fill=hexa(C["muted"], 160), anchor="ms")
    elif g == "counter":
        d.text((W / 2, 330), "735 → 0", font=F("black", 170), fill=hexa(C["amber"]), anchor="mm")
        d.text((W / 2, 470), s["label"], font=F("lora_b", 36), fill=hexa(C["cream"]), anchor="ms")
    elif g == "owners":
        d.text((W / 2, 140), "The buyers", font=F("lora_b", 40), fill=hexa(C["cream"]), anchor="ms")
        for i, nme in enumerate(s["names"]):
            x = 120 + i * 360; d.rounded_rectangle([x, 260, x + 320, 420], 12, outline=hexa(C["amber"]), width=3)
            d.text((x + 160, 340), nme, font=F("bold", 30), fill=hexa(C["cream"]), anchor="mm")
        d.text((W / 2, 500), "names as text only — no logos", font=F("med", 16), fill=hexa(C["muted"], 160), anchor="ms")
    elif g == "bait":
        boxes = [("Toys, cheap", C["amber"]), ("Families come in", C["cream"]), ("They buy everything else", C["blue"])]
        for i, (t, c) in enumerate(boxes):
            x = 90 + i * 380; d.rounded_rectangle([x, 290, x + 320, 410], 12, fill=hexa(c, 230)); d.text((x + 160, 350), t, font=F("bold", 26), fill=hexa(C["night"]), anchor="mm")
            if i < 2: d.polygon([(x + 335, 335), (x + 365, 350), (x + 335, 365)], fill=hexa(C["cream"]))
        d.text((W / 2, 200), s["text"], font=F("lora_b", 40), fill=hexa(C["cream"]), anchor="ms")
    source(d, s.get("source", "")); return im

def slate(im, s, title):
    d = ImageDraw.Draw(im, "RGBA")
    t = f"{s['id']}  ·  {s['type']}  ·  {s['scene']} {SCENES[s['scene']].upper()}"
    f = F("bold", 15); w = text_w(d, t, f)
    d.rounded_rectangle([12, 10, 12 + w + 20, 36], 6, fill=(0, 0, 0, 170)); d.text((22, 23), t, font=f, fill=hexa("#FFFFFF"), anchor="lm")
    tt = "ANIMATIC v1 · not final picture"; w2 = text_w(d, tt, F("semi", 13))
    d.rounded_rectangle([W - 12 - w2 - 20, 10, W - 12, 34], 6, fill=(0, 0, 0, 170)); d.text((W - 22, 22), tt, font=F("semi", 13), fill=hexa(C["amberHot"]), anchor="rm")
    cue = f"cue: “{s['cue']}…”  {s['dur']:.1f}s"
    d.rounded_rectangle([12, H - 38, 12 + text_w(d, cue, F("semi", 14)) + 20, H - 12], 6, fill=(0, 0, 0, 170))
    d.text((22, H - 25), cue, font=F("semi", 14), fill=hexa("#FFFFFF"), anchor="lm")
    return im

R = {"S": r_still, "N": r_number, "D": r_doc, "C": r_chart, "M": r_diagram}

def main(only=None):
    global BG
    BG = backdrop()
    tl = json.load(open(os.path.join(HERE, "timeline.json")))
    for s in tl["shots"]:
        if only and s["id"] not in only: continue
        if s.get("img"): s["img"] = os.path.join(EP, s["img"])
        if s.get("bgimg"): s["bgimg"] = os.path.join(EP, s["bgimg"])
        im = R[s["type"]](s)
        im = slate(im.convert("RGBA"), s, "")
        im.convert("RGB").save(os.path.join(OUT, f"{s['id']}.png"))
    print("boards:", len(os.listdir(OUT)))

if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
