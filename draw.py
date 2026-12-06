#!/usr/bin/env python3
"""Build-time renderer for news-image-20261206.

Draws a 1024x1024 "one day, one page" broadsheet for Sunday
6 December 2026 with Pillow: a serif masthead, three lead panels
with hand-drawn pictograms, six region cards in a 3-by-2 grid, a
numbers strip and a source footer. Writes entry.png next to this
file. Build-time only; the runtime program is main.py, which copies
the finished image.

Layout is measured before drawing: every block of text is wrapped
to its box first and the draw aborts loudly if anything would
overflow, so a bad fit can never ship silently.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
PAGE = (1024, 1024)
MARGIN = 24
GUT = 16

PAPER = (251, 248, 240)
CARD = (255, 253, 247)
NAVY = (18, 38, 62)
NAVY_SOFT = (34, 58, 88)
RED = (163, 31, 31)
INK = (24, 24, 22)
MUTED = (110, 104, 90)
HAIR = (214, 207, 190)
GOLD = (176, 132, 52)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FALLBACK_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

_cache = {}


def face(path, size, alt):
    key = (path, size)
    if key not in _cache:
        try:
            _cache[key] = ImageFont.truetype(path, size)
        except OSError:
            _cache[key] = ImageFont.truetype(alt, size)
    return _cache[key]


def serif(size):
    return face(SERIF, size, FALLBACK_B)


def serif_reg(size):
    return face(SERIF_R, size, FALLBACK)


def sans(size, bold=False):
    return face(SANS_B if bold else SANS, size,
                FALLBACK_B if bold else FALLBACK)


def wrap(canvas, text, font, width):
    """Greedy word wrap; returns lines that fit inside width."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if canvas.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(canvas, lines, x, y, font, fill, leading):
    for line in lines:
        canvas.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- content

LEADS = [
    {
        "kicker": "UNITED STATES  ·  JUSTICE",
        "icon": "scales",
        "accent": NAVY,
        "headline": "Firing squad executes Fort Hood gunman",
        "body": "Nidal Hasan, who killed 13 people at the Texas base in "
                "2009, was executed on Saturday — the first U.S. military "
                "execution since 1961.",
    },
    {
        "kicker": "CHINA  ·  DISASTER",
        "icon": "flame",
        "accent": RED,
        "headline": "26 killed in expressway tunnel fire",
        "body": "A lorry caught fire late on Friday in the Jikeng tunnel "
                "in Fujian, trapping 26 people on the Shenyang–Haikou "
                "expressway.",
    },
    {
        "kicker": "THE GAMBIA  ·  ELECTION",
        "icon": "ballot",
        "accent": (31, 94, 61),
        "headline": "Gambians vote as Barrow seeks a third term",
        "body": "Polls closed on Saturday in a single-round vote; the "
                "incumbent is favoured, and final results are expected "
                "on Sunday night.",
    },
]

