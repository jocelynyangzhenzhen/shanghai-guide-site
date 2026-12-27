#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""英文站图片瘦身：按显示宽度的 2 倍像素重采样 + 渐进式重压，并同步 HTML 的 width/height。
保守策略：不改文件名、不改路径、不改画面比例，因此布局与 CSS 规则不受影响。
"""
import os, re, io, sys
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGES = ["index.html", "private-tour-guide.html", "zhujiajiao-water-town-tour.html",
         "driver-guide-car.html", "airport-transfer.html", "404.html"]

def cap_for(path):
    p = path.replace("\\", "/")
    if p.endswith("qr.jpg"):            return 340   # CSS max-width:170px
    if "/guides/" in p:                 return 260   # CSS 88px 圆形头像
    if "/cars/" in p:                   return 900
    if "/services/" in p:               return 800   # grid 两列，约 330px 显示
    return 900

def reencode(path, cap):
    im = Image.open(path)
    im = im.convert("RGB")
    w, h = im.size
    if w > cap:
        nh = round(h * cap / w)
        im = im.resize((cap, nh), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=82, optimize=True, progressive=True)
    return buf.getvalue(), im.size

def main(apply=False):
    changed = {}
    total_before = total_after = 0
    for dirpath, _, files in os.walk(os.path.join(ROOT, "assets")):
        for f in files:
            if not f.lower().endswith((".jpg", ".jpeg")):
                continue
            full = os.path.join(dirpath, f)
            rel = os.path.relpath(full, ROOT).replace("\\", "/")
            before = os.path.getsize(full)
            data, size = reencode(full, cap_for(rel))
            total_before += before
            if len(data) < before * 0.95:
                total_after += len(data)
                changed[rel] = (before, len(data), Image.open(full).size, size)
                if apply:
                    with open(full, "wb") as fh:
                        fh.write(data)
            else:
                total_after += before
    for rel, (b, a, old, new) in sorted(changed.items()):
        print(f"{rel:34s} {b/1024:7.1f}KB -> {a/1024:6.1f}KB  {old} -> {new}")
    print(f"\n合计 {total_before/1024:.0f}KB -> {total_after/1024:.0f}KB  (省 {100-100*total_after/total_before:.0f}%)")
    if not apply:
        print("（预演，未写入）")
        return
    # 同步 HTML 的 width/height 属性
    for page in PAGES:
        p = os.path.join(ROOT, page)
        if not os.path.exists(p):
            continue
        html = open(p, encoding="utf-8").read()
        orig = html
        def fix(m):
            tag = m.group(0)
            src = re.search(r'src="(assets/[^"]+)"', tag)
            if not src or src.group(1) not in changed:
                return tag
            new = changed[src.group(1)][3]
            tag = re.sub(r'width="\d+"', f'width="{new[0]}"', tag, count=1)
            tag = re.sub(r'height="\d+"', f'height="{new[1]}"', tag, count=1)
            return tag
        html = re.sub(r"<img\b[^>]*>", fix, html)
        if html != orig:
            open(p, "w", encoding="utf-8").write(html)
            print("HTML 属性已同步:", page)

if __name__ == "__main__":
    main(apply="--apply" in sys.argv)
