#!/usr/bin/env python3
"""news-image-20261206: one-page newspaper front page summing up
Sunday 6 December 2026 world news. Drawn with PIL only, stdlib + Pillow.
Deterministic: no network, no clock, no randomness. Writes entry.png."""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (176, 30, 36)
BLUE = (29, 78, 137)
NAVY = (23, 42, 69)
GREY = (90, 86, 78)
LIGHT = (233, 226, 210)
GOLD = (198, 148, 44)

FD = "/usr/share/fonts/truetype/dejavu"
FL = "/usr/share/fonts/truetype/liberation"


def font(path, size):
    return ImageFont.truetype(path, size)


SERIF_B = f"{FD}/DejaVuSerif-Bold.ttf"
SERIF = f"{FD}/DejaVuSerif.ttf"
SANS_B = f"{FD}/DejaVuSans-Bold.ttf"
SANS = f"{FD}/DejaVuSans.ttf"


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, cx, y, text, fnt, fill=INK):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def rule(draw, x0, y, x1, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def source_tag(draw, x, y, text, fill=RED):
    f = font(SANS_B, 15)
    draw.text((x, y), text, font=f, fill=fill)


# ---------------------------------------------------------------- icons
def icon_flag_halfstaff(d, x, y, w, h):
    """US flag at half-staff over a dark dusk panel, with a row of rifles."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    # dusk band
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(16, 28, 48))
    # sun glow
    d.ellipse([x + w - 78, y + 18, x + w - 18, y + 78], fill=(214, 132, 60))
    # flag pole
    px = x + 52
    d.rectangle([px, y + 14, px + 5, y + h - 40], fill=(220, 220, 210))
    d.ellipse([px - 3, y + 8, px + 8, y + 19], fill=GOLD)
    # flag at half staff: stripes + canton
    fx, fy, fw, fh = px + 7, y + 34, 150, 78
    for i in range(7):
        col = RED if i % 2 == 0 else (240, 238, 230)
        d.rectangle([fx, fy + i * (fh // 7), fx + fw, fy + (i + 1) * (fh // 7)], fill=col)
    d.rectangle([fx, fy, fx + 62, fy + fh * 4 // 7], fill=(28, 48, 96))
    for r in range(3):
        for c in range(5):
            d.ellipse([fx + 7 + c * 11, fy + 6 + r * 11, fx + 12 + c * 11, fy + 11 + r * 11],
                      fill=(240, 238, 230))
    # clock showing 1:17
    cx, cy, cr = x + w - 62, y + h - 62, 34
    d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(240, 238, 230), outline=INK, width=3)
    d.line([(cx, cy), (cx + 12, cy - 16)], fill=INK, width=3)
    d.line([(cx, cy), (cx + 4, cy + 14)], fill=INK, width=3)
    f = font(SANS_B, 15)
    d.text((cx - 15, cy + cr + 4), "1:17 PM", font=f, fill=(240, 238, 230))
    # row of rifles leaning at rest
    base = y + h - 40
    for i in range(7):
        rx = x + 30 + i * 20
        d.line([(rx, base - 42), (rx + 10, base)], fill=(200, 200, 190), width=4)
        d.line([(rx - 2, base - 30), (rx + 12, base - 28)], fill=(200, 200, 190), width=3)
        d.ellipse([rx - 3, base - 46, rx + 3, base - 40], fill=(200, 200, 190))


def icon_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 186))
    # mountains
    d.polygon([(x, y + h), (x + 70, y + 18), (x + 150, y + h)], fill=(122, 102, 78))
    d.polygon([(x + 110, y + h), (x + 190, y + 30), (x + 280, y + h)], fill=(96, 80, 60))
    d.polygon([(x + 58, y + 30), (x + 70, y + 18), (x + 82, y + 30)], fill=(245, 242, 235))
    # mine headframe
    hx = x + w // 2
    d.line([(hx - 26, y + h - 8), (hx - 10, y + 22)], fill=INK, width=5)
    d.line([(hx + 26, y + h - 8), (hx + 10, y + 22)], fill=INK, width=5)
    d.line([(hx - 10, y + 22), (hx + 10, y + 22)], fill=INK, width=5)
    d.line([(hx - 20, y + 56), (hx + 20, y + 56)], fill=INK, width=4)
    d.line([(hx, y + 22), (hx, y + 40)], fill=INK, width=4)
    d.rectangle([hx - 7, y + 40, hx + 7, y + 58], fill=RED)
    # fence
    for i in range(6):
        fx = x + 14 + i * 46
        d.line([(fx, y + h - 26), (fx, y + h - 8)], fill=INK, width=2)
    d.line([(x + 8, y + h - 20), (x + w - 8, y + h - 20)], fill=INK, width=2)


def icon_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 44, 66))
    # stars
    for sx, sy in [(28, 18), (90, 30), (150, 14), (210, 26), (262, 16), (120, 44)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(240, 238, 230))
    # missile streaks
    d.line([(x + 40, y + 20), (x + 120, y + 66)], fill=(255, 190, 80), width=4)
    d.line([(x + 180, y + 12), (x + 250, y + 58)], fill=(255, 190, 80), width=4)
    d.ellipse([x + 116, y + 62, x + 126, y + 72], fill=(255, 220, 120))
    d.ellipse([x + 246, y + 54, x + 256, y + 64], fill=(255, 220, 120))
    # skyline
    base = y + h
    for bx, bw, bh in [(8, 34, 44), (48, 26, 62), (80, 40, 38), (126, 30, 70),
                       (162, 36, 48), (204, 28, 58), (238, 44, 40), (288, 22, 52)]:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(12, 20, 32))
        for wy in range(base - bh + 8, base - 6, 12):
            d.rectangle([x + bx + 6, wy, x + bx + 12, wy + 6], fill=(255, 210, 110))
    # explosion glow
    d.ellipse([x + 250, base - 30, x + 296, base + 6], fill=(255, 140, 40))
    d.ellipse([x + 262, base - 18, x + 284, base + 2], fill=(255, 210, 110))


def icon_marble(d, x, y, w, h):
    """Gambia's marble voting: a ballot drum with marbles, under the flag."""
    d.rectangle([x, y, x + w, y + h], fill=(236, 228, 208))
    # Gambia stripes: red, blue, green (scaled to the strip height)
    d.rectangle([x, y, x + w, y + 8], fill=(206, 17, 38))
    d.rectangle([x, y + 8, x + w, y + 11], fill=(255, 255, 255))
    d.rectangle([x, y + 11, x + w, y + 18], fill=(12, 93, 169))
    d.rectangle([x, y + 18, x + w, y + 21], fill=(255, 255, 255))
    d.rectangle([x, y + 21, x + w, y + 30], fill=(58, 119, 40))
    # ballot drum (cylinder), left of centre
    cx = x + w // 2 - 52
    d.rectangle([cx - 36, y + 42, cx + 36, y + 64], fill=(196, 164, 108), outline=INK, width=2)
    d.ellipse([cx - 36, y + 34, cx + 36, y + 50], fill=(222, 196, 140), outline=INK, width=2)
    d.ellipse([cx - 36, y + 56, cx + 36, y + 72], fill=(196, 164, 108))
    d.arc([cx - 36, y + 56, cx + 36, y + 72], 0, 180, fill=INK, width=2)
    # metal bands
    d.line([(cx - 36, y + 52), (cx + 36, y + 52)], fill=(96, 84, 60), width=2)
    d.line([(cx - 36, y + 60), (cx + 36, y + 60)], fill=(96, 84, 60), width=2)
    # slot on the drum top + one marble about to drop in
    d.rectangle([cx - 10, y + 40, cx + 10, y + 44], fill=INK)
    d.ellipse([cx - 5, y + 33, cx + 5, y + 43], fill=(206, 17, 38), outline=INK, width=1)
    # pile of marbles waiting beside the drum
    for mx, my, col in [(cx + 62, y + 60, (58, 119, 40)),
                        (cx + 76, y + 60, (12, 93, 169)),
                        (cx + 69, y + 48, (206, 17, 38))]:
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=col, outline=INK, width=1)
        d.ellipse([mx - 3, my - 4, mx, my - 1], fill=(255, 255, 255))