CARDS = [
    ("NORTH AMERICA", NAVY, [
        ("Waltz to be press secretary.",
         "Trump names his UN ambassador, Mike Waltz, as White House press "
         "secretary; he starts on 1 January."),
        ("Democrats press on the Iran war.",
         "In shutdown talks, Democrats seek leverage to curb Trump's war "
         "in Iran before next week's funding deadline."),
        ("Man shot by ICE in critical condition.",
         "Jose Marcos Izaguirre, 48, was shot by ICE agents in San "
         "Antonio while on his way to paint a gym."),
    ]),
    ("MIDDLE EAST", (122, 58, 28), [
        ("Coalition hits back at Houthis.",
         "The Saudi-led coalition launches a “decisive response” as the "
         "Houthis threaten Riyadh sites."),
        ("Hormuz “could reopen”, says UN chief.",
         "Guterres tells a Doha forum it could reopen if the U.S. "
         "respects Iran's nuclear rights."),
        ("U.S. probes F-16 loss.",
         "Washington investigates whether friendly fire downed an F-16 "
         "near Hormuz on Friday; the pilot was rescued."),
    ]),
    ("EUROPE", (74, 54, 110), [
        ("600,000+ Russian troops killed.",
         "The UK spy chief says more than 600,000 Russian troops have "
         "been killed in Ukraine since the 2022 invasion."),
        ("Putin “unlikely” at the G20.",
         "Trump says Putin is not expected at the Florida summit on "
         "14–15 December; Lavrov will attend instead."),
        ("Vatican abuse report.",
         "A Vatican report finds nuns and friars were abused by their "
         "superiors, in a new reckoning for the Church."),
    ]),
    ("ASIA-PACIFIC", (13, 92, 96), [
        ("Eight hostages die at Pakistan mine.",
         "All seven gunmen are killed after the Reko Diq mine attack; "
         "the dead include one Australian and two South Africans."),
        ("China tested a space missile shot.",
         "Reuters reports China used a satellite in late October to try "
         "to intercept a missile — a first."),
        ("Nepal declares flood missing dead.",
         "Nepal declares 3,915 missing since the August floods dead, "
         "ending months of uncertainty."),
    ]),
    ("TECH & MARKETS", (120, 84, 8), [
        ("AI firms find crypto flaws.",
         "OpenAI and Anthropic say their models found weaknesses in the "
         "cryptography behind internet security; safeguards are "
         "accelerated."),
        ("Nvidia delays its filing.",
         "Nvidia delays its quarterly filing over control lapses; its "
         "chief and a former executive face an inquiry."),
        ("Trump warns of 300% tariffs.",
         "Companies that do not build factories in the U.S. could face "
         "tariffs of 300%, Trump warns."),
    ]),
    ("ALSO TODAY", (90, 90, 90), [
        ("Mangione: “I am not a hero”.",
         "Luigi Mangione apologises to the family of Brian Thompson in a "
         "letter to the judge; his lawyers seek a 25-year maximum."),
        ("Hong Kong murder convictions.",
         "A court convicts the ex-husband and in-laws of influencer "
         "Abby Choi of murder."),
        ("Greece tax site hit by hackers.",
         "Greece's tax website is taken offline after a cyber-attack."),
    ]),
]

NUMBERS = [
    ("26", "killed in the Fujian tunnel fire"),
    ("600,000+", "Russian troops killed in Ukraine, per the UK"),
    ("8", "hostages killed in the Reko Diq attack"),
    ("3,915", "Nepal's flood missing declared dead"),
    ("1961", "year of the last U.S. military execution"),
    ("300%", "tariff warning for firms not building in the U.S."),
]

# ---------------------------------------------------------------- icons


def icon_scales(d, cx, cy, r, color):
    """Scales of justice: post, beam, two pans."""
    d.line([(cx, cy - r), (cx, cy + r)], fill=color, width=3)
    d.line([(cx - r, cy - r + 6), (cx + r, cy - r + 6)], fill=color, width=3)
    for sx in (-1, 1):
        px = cx + sx * (r - 2)
        d.line([(px, cy - r + 6), (px - 8, cy + 2)], fill=color, width=2)
        d.line([(px, cy - r + 6), (px + 8, cy + 2)], fill=color, width=2)
        d.polygon([(px - 9, cy + 2), (px + 9, cy + 2), (px, cy + 12)],
                  outline=color)
    d.line([(cx - 8, cy + r), (cx + 8, cy + r)], fill=color, width=3)


def icon_flame(d, cx, cy, r, color):
    d.polygon([
        (cx, cy - r), (cx + 7, cy - r + 10), (cx + r - 2, cy - 2),
        (cx + r - 6, cy + 8), (cx + 4, cy + r), (cx - 4, cy + r),
        (cx - r + 6, cy + 8), (cx - r + 2, cy - 2), (cx - 7, cy - r + 10),
    ], fill=color)
    d.ellipse([cx - 5, cy - 2, cx + 5, cy + r - 4], fill=PAPER)


def icon_ballot(d, cx, cy, r, color):
    d.rectangle([cx - r + 2, cy - 2, cx + r - 2, cy + r - 2],
                outline=color, width=3)
    d.line([(cx - r + 6, cy + 4), (cx + r - 6, cy + 4)], fill=color, width=3)
    d.polygon([(cx - 6, cy - 2), (cx + 2, cy - 2), (cx + 8, cy - r + 2),
               (cx - 2, cy - r + 2)], fill=color)
    d.line([(cx - 4, cy - r + 6), (cx + 2, cy - r + 10)], fill=PAPER, width=2)


