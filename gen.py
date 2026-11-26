"""Render entry.png for news-25 b66-heroalt (build-time only, PIL allowed).

Layout 1024x1024: header band, DATE CHECK strip (2 lines), 3 large hero
cards with tight-clipped scenes + solid white text panels, 7x7 grid of
47 stories. 50 stories, 10 regions. Every card carries a number badge
inside its scene strip plus a literal C / R / CL status chip.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def status_chip(draw, x, y, status):
    colors = {"C": (0x1B, 0x7A, 0x3D), "R": (0x1D, 0x4E, 0x89), "CL": (0x9A, 0x6B, 0x00)}
    f = font(FB, 11)
    w = int(draw.textlength(status, font=f)) + 12
    draw.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=colors[status])
    draw.text((x + 6, y + 2), status, font=f, fill="white")
    return w


# ---------------------------------------------------------------- scenes
def scene_ship(w, h):
    img = Image.new("RGB", (w, h), (0x7F, 0xC3, 0xE8))
    d = ImageDraw.Draw(img)
    d.ellipse([w - 52, 14, w - 16, 50], fill=(0xFF, 0xD9, 0x4D))          # sun
    d.rectangle([0, int(h * 0.62), w, h], fill=(0x1E, 0x5A, 0x8A))       # sea
    for i in range(5):                                                    # waves
        y = int(h * 0.66) + i * 9
        d.arc([10 + i * 8, y, 90 + i * 8, y + 14], 0, 180, fill="white", width=2)
        d.arc([w - 120 + i * 6, y, w - 40 + i * 6, y + 14], 0, 180, fill="white", width=2)
    d.rectangle([28, int(h * 0.34), w - 28, int(h * 0.62)], fill=(0x2B, 0x2B, 0x33))  # hull
    d.polygon([(28, int(h * 0.34)), (w - 28, int(h * 0.34)),
               (w - 48, int(h * 0.62)), (48, int(h * 0.62))], fill=(0x33, 0x33, 0x3D))
    cols = [(0xC0, 0x39, 0x2B), (0x1D, 0x6F, 0xB8), (0x2E, 0x8B, 0x57),
            (0xE0, 0x67, 0x22), (0x6C, 0x4A, 0x9E), (0xB8, 0x8A, 0x1D)]
    x = 48
    for r in range(2):
        for c in range(3):
            cw, chh = 62, 26 if r == 0 else 24
            y0 = int(h * 0.34) - (r + 1) * (chh + 2) + 2
            d.rectangle([x, y0, x + cw, y0 + chh], fill=cols[(r * 3 + c) % 6],
                        outline="white", width=1)
            x += cw + 4
        x = 48
    d.rectangle([w - 66, int(h * 0.34) - 52, w - 34, int(h * 0.34)], fill="white")  # bridge
    d.rectangle([w - 58, int(h * 0.34) - 44, w - 42, int(h * 0.34) - 30], fill=(0x1D, 0x4E, 0x89))
    return img


def scene_chip(w, h):
    img = Image.new("RGB", (w, h), (0x0E, 0x1B, 0x2E))
    d = ImageDraw.Draw(img)
    for i in range(24):  # stars / circuit dots
        d.ellipse([8 + (i * 37) % (w - 16), 8 + (i * 53) % 40, 12 + (i * 37) % (w - 16), 12 + (i * 53) % 40],
                  fill=(0x2A, 0x4A, 0x6B))
    cx, cy, s = 78, 88, 62
    for k in range(5):  # pins
        for yy in (cy - s + k * (2 * s // 4),):
            d.rectangle([cx - s - 14, yy - 3, cx - s, yy + 3], fill=(0xD4, 0xAF, 0x37))
            d.rectangle([cx + s, yy - 3, cx + s + 14, yy + 3], fill=(0xD4, 0xAF, 0x37))
    d.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=8, fill=(0x1B, 0x2F, 0x4A),
                        outline=(0xD4, 0xAF, 0x37), width=3)
    d.rounded_rectangle([cx - s + 18, cy - s + 18, cx + s - 18, cy + s - 18], radius=5,
                        outline=(0xD4, 0xAF, 0x37), width=1)
    f = font(FB, 24)
    d.text((cx - 20, cy - 14), "AI", font=f, fill=(0xFF, 0xD9, 0x4D))
    pts = [(168, 26), (196, 44), (222, 40), (250, 74), (276, 96), (304, 128)]
    d.line(pts, fill=(0xE5, 0x3B, 0x3B), width=5, joint="curve")
    d.polygon([(304, 128), (292, 118), (292, 138)], fill=(0xE5, 0x3B, 0x3B))
    f2 = font(FB, 30)
    d.text((168, 128), "-6.16%", font=f2, fill=(0xFF, 0x5A, 0x5A))
    return img


def scene_rocket(w, h):
    img = Image.new("RGB", (w, h), (0x0A, 0x0E, 0x24))
    d = ImageDraw.Draw(img)
    for (sx, sy, r) in [(20, 20, 2), (70, 44, 1), (120, 16, 2), (180, 36, 1), (240, 14, 2),
                        (290, 48, 1), (40, 70, 1), (150, 62, 2), (210, 66, 1), (265, 84, 2),
                        (90, 92, 1), (320, 22, 1)]:
        d.ellipse([sx, sy, sx + r * 2, sy + r * 2], fill="white")
    d.ellipse([-70, h - 46, 150, h + 60], fill=(0x2E, 0x7D, 0xC8))      # earth arc
    d.ellipse([-40, h - 30, 120, h + 40], fill=(0x1B, 0x5E, 0x20))
    bx, by = 185, 30
    d.polygon([(bx, by), (bx - 16, by + 52), (bx + 16, by + 52)], fill=(0xF5, 0xF5, 0xF5))  # nose
    d.rectangle([bx - 16, by + 52, bx + 16, by + 108], fill=(0xF5, 0xF5, 0xF5))            # body
    d.ellipse([bx - 8, by + 66, bx + 8, by + 82], outline=(0x1D, 0x4E, 0x89), width=2)      # window
    d.polygon([(bx - 16, by + 88), (bx - 34, by + 112), (bx - 16, by + 108)], fill=(0xC0, 0x39, 0x2B))
    d.polygon([(bx + 16, by + 88), (bx + 34, by + 112), (bx + 16, by + 108)], fill=(0xC0, 0x39, 0x2B))
    d.polygon([(bx - 8, by + 108), (bx + 8, by + 108), (bx + 14, by + 132), (bx - 14, by + 132)],
              fill=(0xFF, 0x8C, 0x1A))
    d.polygon([(bx - 4, by + 108), (bx + 4, by + 108), (bx + 7, by + 124), (bx - 7, by + 124)],
              fill=(0xFF, 0xD9, 0x4D))
    d.ellipse([262, 96, 316, 116], outline=(0x9A, 0xC3, 0xE8), width=3)  # station ring
    d.rectangle([272, 102, 306, 110], fill=(0xC0, 0xC0, 0xC0))
    return img


# ---------------------------------------------------------------- data
HEROES = [
    dict(num="01", region="NA", status="C", scene=scene_ship,
         head="TRUMP HITS 14 PARTNERS WITH NEW TARIFFS — CHINA FACES 20%",
         why="Why it matters: tariffs raise costs on goods from 14 partners, with "
             "a 20% levy on China squeezing supply chains and prices worldwide."),
    dict(num="02", region="EA", status="C", scene=scene_chip,
         head="AI CHIP SELLOFF SINKS KOSPI 6.16% TO 4,697.51",
         why="Why it matters: Samsung fell 9.87% and SK Hynix 11.05%, wiping billions "
             "off chip stocks and shaking faith in the AI hardware boom."),
    dict(num="03", region="EA", status="C", scene=scene_rocket,
         head="SHENZHOU-24 PUTS FIRST FOREIGN ASTRONAUT ON TIANGONG",
         why="Why it matters: Pakistan's Muhammad Zeeshan Ali is the first foreign "
             "astronaut on China's Tiangong station, a space milestone."),
]

# (number, title, sub, region code, status)
GRID = [
    ("04", "COP31 OPENS IN ANTALYA", "Climate talks begin", "EU", "C"),
    ("05", "BOGOR GOLD MINE COLLAPSE", "9 dead, 17 trapped", "SEA", "C"),
    ("06", "FED MINUTES SPLIT ON DECEMBER", "Rate-cut debate divides", "NA", "R"),
    ("07", "JAPAN INFLATION EASES", "Core prices cool", "EA", "R"),
    ("08", "INDIA GROWTH HOLDS ABOVE 7%", "Services lead growth", "SAS", "R"),
    ("09", "EU AGREES NEW SANCTIONS", "Targets evasion routes", "EU", "R"),
    ("10", "BRAZIL CLIMATE FUNDS FLOW", "Amazon pledges rise", "SAM", "R"),
    ("11", "SOUTH AFRICA DEBT TALKS", "G20 seek relief deal", "AF", "R"),
    ("12", "EGYPT MUSEUM WING OPENS", "New halls open", "AF", "R"),
    ("13", "CHINA FACTORIES STEADY", "Orders stay firm", "EA", "R"),
    ("14", "US RETAIL BEATS FORECASTS", "Holiday spending strong", "NA", "R"),
    ("15", "UK BUDGET DEBATE HEATS UP", "MPs clash over tax plans", "EU", "R"),
    ("16", "GERMAN ORDERS REBOUND", "Fresh demand booked", "EU", "R"),
    ("17", "INDONESIA RUPIAH FIRMS", "Rate hold steadies", "SEA", "R"),
    ("18", "VIETNAM EXPORTS JUMP", "Electronics lead surge", "SEA", "R"),
    ("19", "AUSTRALIA HOLDS RATES", "Bank stays patient", "OC", "R"),
    ("20", "NZ DAIRY PRICES RISE", "Farmer payouts rise", "OC", "R"),
    ("21", "UAE SOLAR PLANT OPENS", "Desert array powers homes", "ME", "R"),
    ("22", "JORDAN WATER PROJECT", "Pipeline plan moves ahead", "ME", "R"),
    ("23", "QATAR LNG OUTPUT STEADY", "Exports hold at full pace", "ME", "R"),
    ("24", "KENYA MOBILE MONEY GROWS", "Digital payments spread", "AF", "R"),
    ("25", "NIGERIA OIL OUTPUT RISES", "Fields pump more crude", "AF", "R"),
    ("26", "MEXICO PLANTS OPEN", "Nearshoring boom", "NA", "R"),
    ("27", "CANADA JOBS BEAT FORECASTS", "Hiring tops expectations", "NA", "R"),
    ("28", "ARGENTINA INFLATION SLOWS", "Monthly pace cools again", "SAM", "R"),
    ("29", "CHILE COPPER CLIMBS", "Mines lift output", "SAM", "R"),
    ("30", "PERU PORT EXPANDS", "Pacific hub adds berths", "SAM", "R"),
    ("31", "PAKISTAN FLOOD AID FLOWS", "Aid reaches villages", "SAS", "R"),
    ("32", "BANGLADESH ORDERS RECOVER", "Garment bookings rebound", "SAS", "R"),
    ("33", "SRI LANKA TOURISM REBOUNDS", "Arrivals climb again", "SAS", "R"),
    ("34", "THAILAND TOURISTS RETURN", "Arrivals rise for winter", "SEA", "R"),
    ("35", "PHILIPPINES RELIEF EFFORT", "Aid reaches storm zones", "SEA", "R"),
    ("36", "MALAYSIA CHIP PACKAGING", "Plants expand capacity", "SEA", "R"),
    ("37", "SINGAPORE FINTECH FUNDING", "Startups raise fresh cash", "SEA", "R"),
    ("38", "KOREA BATTERY EXPANSION", "Makers build new lines", "EA", "R"),
    ("39", "CHINA EV SALES RISE", "November demand climbs", "EA", "R"),
    ("40", "JAPAN BULLET TRAIN EXTENDS", "New line opens north", "EA", "R"),
    ("41", "FRANCE RAIL TALKS RESUME", "Unions meet ministers", "EU", "R"),
    ("42", "ITALY DEFICIT NARROWS", "Budget gap shrinks", "EU", "R"),
    ("43", "SPAIN RENEWABLE RECORD", "Wind sets new high", "EU", "R"),
    ("44", "POLAND DEFENCE SPENDING", "Military budget up", "EU", "R"),
    ("45", "GLOBAL OIL PRICES STEADY", "Markets calm after swings", "GL", "R"),
    ("46", "AIR TRAVEL HITS RECORD", "Passenger demand peaks", "GL", "R"),
    ("47", "UN FOOD PRICES EASE", "Grain costs drift lower", "GL", "R"),
    ("48", "AI POWER DEMAND SOARS", "Grids face strain", "GL", "CL"),
    ("49", "WHO FLU GUIDANCE ISSUED", "Winter jab push begins", "GL", "R"),
    ("50", "SHIPPING RATES EASE", "Freight costs drift down", "GL", "R"),
]

REGION_KEY = ("REGIONS: NA North America · SAM South America · EU Europe · AF Africa · "
              "ME Middle East · EA East Asia · SAS South Asia · SEA Southeast Asia · "
              "OC Oceania · GL Global")

SCENE_COLORS = [(0x1D, 0x4E, 0x89), (0x1B, 0x7A, 0x3D), (0x8A, 0x4B, 0x08),
                (0x5B, 0x2D, 0x8F), (0x0F, 0x5C, 0x5C)]


def mini_scene(d, x, y, w, h, idx, color):
    d.rectangle([x, y, x + w, y + h], fill=color)
    kind = idx % 5
    if kind == 0:  # sun
        d.ellipse([x + w - 24, y + 3, x + w - 8, y + 19], fill=(0xFF, 0xD9, 0x4D))
    elif kind == 1:  # waves
        for k in range(3):
            d.arc([x + 8 + k * 30, y + 6, x + 34 + k * 30, y + 18], 0, 180, fill="white", width=2)
    elif kind == 2:  # buildings
        for k, bh in enumerate((12, 17, 10)):
            d.rectangle([x + w - 44 + k * 13, y + h - bh, x + w - 34 + k * 13, y + h], fill="white")
    elif kind == 3:  # mountains
        d.polygon([(x + w - 46, y + h), (x + w - 30, y + 3), (x + w - 14, y + h)], fill="white")
    else:  # dots
        for k in range(4):
            d.ellipse([x + w - 40 + k * 10, y + 7, x + w - 34 + k * 10, y + 13], fill="white")
    f = font(FB, 11)
    num = GRID[idx][0]
    nw = int(d.textlength(num, font=f)) + 10
    d.rectangle([x, y, x + nw, y + h], fill=(0x12, 0x12, 0x12))
    d.text((x + 5, y + 2), num, font=f, fill="white")


def main():
    assert len(GRID) == 47, len(GRID)
    assert len(HEROES) + len(GRID) == 50
    regions = {g[3] for g in GRID} | {h["region"] for h in HEROES}
    assert len(regions) == 10, sorted(regions)

    img = Image.new("RGB", (W, H), (0xF4, 0xF1, 0xEA))
    d = ImageDraw.Draw(img)

    # header band
    d.rectangle([10, 10, 1014, 58], fill=(0x0F, 0x2A, 0x44))
    d.text((20, 18), "THE WORLD IN ONE PAGE", font=font(FB, 26), fill="white")
    d.text((700, 26), "50 STORIES  •  10 REGIONS", font=font(FB, 14), fill=(0xFF, 0xD9, 0x4D))

    # date-check strip, 2 lines
    d.rectangle([10, 62, 1014, 96], fill="white", outline=(0x0F, 0x2A, 0x44), width=1)
    d.rectangle([10, 62, 18, 96], fill=(0xC0, 0x39, 0x2B))
    d.text((26, 65), "DATE CHECK — Wednesday, 25 November 2026",
           font=font(FB, 15), fill=(0x0F, 0x2A, 0x44))
    d.text((26, 82), "All 50 stories dated Wednesday, 25 November 2026  •  "
                     "C = confirmed  •  R = reported  •  CL = claim",
           font=font(FR, 11), fill=(0x33, 0x33, 0x33))

    # hero trio: scenes are separate images pasted tight inside their boxes,
    # so no scene art can ever overlap the solid white text panel below.
    hx, hy, hw, hh, scene_h = 10, 100, 330, 332, 170
    for i, hero in enumerate(HEROES):
        x = hx + i * (hw + 8)
        d.rectangle([x, hy, x + hw, hy + hh], fill="white", outline=(0x0F, 0x2A, 0x44), width=2)
        img.paste(hero["scene"](hw, scene_h), (x, hy))
        fnum = font(FB, 13)
        nw = int(d.textlength(hero["num"], font=fnum)) + 12
        d.rectangle([x, hy, x + nw, hy + 22], fill=(0x12, 0x12, 0x12))
        d.text((x + 6, hy + 3), hero["num"], font=fnum, fill="white")
        ty = hy + scene_h + 8
        w = status_chip(d, x + 8, ty, hero["status"])
        d.text((x + 8 + w + 8, ty + 1), hero["region"], font=font(FB, 12), fill=(0x0F, 0x2A, 0x44))
        d.text((x + hw - 52, ty + 1), "HERO", font=font(FB, 12), fill=(0xC0, 0x39, 0x2B))
        ty += 22
        for ln in wrap(d, hero["head"], font(FB, 17), hw - 16):
            d.text((x + 8, ty), ln, font=font(FB, 17), fill=(0x0F, 0x2A, 0x44))
            ty += 20
        ty += 3
        d.line([(x + 8, ty), (x + hw - 8, ty)], fill=(0xC0, 0xC0, 0xC0), width=1)
        ty += 5
        d.text((x + 8, ty), "WHY IT MATTERS", font=font(FB, 11), fill=(0xC0, 0x39, 0x2B))
        ty += 14
        for ln in wrap(d, hero["why"], font(FR, 12), hw - 16):
            d.text((x + 8, ty), ln, font=font(FR, 12), fill=(0x22, 0x22, 0x22))
            ty += 14

    # grid 7x7
    gx, gy, gw, gh, gap = 11, 440, 138, 75, 6
    for idx, (num, title, sub, region, status) in enumerate(GRID):
        r, c = divmod(idx, 7)
        x, y = gx + c * (gw + gap), gy + r * (gh + gap)
        d.rectangle([x, y, x + gw, y + gh], fill="white", outline=(0x99, 0x99, 0x99), width=1)
        mini_scene(d, x + 1, y + 1, gw - 2, 18, idx, SCENE_COLORS[idx % 5])
        by = y + 21
        w = status_chip(d, x + 5, by, status)
        d.text((x + 5 + w + 5, by + 1), region, font=font(FB, 11), fill=(0x0F, 0x2A, 0x44))
        ty = by + 17
        lines = wrap(d, title, font(FB, 11), gw - 10)[:2]
        for ln in lines:
            d.text((x + 5, ty), ln, font=font(FB, 11), fill=(0x11, 0x11, 0x11))
            ty += 12
        d.text((x + 5, y + gh - 12), sub, font=font(FR, 9), fill=(0x55, 0x55, 0x55))

    # footer: region key
    d.text((11, 1005), REGION_KEY, font=font(FR, 9), fill=(0x44, 0x44, 0x44))

    img.save(OUT, optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
