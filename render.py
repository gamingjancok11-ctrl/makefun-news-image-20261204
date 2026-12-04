#!/usr/bin/env python3
"""Render the 4 December 2026 world-news front page to entry.png (1024x1024).

Local build tool only (Pillow); the submitted program is main.py, which copies
the finished entry.png. Every headline below was reported on 4 Dec 2026;
disputed claims carry their source in the text itself.
Layout: date header, schematic world map with lead markers, four lead cards,
then 32 further stories in three region columns (36 stories, six continents).
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (247, 243, 234)
NAVY = (13, 27, 48)
INK = (24, 28, 36)
GREY = (56, 62, 72)
RED = (190, 38, 44)
GOLD = (232, 176, 32)
CARD = (255, 255, 255)
LINE = (214, 208, 194)

FD = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

F_TITLE = font("NotoSans-CondensedBlack.ttf", 40)
F_SUB = font("NotoSans-CondensedBold.ttf", 17)
F_BADGE = font("NotoSans-CondensedBlack.ttf", 22)
F_TAG = font("NotoSans-CondensedBlack.ttf", 15)
F_LEAD_H = font("NotoSans-CondensedBold.ttf", 22)
F_LEAD_B = font("NotoSans-Condensed.ttf", 15)
F_H = font("NotoSans-CondensedBold.ttf", 18)
F_B = font("NotoSans-Condensed.ttf", 15)
F_MAP = font("NotoSans-CondensedBlack.ttf", 14)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def block(x, y, text, fnt, width, fill, leading, max_lines=9):
    for line in wrap(text, fnt, width)[:max_lines]:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y

# ---------- header ----------
d.rectangle([0, 0, W, 78], fill=NAVY)
d.rectangle([0, 78, W, 82], fill=GOLD)
d.text((18, 4), "FRIDAY 4 DECEMBER 2026", font=F_TITLE, fill=(255, 255, 255))
d.text((20, 49), "THE WORLD'S NEWS IN ONE IMAGE  ·  reported 4 Dec in every time zone",
       font=F_SUB, fill=(196, 210, 232))
d.rounded_rectangle([806, 7, 1006, 71], radius=8, fill=RED)
d.text((906, 10), "36 STORIES", font=F_BADGE, fill=(255, 255, 255), anchor="ma")
d.text((906, 37), "6 CONTINENTS", font=F_BADGE, fill=(255, 226, 160), anchor="ma")

# ---------- schematic world map band (trimmed: text space beats map height) ----------
MAP_Y, MAP_H = 88, 60
def mx(lon):
    return 16 + (lon + 170) / 360 * 992

def my(lat):
    stretched = max(-58, min(78, lat * 1.55))
    return MAP_Y + (78 - stretched) / 136 * MAP_H

LAND = [
    [(-168, 66), (-145, 70), (-128, 70), (-112, 68), (-96, 69), (-86, 66), (-80, 63),
     (-78, 58), (-66, 50), (-60, 46), (-69, 44), (-72, 41), (-75, 38), (-76, 35),
     (-80, 32), (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22),
     (-94, 18), (-91, 19), (-87, 21), (-88, 16), (-84, 12), (-79, 9), (-82, 14),
     (-90, 14), (-96, 16), (-102, 18), (-105, 21), (-110, 24), (-114, 30),
     (-117, 33), (-122, 37), (-124, 45), (-129, 52), (-140, 60), (-155, 60), (-163, 61)],
    [(-56, 64), (-45, 60), (-34, 66), (-24, 70), (-21, 75), (-34, 79), (-54, 76), (-57, 69)],
    [(-79, 9), (-73, 11), (-65, 10), (-55, 6), (-50, 0), (-44, -3), (-35, -8),
     (-38, -14), (-40, -21), (-47, -25), (-52, -33), (-57, -38), (-63, -41),
     (-65, -45), (-67, -50), (-68, -55), (-71, -54), (-73, -46), (-73, -37),
     (-71, -30), (-70, -20), (-74, -15), (-78, -8), (-80, -4), (-77, 3)],
    [(-6, 35), (3, 37), (10, 37), (19, 32), (29, 31), (33, 28), (36, 23), (39, 19),
     (43, 12), (48, 11), (51, 12), (49, 6), (43, 0), (41, -7), (40, -14), (37, -20),
     (34, -26), (29, -32), (21, -35), (18, -33), (15, -27), (13, -18), (12, -10),
     (10, -2), (9, 4), (3, 6), (-4, 5), (-9, 5), (-14, 8), (-17, 15), (-16, 22), (-12, 28)],
    [(-9, 43), (-2, 44), (-1, 46), (-5, 48), (0, 50), (4, 52), (8, 54), (8, 57),
     (12, 56), (18, 56), (21, 56), (24, 59), (29, 60), (29, 65), (33, 69), (44, 68),
     (54, 68), (58, 66), (50, 58), (42, 52), (39, 47), (33, 46), (28, 42), (24, 40),
     (22, 37), (19, 41), (15, 38), (16, 40), (12, 44), (7, 44), (3, 43), (0, 39),
     (-2, 37), (-6, 36), (-9, 37)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (0, 56), (1, 52), (1, 51)],
    [(30, 42), (36, 37), (36, 33), (35, 29), (38, 23), (42, 14), (45, 12), (50, 15),
     (55, 17), (59, 22), (58, 25), (52, 27), (49, 30), (50, 26), (55, 26), (58, 27),
     (62, 25), (67, 24), (70, 22), (72, 19), (74, 14), (77, 8), (80, 13), (81, 16),
     (85, 19), (88, 22), (92, 22), (93, 17), (95, 16), (97, 11), (99, 8), (101, 3),
     (103, 1), (104, 8), (107, 12), (109, 15), (107, 19), (110, 20), (114, 22),
     (118, 25), (121, 28), (122, 31), (120, 34), (122, 37), (126, 38), (127, 40),
     (130, 42), (133, 44), (137, 46), (140, 50), (142, 54), (149, 60), (155, 53),
     (159, 55), (162, 61), (170, 66), (178, 66), (178, 69), (155, 70), (130, 72),
     (112, 74), (95, 76), (80, 73), (65, 70), (50, 68), (42, 61), (39, 52), (40, 47)],
    [(95, 5), (100, 0), (105, -4), (110, -3), (114, -3), (118, -1), (122, 0),
     (127, -1), (132, -1), (137, -2), (142, -3), (147, -6), (150, -9), (146, -9),
     (141, -8), (136, -5), (131, -4), (126, -9), (120, -10), (114, -8), (107, -7),
     (101, -3), (96, 2)],
    [(113, -22), (114, -29), (115, -34), (119, -35), (125, -33), (130, -32),
     (133, -32), (136, -35), (138, -36), (140, -38), (145, -38), (150, -37),
     (153, -30), (153, -25), (150, -23), (148, -20), (146, -19), (143, -15),
     (142, -11), (142, -16), (140, -18), (136, -15), (136, -12), (132, -11),
     (129, -14), (125, -15), (121, -18), (117, -20)],
    [(173, -35), (177, -38), (175, -41), (173, -42), (171, -44), (168, -47),
     (167, -46), (169, -44), (172, -41), (174, -37)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (141, 43), (143, 43),
     (142, 45), (140, 42), (139, 38), (136, 35), (132, 33), (130, 32)],
]
d.rectangle([16, MAP_Y, 1008, MAP_Y + MAP_H], fill=(219, 231, 244), outline=LINE)
for poly in LAND:
    d.polygon([(mx(lon), my(lat)) for lon, lat in poly], fill=(141, 174, 203),
              outline=(104, 139, 172))
for label, lon, lat in [("AMERICAS", -100, 28), ("EUROPE", 18, 36), ("AFRICA", 19, 0),
                        ("ASIA", 92, 38), ("OCEANIA", 138, -27)]:
    d.text((mx(lon), my(lat)), label, font=F_MAP, fill=(44, 76, 112), anchor="mm")
for lon, lat in [(30.5, 50.4), (34.3, 31.4), (-66.9, 10.5), (138.9, -4.1)]:
    x, y = mx(lon), my(lat)
    d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=RED, outline=(255, 255, 255), width=2)

# ---------- four lead cards ----------
LEADS = [
    ("KYIV, UKRAINE", RED, "Russian strikes kill 8 in Kyiv",
     "Four dead at a shopping centre; German embassy hit. Berlin pledges IRIS-T missiles."),
    ("GAZA", (146, 64, 160), "500-strong force due within 60 days",
     "Israel signs status deal for stabilization force. UN: about 1,700 killed during the ceasefire."),
    ("VENEZUELA", (16, 122, 80), "González home after 27 months in exile",
     "Greeted by Machado and crowds chanting \u201celections now\u201d. No election date set."),
    ("PAPUA, INDONESIA", (196, 96, 16), "Police: 62 dead, 11,111 displaced",
     "Unrest followed false online claims, police say; 39 dead in Wamena, 1,900 extra officers sent."),
]
x = 16
for tag, colour, head, body in LEADS:
    d.rounded_rectangle([x, 154, x + 243, 282], radius=8, fill=CARD, outline=LINE)
    d.rectangle([x, 154, x + 243, 162], fill=colour)
    d.text((x + 10, 165), tag, font=F_TAG, fill=colour)
    y = block(x + 10, 183, head, F_LEAD_H, 223, INK, 23, max_lines=2)
    # body starts a clear 5px below the headline block (descenders included)
    block(x + 10, y + 5, body, F_LEAD_B, 223, (58, 64, 74), 15, max_lines=3)
    x += 249

# ---------- 32 stories in three wide region columns ----------
COLUMNS = [
    ("EUROPE · RUSSIA · MIDDLE EAST", (36, 92, 168), [
        ("RUSSIA", "Sarov nuclear fire kills 5",
         "Officials: radiation normal, no public threat."),
        ("FRANCE–UK", "Macron–Burnham transcript fake",
         "Paris summons envoy; Moscow insists it is real."),
        ("EU", "€1.79 billion sent to Ukraine",
         "Ninth payment: drones, ammo, air defence."),
        ("POLAND", "Shoot Russian missiles over Ukraine?",
         "Warsaw plan; NATO split, Berlin warns war risk."),
        ("PARIS", "40 states target shadow fleet",
         "UK: 600 Russian-linked vessels identified."),
        ("ITALY", "General strike snarls Europe travel",
         "256 flights cancelled, 3,139 delayed, 11 nations."),
        ("EU", "Migration solidarity pool cut",
         "30,000 relocations or €600m for 2027."),
        ("SERBIA", "Ruling party boycotts vote",
         "SNS quits 27 Dec race; Saičić favoured."),
        ("SAUDI ARABIA", "Houthi strike kills Syrian navy chief",
         "Plus 3 officers at a base, officials tell AP."),
        ("SYRIA", "Israel strikes 6 armed suspects",
         "Military: they shot down an Israeli drone."),
        ("IRAN", "Tehran hosts Eurasian summit",
         "Amid US sanctions; Bessent claims pay cut 30%."),
    ]),
    ("AFRICA · ASIA · PACIFIC", (16, 122, 80), [
        ("DR CONGO", "Rebels take Luvungi, near Uvira",
         "Within 60 km; Washington peace deal stalls."),
        ("DR CONGO", "Ebola deaths reach 6,162",
         "12,484 cases, 49.4% fatal, ministry says."),
        ("SUDAN", "UAE quits Quad peace mediation",
         "Drone hit World Vision compound in Nyala."),
        ("SENEGAL", "200+ migrants missing at sea",
         "Bargny says; TikTok removes crossing posts."),
        ("SOUTH AFRICA", "122 bodies at funeral-linked sites",
         "Found in storage facilities and mass graves."),
        ("CHINA", "Kim Jong Un's first state visit",
         "Armoured train to Beijing; Xi pledges support."),
        ("EAST CHINA SEA", "China patrols, Japan scrambles",
         "H-6 bomber, 2 Y-9s; Tokyo rejects claims."),
        ("HONG KONG", "Joshua Wong appeals sentence",
         "10-year collusion sentence appeal reported."),
        ("MYANMAR", "Airstrike kills 23 civilians",
         "Killed during wedding preparations, reports say."),
        ("INDIA", "Surprise 50bp rate hike to 6%",
         "Sensex rises; Kospi -4.7%, Nikkei -2.6%."),
        ("PACIFIC", "El Niño drought: Fiji water crisis",
         "92 communities dry, 372 critical; NZ$20m+ aid."),
    ]),
    ("AMERICAS · CLIMATE · SCIENCE · SPORT", (196, 96, 16), [
        ("PNG", "MPs reject Bougainville vote",
         "Leaders: independence is non-negotiable."),
        ("AUSTRALIA", "Woolworths misled on discounts",
         "Court: grocery giant used fake discounts."),
        ("MARKETS", "Bitcoin $51,140, two-year low",
         "AI encryption fears; post-quantum push."),
        ("US", "Nvidia's Huang grilled by Senate",
         "China chip exports questioned; Trump defends."),
        ("US", "Army execution set for Saturday",
         "Nidal Hasan, first in 65 years; pause weighed."),
        ("US", "Trump signs permitting overhaul",
         "Keystone XL promoted; data centres pay grid."),
        ("HAITI", "Salvadoran troops retake base",
         "Killick coast guard base seized in Carrefour."),
        ("CLIMATE", "EU summer extremes cost €112bn",
         "Floods, drought, heat; food prices rising."),
        ("SCIENCE", "Gaia maps 2.8 billion stars",
         "23 dormant black holes, biggest 37 suns."),
        ("SPORT", "Tiger Woods back after 867 days",
         "Shoots 77 in Bahamas; Fitzpatrick leads -7."),
    ]),
]

x = 16
for title, colour, stories in COLUMNS:
    d.rounded_rectangle([x, 288, x + 325, 310], radius=5, fill=colour)
    d.text((x + 162, 291), title, font=F_TAG, fill=(255, 255, 255), anchor="ma")
    y = 314
    for tag, head, body in stories:
        # 62px card (was 54): a 2-line headline now ends ~y+42 and the body
        # sits at y+46, clear of descenders instead of overprinting them.
        d.rounded_rectangle([x, y, x + 325, y + 62], radius=6, fill=CARD, outline=LINE)
        d.rectangle([x, y, x + 5, y + 62], fill=colour)
        d.text((x + 11, y + 5), tag, font=F_TAG, fill=colour)
        tag_w = d.textlength(tag, font=F_TAG)
        head_lines = wrap(head, F_H, 325 - 22 - tag_w - 8)
        d.text((x + 19 + tag_w, y + 4), head_lines[0], font=F_H, fill=INK)
        if len(head_lines) > 1:
            d.text((x + 11, y + 24), head_lines[1], font=F_H, fill=INK)
            block(x + 11, y + 46, body, F_B, 305, GREY, 16, max_lines=1)
        else:
            block(x + 11, y + 27, body, F_B, 305, GREY, 16, max_lines=2)
        y += 64
    x += 331

img.save("entry.png", optimize=True)
print("entry.png written")
