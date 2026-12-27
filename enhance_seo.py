#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""英文站站内 SEO 增强：实体化 TravelAgency、补服务目录、社交卡 alt、图片解码提示。"""
import json, re, os

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGES = ["index.html", "private-tour-guide.html", "zhujiajiao-water-town-tour.html",
         "driver-guide-car.html", "airport-transfer.html", "404.html"]

BASE = "https://myshanghaitourguide.cn"
LANGS = ["English", "Chinese", "Japanese", "Korean", "French", "Spanish", "German", "Russian"]
SERVICES = [
    "Private Shanghai tour with a licensed guide",
    "Museum tour with a licensed docent",
    "City walk in the former French Concession and the Bund",
    "Driver-guide with private car",
    "Airport transfer at Pudong and Hongqiao",
    "Custom Shanghai itinerary planning",
]

def upgrade_agency(d):
    d["@id"] = BASE + "/#travelagency"
    d["url"] = BASE + "/"
    d["image"] = [BASE + "/assets/og-card.png"]
    d["availableLanguage"] = LANGS
    d["contactPoint"] = {
        "@type": "ContactPoint",
        "telephone": "+86-136-1196-3990",
        "contactType": "customer service",
        "areaServed": "CN",
        "availableLanguage": LANGS,
    }
    d["hasOfferCatalog"] = {
        "@type": "OfferCatalog",
        "name": "Shanghai guided tour services",
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s}} for s in SERVICES
        ],
    }
    return d

def patch_page(page):
    p = os.path.join(ROOT, page)
    if not os.path.exists(p):
        return None
    html = open(p, encoding="utf-8").read()
    orig = html

    # 1) 结构化数据
    def fix_ld(m):
        try:
            d = json.loads(m.group(1))
        except Exception:
            return m.group(0)
        if isinstance(d, dict) and d.get("@type") == "TravelAgency":
            d = upgrade_agency(d)
        return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=1) + "\n</script>"

    html = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_ld, html, flags=re.S)

    # 2) 社交卡图片 alt（若缺）
    if "og:image:alt" not in html:
        html = html.replace(
            '<meta property="og:image:height" content="630">',
            '<meta property="og:image:height" content="630">\n'
            '<meta property="og:image:alt" content="Shanghai Compass Tours — licensed multilingual guides, private car and airport transfer in Shanghai">',
            1)
    if "twitter:image:alt" not in html:
        html = re.sub(r'(<meta name="twitter:image" content="[^"]+">)',
                      r'\1\n<meta name="twitter:image:alt" content="Shanghai Compass Tours — licensed multilingual guides in Shanghai">',
                      html, count=1)

    # 3) 懒加载图片补 decoding=async
    def add_decoding(m):
        tag = m.group(0)
        if 'decoding=' in tag:
            return tag
        return tag[:-1] + ' decoding="async">' if tag.endswith('>') else tag

    html = re.sub(r'<img\b[^>]*>', add_decoding, html)

    if html != orig:
        open(p, "w", encoding="utf-8").write(html)
        return True
    return False

for pg in PAGES:
    r = patch_page(pg)
    print(("已更新 " if r else "无变化 ") + pg)