def icon_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 244, 226))
    # crashing chart
    pts = [(x + 16, y + 26), (x + 48, y + 40), (x + 80, y + 34), (x + 110, y + 66),
           (x + 128, y + 96), (x + 142, y + 122)]
    d.line(pts, fill=RED, width=5, joint="curve")
    # arrow head
    d.polygon([(x + 142, y + 122), (x + 126, y + 116), (x + 136, y + 134)], fill=RED)
    # grid
    for gy in (y + 30, y + 60, y + 90):
        d.line([(x + 10, gy), (x + w - 10, gy)], fill=(214, 206, 190), width=1)
    # coin
    cx, cy, cr = x + w - 52, y + 52, 34
    d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=GOLD, outline=(146, 104, 28), width=3)
    d.ellipse([cx - cr + 6, cy - cr + 6, cx + cr - 6, cy + cr - 6], outline=(146, 104, 28), width=2)
    f = font(SANS_B, 40)
    d.text((cx - 13, cy - 26), "B", font=f, fill=(255, 255, 255))


def icon_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 52, 78))
    # stars
    for sx, sy in [(20, 16), (70, 26), (110, 14), (130, 24)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(240, 238, 230))
    # "INTERCEPTED" label, top left
    d.text((x + 8, y + 5), "INTERCEPTED", font=font(SANS_B, 11), fill=(255, 210, 110))
    # Al Faisaliah tower silhouette
    tx = x + w // 2
    d.polygon([(tx - 34, y + h), (tx - 16, y + 26), (tx + 16, y + 26), (tx + 34, y + h)],
              fill=(14, 22, 38))
    d.ellipse([tx - 12, y + 30, tx + 12, y + 52], outline=(255, 210, 110), width=3)
    for wy in range(y + 66, y + h - 6, 14):
        d.rectangle([tx - 24, wy, tx - 14, wy + 6], fill=(255, 210, 110))
        d.rectangle([tx + 14, wy, tx + 24, wy + 6], fill=(255, 210, 110))
    # incoming missile, nose-first toward the tower, with smoke trail.
    # Direction unit u (down-right), perpendicular p; nose N, tail T.
    ux, uy = 0.878, 0.479
    px, py = -uy, ux
    nx, ny = x + 108, y + 82         # nose tip (interception point)
    tx_, ty_ = x + 48, y + 48         # tail end
    bx_, by_ = nx - 16 * ux, ny - 16 * uy   # cone base centre
    hw = 5
    # smoke puffs trailing behind the tail (kept inside the icon)
    for k, r in enumerate((7, 6, 5)):
        sx, sy = tx_ - (k + 1) * 11 * ux, ty_ - (k + 1) * 11 * uy
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(198, 196, 188))
    # body
    d.polygon([(bx_ + hw * px, by_ + hw * py), (tx_ + hw * px, ty_ + hw * py),
               (tx_ - hw * px, ty_ - hw * py), (bx_ - hw * px, by_ - hw * py)],
              fill=(210, 214, 218), outline=(70, 70, 70))
    # tail fins
    d.polygon([(tx_, ty_), (tx_ - 11 * ux + 12 * py, ty_ - 11 * uy + 12 * px),
               (tx_ - 3 * ux + 12 * py, ty_ - 3 * uy + 12 * px)], fill=(180, 184, 190))
    d.polygon([(tx_, ty_), (tx_ - 11 * ux - 12 * py, ty_ - 11 * uy - 12 * px),
               (tx_ - 3 * ux - 12 * py, ty_ - 3 * uy - 12 * px)], fill=(180, 184, 190))
    # nose cone
    d.polygon([(nx, ny), (bx_ + hw * px, by_ + hw * py), (bx_ - hw * px, by_ - hw * py)],
              fill=(235, 235, 228), outline=(70, 70, 70))
    # small interception burst at the nose
    for dx, dy in [(0, -9), (7, -6), (9, 0), (7, 6), (0, 9), (-7, 6), (-9, 0), (-7, -6)]:
        d.line([(nx, ny), (nx + dx, ny + dy)], fill=(255, 190, 80), width=2)
    d.ellipse([nx - 7, ny - 7, nx + 7, ny + 7], fill=(255, 140, 40))
    d.ellipse([nx - 4, ny - 4, nx + 4, ny + 4], fill=(255, 240, 160))