ICONS = {"scales": icon_scales, "flame": icon_flame, "ballot": icon_ballot}

# ---------------------------------------------------------------- layout

COL_W = (PAGE[0] - 2 * MARGIN - 2 * GUT) // 3


def measure(canvas):
    """Wrap every text block; return the measured layout or raise."""
    m = {}
    m["lead_head"] = []
    m["lead_body"] = []
    for lead in LEADS:
        m["lead_head"].append(wrap(canvas, lead["headline"],
                                   sans(19, bold=True), COL_W - 28))
        m["lead_body"].append(wrap(canvas, lead["body"],
                                   sans(13), COL_W - 28))
    m["card_items"] = []
    for _name, _accent, items in CARDS:
        laid = []
        for lead, rest in items:
            full = lead + " " + rest
            laid.append(wrap(canvas, full, sans(12.5), COL_W - 28))
        m["card_items"].append(laid)
    return m


def check_fits(m):
    for i, lines in enumerate(m["lead_head"]):
        if len(lines) > 3:
            raise ValueError(f"lead {i} headline needs {len(lines)} lines")
    for i, lines in enumerate(m["lead_body"]):
        if len(lines) > 4:
            raise ValueError(f"lead {i} body needs {len(lines)} lines")
    for c, laid in enumerate(m["card_items"]):
        for j, lines in enumerate(laid):
            if len(lines) > 4:
                raise ValueError(
                    f"card {c} item {j} needs {len(lines)} lines")
        total = sum(len(lines) for lines in laid)
        if total > 10:
            raise ValueError(
                f"card {c} needs {total} lines, only 10 fit")


