# Genera los íconos de la app (se ejecuta en GitHub Actions al publicar).
from PIL import Image, ImageDraw
import math

def icon(size, path, pad_ratio=0.14):
    S = size * 4
    im = Image.new("RGB", (S, S), (19, 52, 59))
    d = ImageDraw.Draw(im)
    cx = cy = S / 2
    r = S / 2 - S * pad_ratio
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(242, 193, 78))
    r2 = r * 0.86
    d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=(255, 255, 255))
    for i in range(12):
        a = math.radians(i * 30)
        l = r2 * (0.16 if i % 3 == 0 else 0.08)
        w = S * (0.022 if i % 3 == 0 else 0.012)
        x1, y1 = cx + math.sin(a) * r2 * 0.92, cy - math.cos(a) * r2 * 0.92
        x2, y2 = cx + math.sin(a) * (r2 * 0.92 - l), cy - math.cos(a) * (r2 * 0.92 - l)
        d.line([x1, y1, x2, y2], fill=(19, 52, 59), width=int(w))
    def hand(deg, length, width):
        a = math.radians(deg)
        d.line([cx, cy, cx + math.sin(a) * length, cy - math.cos(a) * length], fill=(19, 52, 59), width=int(width))
    hand(300, r2 * 0.5, S * 0.045)
    hand(60, r2 * 0.72, S * 0.03)
    k = S * 0.035
    d.ellipse([cx - k, cy - k, cx + k, cy + k], fill=(180, 54, 31))
    im.resize((size, size), Image.LANCZOS).save(path, optimize=True)

icon(192, "icon-192.png")
icon(512, "icon-512.png")
icon(512, "icon-maskable-512.png", 0.22)
icon(180, "apple-touch-icon.png")