def card_frame(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    d.rectangle([x, y, x + w, y + h], fill=None)


def card(d, x, y, w, h, icon, kicker, headline, body, source):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=INK, width=2)
    ih = 72
    icon(d, x + 1, y + 1, w - 2, ih)
    d.line([(x, y + ih + 1), (x + w, y + ih + 1)], fill=INK, width=2)
    tx = x + 13
    ty = y + ih + 9
    kf = font(SANS_B, 15)
    d.text((tx, ty), kicker, font=kf, fill=RED)
    ty += 19
    hf = font(SERIF_B, 28)
    lines = wrap(d, headline, hf, w - 26)
    for ln in lines[:2]:
        d.text((tx, ty), ln, font=hf, fill=INK)
        ty += 32
    bf = font(SANS, 17)
    blines = wrap(d, body, bf, w - 26)
    for ln in blines[:3]:
        d.text((tx, ty), ln, font=bf, fill=(40, 40, 40))
        ty += 21
    source_tag(d, tx, ty + 2, source)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    X1 = W - M

    # ---------------- masthead ----------------
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 66)
    draw_center(d, W // 2, 18, title, tf)
    rule(d, M, 96, X1, 3)
    rule(d, M, 102, X1, 1)
    date = "SUNDAY, 6 DECEMBER 2026"
    df = font(SANS_B, 30)
    draw_center(d, W // 2, 110, date, df, fill=RED)
    sub = "THE DAY'S WORLD NEWS  •  IN ONE IMAGE"
    sf = font(SANS_B, 17)
    draw_center(d, W // 2, 148, sub, sf, fill=GREY)

    # ---------------- lead story ----------------
    lx, ly, lw, lh = M, 176, W - 2 * M, 252
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=(255, 255, 255), outline=INK, width=2)
    # illustration right
    ix, iw = lx + lw - 372, 372
    icon_flag_halfstaff(d, ix, ly + 1, iw - 1, lh - 2)
    d.line([(ix, ly), (ix, ly + lh)], fill=INK, width=2)
    tx = lx + 16
    ty = ly + 12
    kf = font(SANS_B, 18)
    d.text((tx, ty), "LEAD  •  UNITED STATES", font=kf, fill=RED)
    ty += 26
    hf = font(SERIF_B, 50)
    for ln in ["FIRING SQUAD", "AT FORT HOOD"]:
        d.text((tx, ty), ln, font=hf, fill=INK)
        ty += 54
    bf = font(SANS, 20)
    body = ("Nidal Hasan, who killed 13 at the base in 2009, was executed "
            "Saturday — the first U.S. military firing squad since WWII. "
            "He was pronounced dead at 1:17 p.m.")
    for ln in wrap(d, body, bf, 560):
        d.text((tx, ty), ln, font=bf, fill=(40, 40, 40))
        ty += 26
    source_tag(d, tx, ly + lh - 28, "AP  •  CONFIRMED  •  6 DEC 2026")

    # ---------------- row 2: three cards ----------------
    y2, h2 = 442, 248
    cw = (W - 2 * M - 2 * 14) // 3
    card(d, M, y2, cw, h2, icon_mine, "PAKISTAN",
         "8 KILLED IN MINE SIEGE",
         "Gunmen storm Barrick's Reko Diq camp. 8 dead, 3 of them foreigners; all 7 attackers killed.",
         "AP  •  6 DEC 2026")
    card(d, M + cw + 14, y2, cw, h2, icon_kyiv, "UKRAINE",
         "UKRAINE HIT: 12 KILLED",
         "Missiles hit Kyiv and the Kaniv dam overnight. 12 killed across Ukraine; 25 cruise missiles down.",
         "REUTERS  •  6 DEC 2026")
    card(d, M + 2 * (cw + 14), y2, cw, h2, icon_marble, "THE GAMBIA",
         "GAMBIA COUNTS THE VOTES",
         "Barrow seeks a third term as votes are tallied. Result due Sunday night.",
         "REUTERS  •  6 DEC 2026")

    # ---------------- row 3: two wide cards ----------------
    y3, h3 = 704, 192
    w3 = (W - 2 * M - 14) // 2
    # bitcoin
    bx, by = M, y3
    d.rectangle([bx, by, bx + w3, by + h3], fill=(255, 255, 255), outline=INK, width=2)
    icon_bitcoin(d, bx + 1, by + 1, 150, h3 - 2)
    d.line([(bx + 151, by), (bx + 151, by + h3)], fill=INK, width=2)
    tx = bx + 166
    ty = by + 12
    d.text((tx, ty), "MARKETS", font=font(SANS_B, 15), fill=RED)
    ty += 19
    hf = font(SERIF_B, 29)
    for ln in wrap(d, "BITCOIN UNDER $41,000", hf, w3 - 180)[:2]:
        d.text((tx, ty), ln, font=hf, fill=INK)
        ty += 33
    bf = font(SANS, 17)
    for ln in wrap(d, "Fell to $40,907 Saturday — lowest since Jan 2024. Half its value in a month; near $43,200 Sunday.", bf, w3 - 180)[:3]:
        d.text((tx, ty), ln, font=bf, fill=(40, 40, 40))
        ty += 21
    source_tag(d, tx, ty + 2, "CNBC  •  6 DEC 2026")
    # saudi / houthi
    bx = M + w3 + 14
    d.rectangle([bx, by, bx + w3, by + h3], fill=(255, 255, 255), outline=INK, width=2)
    icon_riyadh(d, bx + 1, by + 1, 150, h3 - 2)
    d.line([(bx + 151, by), (bx + 151, by + h3)], fill=INK, width=2)
    tx = bx + 166
    ty = by + 12
    d.text((tx, ty), "MIDDLE EAST", font=font(SANS_B, 15), fill=RED)
    ty += 19
    for ln in wrap(d, "MISSILE AT RIYADH", hf, w3 - 180)[:2]:
        d.text((tx, ty), ln, font=hf, fill=INK)
        ty += 33
    for ln in wrap(d, "Coalition stops a Houthi missile at Riyadh and hits back. Houthis threaten Aramco HQ.", bf, w3 - 180)[:3]:
        d.text((tx, ty), ln, font=bf, fill=(40, 40, 40))
        ty += 21
    source_tag(d, tx, ty + 2, "REUTERS  •  6 DEC 2026")

    # ---------------- briefs strip ----------------
    by = 906
    d.rectangle([M, by, X1, by + 78], fill=NAVY, outline=INK, width=2)
    lf = font(SANS_B, 17)
    d.text((M + 12, by + 8), "ALSO TODAY", font=lf, fill=(255, 210, 110))
    bf = font(SANS, 16)
    briefs = [
        "MI6: 600,000+ Russian troops killed — AP",
        "103,000 Gaza tents flooded in storms — GAZA HERALD",
        "US admiral: China's space test 'brazen' — REUTERS",
        "SPORT: Chelsea 3–0 Liverpool",
    ]
    yy = by + 32
    for i, b in enumerate(briefs):
        col_x = M + 12 if i % 2 == 0 else M + 500
        if i == 2:
            yy = by + 56
        d.text((col_x, yy), "•  " + b, font=bf, fill=(240, 238, 230))

    # ---------------- footer ----------------
    ff = font(SANS, 14)
    draw_center(d, W // 2, 994,
                "Sources: AP, Reuters, CNBC, Gaza Herald  •  Events of 6 December 2026, in any time zone  •  Drawn by code",
                ff, fill=GREY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()
