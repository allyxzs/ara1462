#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark premium glass, green neon #4ade80, Earth in
the centre with orbiting sentinels on rings, KPI cards on the side.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = (74, 222, 128)   # #4ade80
ACCENT2 = (34, 211, 238)


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = f"/usr/share/fonts/truetype/dejavu/{name}"
    return ImageFont.truetype(path, size) if os.path.exists(path) else ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (3, 15, 8))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(3 + int(8 * y / H), 15 + int(20 * y / H),
                                       8 + int(14 * y / H)))
    d.ellipse([760, -260, 1340, 300], fill=ACCENT + (48,))
    d.ellipse([-220, 460, 360, 940], fill=ACCENT2 + (36,))
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 255, 255, 18),
                        outline=(255, 255, 255, 45))
    d.text((72, 50), "ARA 1462 · Climate Satellites Atlas", font=font(25, True),
           fill=(235, 253, 245))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28,
                            fill=ACCENT if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True),
               fill=(5, 46, 22) if i == 0 else (220, 252, 231))
    d.text((52, 118), "Orbiting sentinels", font=font(34, True), fill=(240, 253, 244))
    # hero panel: Earth + orbit rings with sentinels
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255, 255, 255, 16),
                        outline=(255, 255, 255, 50), width=2)
    cx, cy = 374, 435
    rings = [(225, ACCENT, 0.5, ["GOES-16", "Himawari-9"]),
             (160, ACCENT2, -0.8, ["Sentinel-2", "Landsat 9"]),
             (102, (190, 242, 100), 1.3, ["ICESat-2"])]
    for r, col, speed, labels in rings:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (170,), width=2)
        for i, lab in enumerate(labels):
            ang = t * speed * math.tau + i * math.pi + r
            x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
            d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=col,
                      outline=(255, 255, 255), width=3)
            d.text((x + 16, y - 10), lab, font=font(17, True), fill=(187, 247, 208))
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=(22, 163, 74))
    d.ellipse([cx - 62, cy - 62, cx + 30, cy + 30], fill=(134, 239, 172, 120))
    d.ellipse([cx - 20, cy + 8, cx + 62, cy + 62], fill=(7, 89, 133, 150))
    # filter pills
    for i, lab in enumerate(["All", "Land", "Ocean", "Ice", "Weather"]):
        x = 732 + (i % 3) * 148
        y = 180 + (i // 3) * 56
        d.rounded_rectangle([x, y, x + 132, y + 42], 21,
                            fill=ACCENT if i == 0 else (74, 222, 128, 36),
                            outline=ACCENT + (200,))
        d.text((x + 18, y + 10), lab, font=font(18, True),
               fill=(5, 46, 22) if i == 0 else (209, 250, 229))
    cards = [("MISSIONS", "14"), ("VARIABLES", "7/7"), ("COVERAGE SCORE", "87.9")]
    for i, (lab, val) in enumerate(cards):
        y = 320 + i * 124
        d.rounded_rectangle([732, y, 1152, y + 106], 28, fill=(255, 255, 255, 18),
                            outline=(255, 255, 255, 45))
        d.text((762, y + 16), lab, font=font(18, True), fill=ACCENT)
        d.text((762, y + 44), val, font=font(38, True), fill=(255, 255, 255))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
