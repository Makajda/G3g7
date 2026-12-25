import math
import os
from PIL import Image, ImageDraw

def generate_enneagram_icon(size: int, output_path: str) -> None:
    scale = 4  # 4x суперсэмплинг для идеально ровных линий без лесенок
    s = size * scale

    bg_color = (3, 23, 61, 255)        # #03173d
    gold_light = (240, 200, 105, 255)  # Светлое золото (круг и узлы 3-6-9)
    gold_main = (212, 175, 55, 255)    # Классическое золото (треугольник)
    white_soft = (245, 247, 250, 235)  # Мягкий белый (гексада 1-4-2-8-5-7)

    img = Image.new("RGBA", (s, s), bg_color)
    draw = ImageDraw.Draw(img)

    cx, cy = s / 2, s / 2
    r = s * 0.36  # Безопасный радиус для maskable-иконок

    # Лёгкое радиальное свечение в центре для глубины
    for i in range(15, 0, -1):
        rr = r * (1.0 + i * 0.025)
        alpha = int(18 * (1 - i / 16))
        draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(20, 52, 115, alpha))

    # Координаты 9 вершин (9 строго наверху, далее по часовой стрелке через 40°)
    points = {}
    for p in range(1, 10):
        idx = 0 if p == 9 else p
        angle = math.radians(-90 + idx * 40)
        points[p] = (cx + r * math.cos(angle), cy + r * math.sin(angle))

    circle_w = max(2 * scale, int(s * 0.016))
    tri_w = max(2 * scale, int(s * 0.013))
    hex_w = max(2 * scale, int(s * 0.011))

    # 1. Круг
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=gold_light, width=circle_w)

    # 2. Гексада (1 - 4 - 2 - 8 - 5 - 7 - 1)
    hex_seq = [1, 4, 2, 8, 5, 7, 1]
    for i in range(len(hex_seq) - 1):
        draw.line([points[hex_seq[i]], points[hex_seq[i + 1]]], fill=white_soft, width=hex_w)

    # 3. Треугольник (9 - 3 - 6 - 9)
    tri_seq = [9, 3, 6, 9]
    for i in range(len(tri_seq) - 1):
        draw.line([points[tri_seq[i]], points[tri_seq[i + 1]]], fill=gold_main, width=tri_w)

    # 4. Точки в 9 вершинах
    node_r = s * 0.014
    for p in range(1, 10):
        px, py = points[p]
        fill_c = gold_light if p in (3, 6, 9) else white_soft
        draw.ellipse([px - node_r, py - node_r, px + node_r, py + node_r], fill=fill_c)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    final_img = img.resize((size, size), Image.Resampling.LANCZOS)
    final_img.save(output_path, "PNG")

if __name__ == "__main__":
    generate_enneagram_icon(512, "G3g7/wwwroot/icon-512.png")
    generate_enneagram_icon(192, "G3g7/wwwroot/icon-192.png")
    print("Готово: иконки сохранены в G3g7/wwwroot/")
