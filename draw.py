#!/usr/bin/env python3
"""Draw THE WORLD TODAY - Friday 4 December 2026 (1024x1024 PNG).

Build-time only. Fresh drawing for the news-image-20261204 bounty:
40 sourced stories, 8 sections, 5 continents, drawn with Pillow.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

BG = (247, 241, 227)      # newsprint cream
INK = (22, 19, 14)        # near-black ink
RED = (158, 27, 27)       # headline red
BLUE = (31, 58, 95)       # deep blue
MUTED = (107, 98, 82)     # grey-brown
PANEL = (236, 227, 205)   # light panel
RULE = (60, 52, 40)       # rule lines

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap_plain(text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_story(d, x, y, width, lead, text, f_body, f_bold, lh=14, max_lines=2):
    """Draw one story: bold lead-in + regular text, wrapped, max 2 lines."""
    tokens = [(w, f_bold) for w in (lead + " ").split(" ") if w]
    tokens += [(w, f_body) for w in text.split()]
    lines, cur, cur_w = [], [], 0.0
    space_w = f_body.getlength(" ")
    for word, fnt in tokens:
        ww = fnt.getlength(word)
        add = ww if not cur else ww + space_w
        if cur_w + add <= width or not cur:
            cur.append((word, fnt))
            cur_w += add
        else:
            lines.append(cur)
            cur, cur_w = [(word, fnt)], ww
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        # trim last line until an ellipsis fits
        while lines[-1]:
            joined = " ".join(w for w, _ in lines[-1])
            if lines[-1][-1][1].getlength(joined + " ...") <= width:
                break
            lines[-1].pop()
        lines[-1].append(("...", f_body))
    yy = y
    for line in lines:
        xx = x
        for i, (word, fnt) in enumerate(line):
            d.text((xx, yy), word, font=fnt, fill=INK)
            xx += fnt.getlength(word) + (space_w if i < len(line) - 1 else 0)
        yy += lh
    return yy


def draw_section(d, x, y, width, title, stories):
    """Section header + stacked stories. Returns y after the section."""
    f_head = SANS_B(13)
    f_body = SANS(12)
    f_bold = SANS_B(12)
    d.rectangle([x, y + 3, x + 10, y + 16], fill=RED)
    d.text((x + 16, y), title, font=f_head, fill=INK)
    d.line([(x, y + 22), (x + width, y + 22)], fill=RULE, width=1)
    yy = y + 29
    for lead, text in stories:
        yy = draw_story(d, x, yy, width, lead, text, f_body, f_bold)
        yy += 2
    return yy


def draw_kyiv_scene(d, x, y, w, h):
    """Stylised dusk skyline of Kyiv: damaged tower, smoke, fire glow."""
    # dusk sky gradient
    top = (43, 58, 85)
    bot = (232, 163, 76)
    for i in range(h):
        t = i / max(h - 1, 1)
        col = tuple(int(top[c] + (bot[c] - top[c]) * t) for c in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=col)
    # low sun
    cx, cy, r = x + w - 70, y + h - 78, 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(246, 214, 140))
    # far skyline
    d.rectangle([x, y + h - 52, x + 70, y + h], fill=(52, 60, 78))
    d.rectangle([x + 78, y + h - 66, x + 130, y + h], fill=(46, 54, 72))
    # main tower block (left)
    d.rectangle([x + 140, y + h - 108, x + 215, y + h], fill=(28, 36, 51))
    # damaged tower with jagged top (centre-right)
    bx0, bx1 = x + 225, x + 300
    d.polygon([(bx0, y + h), (bx0, y + h - 92), (bx0 + 18, y + h - 104),
               (bx0 + 34, y + h - 88), (bx0 + 52, y + h - 100),
               (bx0 + 75, y + h - 90), (bx1, y + h - 96), (bx1, y + h)],
              fill=(22, 29, 42))
    # lit windows on the main tower
    for wy in range(y + h - 96, y + h - 8, 14):
        for wx in (x + 152, x + 172, x + 192):
            d.rectangle([wx, wy, wx + 7, wy + 8], fill=(246, 200, 90))
    # fire glow at the base of the damaged tower
    d.polygon([(bx0 + 8, y + h), (bx0 + 30, y + h - 34),
               (bx0 + 46, y + h - 12), (bx0 + 62, y + h - 30),
               (bx1 - 6, y + h)], fill=(224, 110, 30))
    d.polygon([(bx0 + 20, y + h), (bx0 + 34, y + h - 18),
               (bx0 + 48, y + h)], fill=(250, 196, 60))
    # smoke plumes rising from the damaged tower
    smoke = [(bx0 + 30, y + h - 100, 22), (bx0 + 12, y + h - 122, 26),
             (bx0 + 44, y + h - 142, 30), (bx0 + 22, y + h - 160, 24)]
    for sx, sy, sr in smoke:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 118, 112))
        d.ellipse([sx - sr + 8, sy - sr + 6, sx + sr - 4, sy + sr - 8],
                  fill=(150, 147, 140))
    # ground line
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(20, 24, 34))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    MX = 28                      # side margin
    CW = W - 2 * MX              # content width

    # ---- masthead ----
    d.line([(MX, 16), (W - MX, 16)], fill=INK, width=2)
    d.line([(MX, 21), (W - MX, 21)], fill=INK, width=1)
    title = "THE WORLD TODAY"
    f_title = SERIF_B(64)
    tw = f_title.getlength(title)
    d.text(((W - tw) / 2, 30), title, font=f_title, fill=INK)
    dateline = "FRIDAY 4 DECEMBER 2026"
    f_date = SANS_B(20)
    f_sub = SANS(16)
    sub = "  •  38 STORIES  •  8 SECTIONS  •  5 CONTINENTS"
    dw = f_date.getlength(dateline) + f_sub.getlength(sub)
    x0 = (W - dw) / 2
    d.text((x0, 104), dateline, font=f_date, fill=RED)
    d.text((x0 + f_date.getlength(dateline), 105), sub, font=f_sub, fill=INK)
    d.line([(MX, 132), (W - MX, 132)], fill=INK, width=2)

    # ---- lead story ----
    lx, lw = MX, 592
    d.text((lx, 146), "LEAD  —  UKRAINE", font=SANS_B(14), fill=RED)
    headline = "KYIV HIT FOR A THIRD DAY"
    f_head = SERIF_B(34)
    for i, line in enumerate(wrap_plain(headline, f_head, lw)):
        d.text((lx, 168 + i * 40), line, font=f_head, fill=INK)
    dek = ("A Russian missile strikes a shopping centre in the Obolon "
           "district, killing four \u2014 the third straight day of "
           "daytime attacks on the capital.")
    f_dek = SERIF(17)
    for i, line in enumerate(wrap_plain(dek, f_dek, lw)):
        d.text((lx, 252 + i * 22), line, font=f_dek, fill=INK)
    extra = ("Tuesday's strike killed six and damaged the British "
             "ambassador's residence; air alerts now sound daily.")
    f_extra = SERIF(14)
    for i, line in enumerate(wrap_plain(extra, f_extra, lw)):
        d.text((lx, 322 + i * 19), line, font=f_extra, fill=MUTED)

    # lead illustration (right)
    ix, iy, iw, ih = 640, 146, 356, 196
    draw_kyiv_scene(d, ix, iy, iw, ih)
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=INK, width=1)
    d.text((ix, iy + ih + 6),
           "Smoke over Obolon, Kyiv, after Thursday's missile strike.",
           font=SANS(11), fill=MUTED)

    # ---- secondary row ----
    sy = 380
    boxes = [
        (MX, "STRAIT OF HORMUZ",
         "Iran says more tankers hit mines",
         "Tehran claims new strikes in the strait as the US blockade "
         "holds; oil climbs about 5% as shipping fears grow."),
        (MX + 488, "WASHINGTON  \u2014  DUE TODAY",
         "US jobs report: payrolls seen at +90,000",
         "Unemployment forecast steady at 4.1%; the Fed decides on "
         "rates on 9 December."),
    ]
    for bx, kick, head, body in boxes:
        d.rectangle([bx, sy, bx + 480, sy + 92], fill=PANEL, outline=RULE, width=1)
        d.text((bx + 12, sy + 8), kick, font=SANS_B(12), fill=RED)
        d.text((bx + 12, sy + 28), head, font=SANS_B(17), fill=INK)
        for i, line in enumerate(wrap_plain(body, SANS(12), 456)[:2]):
            d.text((bx + 12, sy + 54 + i * 16), line, font=SANS(12), fill=MUTED)

    # ---- region grid ----
    gy = 480
    cols = [
        (MX, [
            ("EUROPE", [
                ("ITALY \u2014", "24-hour general strike grounds flights; ~70,000 travellers hit."),
                ("NATO \u2014", "Rubio warns Ukraine war could spread beyond its borders."),
                ("POLAND \u2014", "Allies urged to shoot down Russian missiles over Ukraine."),
                ("KYIV \u2014", "UK ambassador's residence damaged in Tuesday's strike."),
            ]),
            ("MIDDLE EAST", [
                ("HORMUZ \u2014", "US destroys Iranian mine-laying sea drone in the strait."),
                ("YEMEN \u2014", "Houthis claim strikes on Jeddah port and Saudi gas plants."),
                ("RIYADH \u2014", "Saudi-led coalition hits Houthis after Ras Isa warning."),
                ("GAZA \u2014", "Up to 500 troops for stabilisation force within 60 days."),
                ("ISRAEL \u2014", "Eisenkot back on track to form a government by 6 Dec."),
            ]),
            ("AFRICA", [
                ("CONGO \u2014", "Rebels seize Luvungi, push toward Uvira; residents flee."),
                ("ETHIOPIA \u2014", "Parliament approves shift to a presidential system."),
                ("EGYPT \u2014", "Military academy deepens its reach into civilian life."),
                ("GAZA FORCE \u2014", "Moroccan and Ugandan troops expected to deploy."),
            ]),
        ]),
        (MX + 328, [
            ("ASIA-PACIFIC", [
                ("CHINA \u2014", "Kim ends first state visit after tea with Xi in Beijing."),
                ("TIANJIN \u2014", "Kim tours port city, takes night cruise before leaving."),
                ("INDIA \u2014", "Upper house approves bill to expand parliament."),
                ("BEIJING \u2014", "Kim-Xi readout omits denuclearisation."),
                ("SEOUL \u2014", "Stabilisation fund used first time in 18 years."),
            ]),
            ("AMERICAS", [
                ("EPSTEIN FILES \u2014", "Senate votes unanimously; bill sent to Trump."),
                ("SCOTUS \u2014", "Court weighs state bans on AR-15-style rifles."),
                ("JOBS \u2014", "Claims fall to lowest since 1969, at 181,000."),
                ("ARGENTINA \u2014", "Poverty rose to 43.4% in the third quarter."),
            ]),
            ("CLIMATE & SOCIETY", [
                ("EL NI\u00d1O \u2014", "UN: strongest on record to peak in coming weeks."),
                ("NEPAL \u2014", "Nearly 4,000 flood victims declared dead."),
                ("BUFFETT \u2014", "Warren Buffett dies at 96; Berkshire shares dip."),
                ("WORDS \u2014", "\u2018Hormuz\u2019 tops 2026's most mispronounced words list."),
            ]),
        ]),
        (MX + 656, [
            ("MARKETS", [
                ("OIL \u2014", "Crude up ~5% as Hormuz mine claims rattle shipping."),
                ("BRENT \u2014", "Slips 1.22% as US stockpiles grow."),
                ("KOSPI \u2014", "Jumps 6.21% to 5,221 on stabilisation fund."),
                ("BITCOIN \u2014", "Falls 8% after encryption warning."),
                ("YEN \u2014", "Weak near 160 per dollar; US yields above 5%."),
            ]),
            ("TECH & SCIENCE", [
                ("NVIDIA \u2014", "Huang tells Senate some chips were smuggled to China."),
                ("CHIPS \u2014", "US weighs Nvidia stake; lawyer questioned by Congress."),
                ("AI \u2014", "Anthropic math find casts doubt on post-quantum encryption."),
                ("TESLA \u2014", "Merger talks under way with SpaceX, reports say."),
                ("CRYPTO \u2014", "Tech firms urge stronger encryption standards."),
            ]),
            ("THE DAY IN NUMBERS", [
                ("4 \u2014", "killed in Kyiv's Obolon mall strike; third day running."),
                ("90,000 \u2014", "US payrolls expected today; jobless rate seen at 4.1%."),
                ("70,000 \u2014", "travellers hit by Italy's 24-hour general strike."),
            ]),
        ]),
    ]
    col_w = 312
    for cx, sections in cols:
        yy = gy
        for title, stories in sections:
            yy = draw_section(d, cx, yy, col_w, title, stories)
            yy += 10

    # ---- footer ----
    d.line([(MX, 1000), (W - MX, 1000)], fill=INK, width=1)
    d.text((MX, 1008), "Sources: Reuters \u00b7 AP \u00b7 Bloomberg \u00b7 AFP \u2014 compiled Friday 4 December 2026",
           font=SANS(12), fill=MUTED)
    foot_r = "THE WORLD TODAY"
    d.text((W - MX - SANS_B(12).getlength(foot_r), 1008), foot_r,
           font=SANS_B(12), fill=INK)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
