"""Icon, banner (850 px wide) and gallery images for the pack's CurseForge page.

    python tools/media.py <work> <base_icon>

<work> holds maps (WoWMapExtract output), up_out / un_out (upscaled full and
unexplored Simplified Chinese maps) and en_out (upscaled English 1429 and 1453).
<base_icon> is the icon.png of AzerothHDMap_HD_frFR: its flag and plaque text are replaced.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, BASE = sys.argv[1], sys.argv[2]
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(R, "screenshots")
os.makedirs(OUT, exist_ok=True)
FB, FR = "C:/Windows/Fonts/msyhbd.ttc", "C:/Windows/Fonts/msyh.ttc"
GOLD, WHITE, GREY = (250, 226, 160), (255, 255, 255), (215, 208, 195)
GAP = (24, 30, 48)


def art(i, folder="up_out"):
    return Image.open(f"{W}/{folder}/{i}.png").convert("RGB").crop((0, 0, 4008, 2672))


def text(im, xy, s, size, fill, font=FB, anchor="la", off=2):
    d, f = ImageDraw.Draw(im), ImageFont.truetype(font, size)
    if off:
        d.text((xy[0] + off, xy[1] + off), s, font=f, fill=(30, 18, 8), anchor=anchor, stroke_width=off)
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def tag(im, s, size=30, at=14, bottom=False):
    f = ImageFont.truetype(FB, size)
    w = f.getlength(s)
    y = im.height - at - size * 1.8 if bottom else at
    ImageDraw.Draw(im).rectangle((at, y, at + w + size, y + size * 1.8), fill=(30, 34, 44))
    text(im, (at + size / 2, y + size * 0.9), s, size, GOLD, anchor="lm", off=1)
    return im


def side_by_side(a, b, name):
    o = Image.new("RGB", (a.width + b.width + 12, a.height), GAP)
    o.paste(a, (0, 0))
    o.paste(b, (a.width + 12, 0))
    o.save(os.path.join(OUT, name + ".jpg"), quality=90)


def make_icon():
    im = Image.open(BASE).convert("RGB")
    cx, cy, r, k = 889, 144, 85, 4                # the flag's disc, drawn 4x and scaled down
    n = 2 * r * k
    flag = Image.new("RGB", (n, n), (238, 28, 37))
    d = ImageDraw.Draw(flag)
    def star(x, y, s, turn):
        d.polygon([(x + s * (1 if k % 2 == 0 else .382) * math.sin(turn + k * math.pi / 5),
                    y - s * (1 if k % 2 == 0 else .382) * math.cos(turn + k * math.pi / 5)) for k in range(10)],
                  fill=(255, 222, 0))
    star(n * .37, n * .45, n * .19, 0)
    for x, y in ((.62, .22), (.72, .35), (.72, .52), (.62, .65)):
        star(n * x, n * y, n * .06, math.atan2(.37 - x, y - .45) + math.pi / 5)
    m = Image.new("L", (n, n), 0)
    ImageDraw.Draw(m).ellipse((0, 0, n - 1, n - 1), fill=255)
    size = (2 * r, 2 * r)
    im.paste(flag.resize(size, Image.LANCZOS), (cx - r, cy - r), m.resize(size, Image.LANCZOS))
    d = ImageDraw.Draw(im)
    for y in range(872, 980):                     # clean plaque
        t = (y - 872) / 108
        d.line((206, y, 821, y), fill=(int(33 - 6 * t), int(67 - 9 * t), int(127 - 13 * t)))
    text(im, (514, 924), "HD 简体中文", 78, (247, 226, 160), anchor="mm", off=4)
    im.save(os.path.join(R, "icon.png"))
    return im


def make_banner(icon):
    bg = art(947).resize((1200, 800), Image.LANCZOS).crop((100, 200, 950, 480)).filter(ImageFilter.GaussianBlur(1.5))
    bg = Image.blend(bg, Image.new("RGB", bg.size, (14, 14, 20)), 0.72)
    text(bg, (32, 50), "Azeroth HD Map", 42, GOLD)
    text(bg, (32, 110), "简体中文高清地图", 31, WHITE)
    text(bg, (34, 163), "58 张游戏自带的简体中文地图，放大 4 倍。", 20, GREY, FR, off=0)
    text(bg, (34, 188), "包含所有子区域，战争迷雾与游戏一致。", 20, GREY, FR, off=0)
    ic = icon.resize((240, 240), Image.LANCZOS)
    m = Image.new("L", ic.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 239, 239), 18, fill=255)
    bg.paste(ic, (590, 20), m)
    bg.save(os.path.join(OUT, "0_banner.jpg"), quality=92)


def versus(a, b, box, tags, name):
    size = (920, round(920 * (box[3] - box[1]) / (box[2] - box[0])))
    side_by_side(tag(a.crop(box).resize(size, Image.LANCZOS), tags[0]),
                 tag(b.crop(box).resize(size, Image.LANCZOS), tags[1]), name)


def original(i):
    im = Image.open(f"{W}/maps/{i}/layer1_full.png").convert("RGB").crop((0, 0, 1002, 668))
    return im.resize((4008, 2672), Image.BILINEAR)


make_banner(make_icon())
versus(original(1429), art(1429), (1240, 1480, 2160, 2000), ("Original", "HD"), "1_original_vs_hd_goldshire")
versus(original(1453), art(1453), (1620, 1000, 3120, 1870), ("Original", "HD"), "2_original_vs_hd_stormwind")
versus(art(1429, "en_out"), art(1429), (1380, 860, 3560, 2180), ("English", "简体中文"), "3_english_vs_zhCN_elwynn-forest")
versus(art(1453, "en_out"), art(1453), (1500, 800, 3500, 2200), ("English", "简体中文"), "4_english_vs_zhCN_stormwind")
versus(art(1429, "un_out"), art(1429), (0, 0, 4008, 2672), ("战争迷雾：未探索", "已探索"), "5_fog_of_war")
MAPS = [(1429, "艾尔文森林", "elwynn-forest"),
        (1453, "暴风城", "stormwind"),
        (1438, "泰达希尔", "teldrassil"),
        (1434, "荆棘谷", "stranglethorn-vale"),
        (1432, "洛克莫丹", "loch-modan"),
        (1431, "暮色森林", "duskwood"),
        (2548, "河林", "riverglades"),
        (2521, "泽风岛", "zephras-isle"),
        (1414, "卡利姆多", "kalimdor"),
        (947, "艾泽拉斯", "azeroth")]
for n, (i, title, name) in enumerate(MAPS, 6):
    tag(art(i).resize((1920, 1280), Image.LANCZOS), title, 36 if i == 1431 else 48, 28, bottom=i == 1431).save(os.path.join(OUT, f"{n}_{name}.jpg"), quality=88)