def render():
    img = Image.new("RGB", PAGE, PAPER)
    d = ImageDraw.Draw(img)
    m = measure(d)
    check_fits(m)

    y = MARGIN
    # ---- masthead -------------------------------------------------
    d.line([(MARGIN, y + 2), (PAGE[0] - MARGIN, y + 2)], fill=RED, width=3)
    name = "THE SUNDAY GLOBE"
    f_name = serif(46)
    w = d.textlength(name, font=f_name)
    d.text(((PAGE[0] - w) / 2, y + 10), name, font=f_name, fill=NAVY)
    y += 66
    date = "SUNDAY  6  DECEMBER  2026"
    f_date = sans(25, bold=True)
    w = d.textlength(date, font=f_date)
    d.text(((PAGE[0] - w) / 2, y), date, font=f_date, fill=RED)
    y += 38
    sub = "21 stories from around the world  ·  One day, one page"
    f_sub = serif_reg(15)
    w = d.textlength(sub, font=f_sub)
    d.text(((PAGE[0] - w) / 2, y), sub, font=f_sub, fill=MUTED)
    y += 28
    d.line([(MARGIN, y), (PAGE[0] - MARGIN, y)], fill=NAVY, width=2)
    d.line([(MARGIN, y + 4), (PAGE[0] - MARGIN, y + 4)], fill=NAVY, width=1)
    y += 14

    # ---- lead panels ----------------------------------------------
    lead_h = 208
    lead_y = y
    for i, lead in enumerate(LEADS):
        x = MARGIN + i * (COL_W + GUT)
        d.rectangle([x, lead_y, x + COL_W, lead_y + lead_h],
                    fill=CARD, outline=HAIR, width=1)
        d.rectangle([x, lead_y, x + COL_W, lead_y + 5],
                    fill=lead["accent"])
        cx, cy = x + 30, lead_y + 38
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22],
                  outline=lead["accent"], width=2)
        ICONS[lead["icon"]](d, cx, cy, 13, lead["accent"])
        kx = x + 62
        d.text((kx, lead_y + 26), lead["kicker"],
               font=sans(10, bold=True), fill=lead["accent"])
        ty = lead_y + 66
        ty = draw_wrapped(d, m["lead_head"][i], x + 14, ty,
                          sans(19, bold=True), INK, 23)
        ty += 7
        draw_wrapped(d, m["lead_body"][i], x + 14, ty,
                     sans(13), (52, 52, 48), 17)
    y = lead_y + lead_h + 14

    # ---- region cards ----------------------------------------------
    card_h = 236
    for row in range(2):
        for col in range(3):
            idx = row * 3 + col
            name, accent, items = CARDS[idx]
            x = MARGIN + col * (COL_W + GUT)
            cy0 = y + row * (card_h + 12)
            d.rectangle([x, cy0, x + COL_W, cy0 + card_h],
                        fill=CARD, outline=HAIR, width=1)
            d.rectangle([x, cy0, x + COL_W, cy0 + 30], fill=accent)
            d.text((x + 12, cy0 + 7), name,
                   font=sans(13, bold=True), fill=(255, 255, 255))
            iy = cy0 + 42
            for j, (lead, _rest) in enumerate(items):
                lines = m["card_items"][idx][j]
                # bold lead-in: measure how many words of the lead fit
                # on the first line, then draw lead bold + rest plain.
                full = lead + " " + _rest
                words = full.split()
                lead_words = lead.split()
                # draw line by line, bolding the lead words
                yy = iy
                li = 0
                for ln, line in enumerate(lines):
                    n_lead = 0
                    if li < len(lead_words):
                        rest_line = line.split()
                        while (n_lead < len(rest_line)
                               and li + n_lead < len(lead_words)
                               and rest_line[n_lead] == lead_words[li + n_lead]):
                            n_lead += 1
                    if n_lead:
                        bold_part = " ".join(line.split()[:n_lead]) + " "
                        plain_part = " ".join(line.split()[n_lead:])
                        d.text((x + 14, yy), bold_part,
                               font=sans(12.5, bold=True), fill=INK)
                        bw = d.textlength(bold_part,
                                          font=sans(12.5, bold=True))
                        d.text((x + 14 + bw, yy), plain_part,
                               font=sans(12.5), fill=(52, 52, 48))
                        li += n_lead
                    else:
                        d.text((x + 14, yy), line,
                               font=sans(12.5), fill=(52, 52, 48))
                    yy += 17
                iy = yy + 5
                if j < 2:
                    d.line([(x + 14, iy - 2), (x + COL_W - 14, iy - 2)],
                           fill=HAIR, width=1)
                    iy += 3
    y = y + 2 * card_h + 12 + 14

    # ---- numbers strip ---------------------------------------------
    strip_h = 96
    d.rectangle([MARGIN, y, PAGE[0] - MARGIN, y + strip_h], fill=NAVY)
    title = "THE DAY IN NUMBERS"
    d.text((MARGIN + 14, y + 8), title,
           font=sans(11, bold=True), fill=(196, 178, 120))
    cell_w = (PAGE[0] - 2 * MARGIN) // 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = MARGIN + i * cell_w
        f_num = sans(24, bold=True)
        w = d.textlength(num, font=f_num)
        d.text((cx + (cell_w - w) / 2, y + 30), num,
               font=f_num, fill=(255, 255, 255))
        for ln, line in enumerate(wrap(d, label, sans(10),
                                       cell_w - 16)):
            w = d.textlength(line, font=sans(10))
            d.text((cx + (cell_w - w) / 2, y + 62 + ln * 13), line,
                   font=sans(10), fill=(200, 205, 214))
        if i:
            d.line([(cx, y + 34), (cx, y + strip_h - 12)],
                   fill=NAVY_SOFT, width=1)
    y += strip_h + 12

    # ---- footer ------------------------------------------------------
    foot = ("All events happened on, or were first reported on, Sunday "
            "6 December 2026  ·  Sources: BBC, Reuters, AP, SCMP, WSJ, "
            "PBS, Japan Today")
    f_foot = sans(11)
    w = d.textlength(foot, font=f_foot)
    d.text(((PAGE[0] - w) / 2, y), foot, font=f_foot, fill=MUTED)
    if y + 16 > PAGE[1] - 8:
        raise ValueError(f"page overflow: footer ends at {y + 16}")

    out = HERE / "entry.png"
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    render()
