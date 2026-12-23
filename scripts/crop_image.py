#!/usr/bin/env python3
"""把题目页截图裁成「题目区」PNG（去掉页眉标题栏和页脚声明栏），供 markdown 引用。

用法: uv run python scripts/crop_image.py <BV号> [<BV号> ...]
输出: images/<BV号>.png
"""
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAMES = os.path.join(ROOT, "frames")
IMAGES = os.path.join(ROOT, "images")

# 版面比例：页眉到 ~8.5%，页脚声明从 ~87% 开始
TOP_RATIO = 0.085
BOTTOM_RATIO = 0.875


def crop(bv, scale=1.5):
    src = os.path.join(FRAMES, bv, "t105.jpg")
    if not os.path.exists(src):
        raise SystemExit(f"找不到 {src}")
    os.makedirs(IMAGES, exist_ok=True)
    im = Image.open(src).convert("RGB")
    w, h = im.size
    box = (0, int(h * TOP_RATIO), w, int(h * BOTTOM_RATIO))
    im = im.crop(box)
    if scale != 1:
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    dst = os.path.join(IMAGES, f"{bv}.png")
    im.save(dst, optimize=True)
    return dst


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("用法: uv run python scripts/crop_image.py <BV号> [<BV号> ...]")
    for bv in sys.argv[1:]:
        p = crop(bv)
        print("saved", p, Image.open(p).size)
