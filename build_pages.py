#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成三张英文长尾落地页。复用现有子页样式与页头页脚，只换正文与 meta。
内容事实来源：国家移民管理局 240 小时过境免签公告；上海虹桥—苏州/杭州高铁运行时间与票价公开数据。
"""
import json, re, os

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://myshanghaitourguide.cn"
TPL = open(os.path.join(ROOT, "private-tour-guide.html"), encoding="utf-8").read()
IDX = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()

# 取已实体化的 TravelAgency 作为全站统一实体
AGENCY = None
for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', IDX, re.S):
    d = json.loads(m.group(1))
    if d.get("@type") == "TravelAgency":
        AGENCY = d
        break
assert AGENCY, "未找到 TravelAgency"

PAGES = []

# ============ 页 1：过境免签中转游 ============
PAGES.append(dict(
    slug="shanghai-layover-tour",
    label="Layover Tour",
    title="Shanghai Layover Tour | Pudong &amp; Hongqiao Connections",
    desc="Private Shanghai layover tours from Pudong (PVG) or Hongqiao (SHA) with a licensed English guide, for 4-12 hour connections and visa-free transit.",
    photo=("assets/services/airport.jpg", 800, 516, "Airport transfer fleet"),
    h1="Shanghai Layover Tour<br>Pudong &amp; Hongqiao",
    sub="A licensed guide and a private car between flights",
    sub2="Plans sized to your connection · 4 to 12 hours · 8 languages · airport pickup included on request",
    tags=["Layover", "PVG", "SHA", "Private Car", "Visa-Free Transit", "Half Day"],
    sections=[
        ("Who a layover tour suits", "Layover",
         "A layover tour only works when the clock allows it. We plan backwards from your departure time, not forwards from your arrival.",
         [("feat", h, p) for h, p in [
             ("6 to 8 hour connection", "Enough for the Bund, Yuyuan Garden and a meal, with a buffer back at the airport."),
             ("10 hours or more", "A half day in the city, a museum, or a run out to Zhujiajiao water town."),
             ("Arriving early morning", "The city is quiet at 7am, which is the best hour for the Bund promenade."),
             ("Late night departure", "We finish two and a half to three hours before your flight, never later."),
         ]]),
        ("Visa-free transit, in plain terms", "Entry Rules",
         "China's 240-hour visa-free transit is what makes a long connection useful. The rules below come from the National Immigration Administration.",
         [("faq", q, a) for q, a in [
             ("Who can use 240-hour visa-free transit?", "Travellers from 57 countries, including the United States, Canada, the United Kingdom, Australia, Japan, South Korea, Singapore and most of the EU, can enter without a visa when transiting to a third country or region."),
             ("Which airports count?", "Entry is allowed at 65 open ports across 24 provinces and regions. In Shanghai these include Pudong International Airport, Hongqiao International Airport and the Shanghai sea passenger terminal."),
             ("How long can I stay?", "Up to 240 hours, about ten days, counted from midnight of the day after entry. Tourism, business, visits and family visits are allowed."),
             ("What do I need at the border?", "A passport valid for at least three months and a confirmed onward ticket with a set date and seat to a third country or region. Work, study and news reporting need a visa obtained in advance."),
             ("Is the final decision mine to make?", "No. The border inspection authority decides at the port of entry. We can plan the day, but we cannot guarantee entry."),
         ]]),
        ("Three plans we run most often", "Sample Plans",
         "Times are door to door from the airport and back. Your guide adjusts the route on the day.",
         [("route", tag, h, p, t) for tag, h, p, t in [
             ("4-5 hrs", "Bund and Lujiazui", "Riverside walk, colonial architecture, then the ferry across the Huangpu for the skyline.", "4 to 5 hrs"),
             ("6-8 hrs", "Old City, Bund, French Concession", "Yuyuan Garden, the Bund, then Wukang Road for shikumen lanes and coffee.", "6 to 8 hrs"),
             ("10 hrs +", "Water town or museum", "Zhujiajiao canals by boat, or Shanghai Museum with a licensed docent, plus a proper lunch.", "10 hrs +"),
         ]]),
        ("Getting in and out of the airport", "Logistics",
         "Both airports sit on metro lines and Pudong also has the maglev. A car with a driver waiting is usually the difference between a calm day and a rushed one.",
         [("feat", h, p) for h, p in [
             ("Pudong (PVG)", "East of the city, in Pudong. The maglev and metro both reach it; a private car is simplest with luggage."),
             ("Hongqiao (SHA)", "West of the city, in Changning, and closer to downtown than Pudong."),
             ("Luggage", "Left-luggage counters and our car both work. We usually keep bags in the vehicle."),
             ("Check-in buffer", "We return you two and a half to three hours before departure, more for international long-haul."),
         ]]),
    ],
    faqs=[
        ("How short can a layover be and still work?", "Five hours is the practical floor for a city stop, and even then only with a car waiting. Under four hours we suggest staying inside the airport."),
        ("Do you meet me inside the terminal?", "Yes. Your guide waits in the arrivals hall with a name board and takes you to the car."),
        ("Can you store luggage?", "We keep bags in the car while you walk. Airport left-luggage counters are the alternative if you prefer to travel light."),
        ("What does a layover tour cost?", "It depends on how many hours you have, how many people travel, the language and the vehicle. Send your flight numbers and we quote the same day."),
        ("Can you handle a family with children?", "Yes. Child seats are arranged on request, and we shorten walking sections for young children."),
    ],
    related=[("/suzhou-hangzhou-day-trip", "Suzhou and Hangzhou day trips"), ("/airport-transfer", "Airport transfer only"), ("/private-tour-guide", "Private tours and city walks")],
))

# ============ 页 2：苏杭高铁一日游 ============
PAGES.append(dict(
    slug="suzhou-hangzhou-day-trip",
    label="Suzhou &amp; Hangzhou",
    title="Suzhou and Hangzhou Day Trip from Shanghai by Train",
    desc="Day trips from Shanghai to Suzhou and Hangzhou by high-speed train with a licensed guide: fastest trains, stations, fares, gardens, canals and West Lake.",
    h1="Suzhou and Hangzhou<br>Day Trip from Shanghai",
    sub="High-speed train out in the morning, back by dinner",
    sub2="Shanghai Hongqiao departures · licensed guide with you all day · gardens, canals, West Lake and tea",
    tags=["Day Trip", "Suzhou", "Hangzhou", "High-Speed Train", "Gardens", "West Lake"],
    sections=[
        ("The train is the whole trick", "Getting There",
         "Both cities sit on the Shanghai high-speed network, so the journey is shorter than the drive to the airport. Timings below are the fastest published runs and ordinary departures; always check 12306 before booking.",
         [("route", tag, h, p, t) for tag, h, p, t in [
             ("Suzhou", "Shanghai Hongqiao to Suzhou North", "The fastest run on the Beijing-Shanghai line. Suzhou North sits north of the old town, so add a taxi or metro hop.", "about 21-25 min"),
             ("Suzhou", "Shanghai Hongqiao to Suzhou Station", "Suzhou Station is on the north edge of the old town, the closest station to the gardens and Pingjiang Road.", "about 25 min, most 25-40 min"),
             ("Hangzhou", "Shanghai Hongqiao to Hangzhou East", "Most departures run under an hour. Hangzhou East connects to the metro for West Lake.", "about 43-45 min fastest, most 45-60 min"),
             ("Fares", "Second class, one way", "Suzhou runs roughly 31 to 46 yuan; Hangzhou starts around 73 yuan. Prices move with train type and date.", "from about ¥31 / ¥73"),
         ]]),
        ("Suzhou: gardens, canals, a slower morning", "Suzhou",
         "Suzhou rewards an early start. The classical gardens open while the lanes are still empty, and the guided walk explains what you are looking at rather than just naming it.",
         [("feat", h, p) for h, p in [
             ("Humble Administrator's Garden", "The largest classical garden in the city and the clearest introduction to Suzhou garden design."),
             ("Tiger Hill", "A leaning pagoda, a sword pool and a very old story. Best early, before tour groups."),
             ("Pingjiang Road", "A canal lane of white walls and dark tiles. Good for a slow walk and a bowl of noodles."),
             ("Shantang Street", "Canals on both sides, boats, and less polished than Pingjiang. Good for photographs."),
         ]]),
        ("Hangzhou: West Lake on foot", "Hangzhou",
         "West Lake is a walk, not a checklist. We keep the day to one shore plus one hill, so the pace stays human.",
         [("feat", h, p) for h, p in [
             ("West Lake shoreline", "Su Causeway and Bai Causeway on foot, with a boat crossing when the weather is kind."),
             ("Lingyin Temple", "One of the oldest Buddhist temples in the region, set against carved grottoes."),
             ("Longjing tea village", "Tea fields on the hillside and a tasting with the grower, not a gift shop."),
             ("Metro from Hangzhou East", "Line 1 runs towards the lake area in roughly twenty minutes."),
         ]]),
        ("How we run the day", "Our Setup",
         "You meet your guide at Shanghai Hongqiao, travel together, and come back on a train we have already timed against your evening.",
         [("feat", h, p) for h, p in [
             ("Tickets", "We help you book the right trains and stations, and keep buffer between trains and sightseeing."),
             ("Guide all day", "The same licensed guide stays with you from Hongqiao to Hongqiao, in your language."),
             ("Lunch", "Local restaurants, ordered by your guide. Tell us about allergies before the day."),
             ("Return time", "We aim to have you back in Shanghai by early evening unless you ask for a later train."),
         ]]),
    ],
    faqs=[
        ("Can I do both Suzhou and Hangzhou in one day?", "No, not properly. Each city needs a full day. Doing both in one day means spending most of it on trains."),
        ("Do I need to book train tickets myself?", "You can, or we can help. Passports are needed for booking, and seats on popular morning trains sell out."),
        ("Which Suzhou station should I use?", "Suzhou Station is closest to the old town and gardens. Suzhou North is faster to reach but further from the sights."),
        ("Is a guide needed if I already know the city?", "A guide earns the day on the details: garden symbolism, temple history, and a route that avoids the worst crowds."),
        ("Are tickets and meals included?", "We quote them together with the guiding service, so you see one number instead of a list of extras."),
    ],
    related=[("/zhujiajiao-water-town-tour", "Zhujiajiao water town, closer to Shanghai"), ("/private-tour-guide", "Private tours inside Shanghai"), ("/shanghai-layover-tour", "Layover tours")],
))

# ============ 页 3：导服费用说明 ============
PAGES.append(dict(
    slug="shanghai-tour-guide-cost",
    label="Guide Cost",
    title="What a Private Shanghai Tour Guide Costs",
    desc="How private Shanghai tour guide pricing works: language, hours, group size, vehicle and inclusions. No fixed daily rate, every tour quoted individually.",
    photo=("assets/services/plan.jpg", 800, 533, "Planning a custom Shanghai itinerary"),
    h1="What a Private<br>Shanghai Tour Guide Costs",
    sub="No fixed daily rate. One quote built around your day",
    sub2="Language · hours · group size · vehicle · tickets and meals · explained before you commit",
    tags=["Pricing", "Quote", "Licensed Guide", "Private Car", "Transparent"],
    sections=[
        ("Five things decide the number", "Cost Factors",
         "A guide who quotes one flat daily rate either overcharges easy days or cuts corners on hard ones. We price the actual day.",
         [("feat", h, p) for h, p in [
             ("Language", "English, Japanese, Korean, French, Spanish, German and Russian guides are all available, and rare languages cost more to hold for a date."),
             ("Hours", "A four-hour city walk and a twelve-hour day with a car are different jobs. Overtime is agreed before the day, not after."),
             ("Group size", "Two to ten people travel comfortably. Larger groups need a bigger vehicle and sometimes a second guide."),
             ("Vehicle", "Walking, a sedan, an MPV or a Coaster bus. Parking and fuel are part of the quote when a car is included."),
             ("Inclusions", "Museum tickets, a boat, a meal, an airport pickup. We either include them in one number or list them, never bury them."),
         ]]),
        ("Why we do not publish a price list", "Our Approach",
         "Published daily rates invite the wrong comparison. Two quotes that look the same often differ on what happens at the museum ticket window or on a rainy Tuesday in August.",
         [("faq", q, a) for q, a in [
             ("Can I get a price without giving details?", "We can give a range, but the useful number needs dates, hours, group size and language. That takes one message."),
             ("Do you charge extra for tickets?", "Tickets are either included in the quoted number or listed separately, and you always see which before you agree."),
             ("Is a deposit required?", "Ask when you request the quote. Terms depend on the date, the size of the group and how far ahead you book."),
             ("Why is a licensed guide worth more?", "A licensed guide can enter sites and explain them, handles ticketing queues, and is accountable to a regulator. Cheap guiding usually means neither."),
         ]]),
        ("One message is enough to start", "Next Step",
         "Send these five details and the quote comes back the same day, in writing.",
         [("feat", h, p) for h, p in [
             ("Dates and hours", "Which day, and roughly which hours. A start time is enough to begin."),
             ("How many people", "Adults and children, with ages for the children."),
             ("Language", "Which language the commentary should be in."),
             ("Pickup point", "Hotel, airport, cruise terminal or a street corner."),
         ]]),
    ],
    faqs=[
        ("How much is a half day with an English speaking guide?", "It depends on the date and the group. Send the date, hours and headcount and you get a firm number, usually the same day."),
        ("Are meals included?", "Not by default. Your guide recommends and orders, and we can fold meals into the quote if you prefer one total."),
        ("Can you hold a date before I decide?", "Yes, we can hold a date briefly while you confirm flights. Ask us and we will say how long the hold lasts."),
        ("Do you work with travel agents?", "Yes, we take agent and concierge bookings and quote net rates on request."),
    ],
    related=[("/private-tour-guide", "Private tours and city walks"), ("/driver-guide-car", "Driver-guide and private car"), ("/airport-transfer", "Airport transfer")],
))


def head_for(p):
    h = TPL
    h = re.sub(r"<title>.*?</title>", "<title>%s</title>" % p["title"], h, flags=re.S)
    h = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % p["desc"], h, count=1)
    h = re.sub(r'<meta name="keywords" content="[^"]*">', "", h, count=1)
    url = "%s/%s" % (BASE, p["slug"])
    h = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, h, count=1)
    h = re.sub(r'<link rel="alternate" hreflang="en" href="[^"]*">',
               '<link rel="alternate" hreflang="en" href="%s">' % url, h, count=1)
    h = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">',
               '<link rel="alternate" hreflang="x-default" href="%s">' % url, h, count=1)
    for prop in ("og:title", "twitter:title"):
        h = re.sub(r'<(meta (?:property|name)="%s" content=")[^"]*(">)' % re.escape(prop),
                   lambda m: m.group(1) + p["h1"].replace("<br>", " ") + m.group(2), h)
    for prop in ("og:description", "twitter:description"):
        h = re.sub(r'<(meta (?:property|name)="%s" content=")[^"]*(">)' % re.escape(prop),
                   lambda m: m.group(1) + p["desc"] + m.group(2), h)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, h, count=1)
    if "og:image:alt" not in h:
        h = h.replace('<meta property="og:image:height" content="630">',
                      '<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="%s">' % p["h1"].replace("<br>", " "), 1)
    if "twitter:image:alt" not in h:
        h = re.sub(r'(<meta name="twitter:image" content="[^"]+">)',
                   r'\1\n<meta name="twitter:image:alt" content="%s">' % p["h1"].replace("<br>", " "), h, count=1)
    # 去掉模板原有 JSON-LD，稍后统一插入
    h = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", h, flags=re.S)
    ld = [
        AGENCY,
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
             {"@type": "ListItem", "position": 2, "name": re.sub(r"&amp;", "and", p["label"]), "item": url}]},
    ]
    blocks = "".join('<script type="application/ld+json">\n%s\n</script>\n' % json.dumps(x, ensure_ascii=False, indent=1) for x in ld)
    return h.replace("</head>", blocks + "</head>")


def block(kind, *a):
    if kind == "feat":
        h, p = a
        return '<div class="feat"><h3>%s</h3><p>%s</p></div>' % (h, p)
    if kind == "route":
        tag, h, p, t = a
        return '<div class="route"><span class="r-tag">%s</span><h3>%s</h3><p>%s</p><div class="time">%s</div></div>' % (tag, h, p, t)
    if kind == "faq":
        q, ans = a
        return '<details class="faq"><summary>%s</summary><div class="a">%s</div></details>' % (q, ans)
    raise ValueError(kind)


def body_for(p):
    hero = '''<section class="hero" id="top">
  <div class="wrap">
    <h1 class="h1">%s</h1>
    <p class="sub">%s</p>
    <p class="sub2">%s</p>
    <div class="tags">%s</div>
    <div class="contact-grid">
      <a class="call-card" href="tel:+8613611963990" aria-label="Tap to call +8613611963990">
        <svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.12.96.37 1.9.73 2.78a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.11-.45c.88.36 1.82.61 2.78.73A2 2 0 0 1 22 16.92z"/></svg>
        <span class="lbl">Tap to call now</span>
        <span class="num">+86 136 1196 3990</span>
        <span class="tip">Call or WeChat, same line</span>
      </a>
      <div class="qr-card" id="wechat">
        <img width="340" height="505" loading="eager" src="assets/qr.jpg" alt="WeChat QR code — add Jocelyn Yang to book" decoding="async">
        <span class="qr-t">Scan to add on WeChat</span>
        <span class="qr-s">Instant booking &amp; quotes</span>
      </div>
    </div>
  </div>
</section>''' % (p["h1"], p["sub"], p["sub2"], "".join("<i>%s</i>" % t for t in p["tags"]))

    out = [hero]
    for idx, (title, kicker, lead, items) in enumerate(p["sections"]):
        grids = "feat-grid" if items[0][0] == "feat" else ("route-grid" if items[0][0] == "route" else "")
        inner = "".join(block(*it) for it in items)
        if grids:
            inner = '<div class="%s">%s</div>' % (grids, inner)
        photo_html = ""
        if idx == 0 and p.get("photo"):
            src, w, h, alt = p["photo"]
            photo_html = ('<img class="photo" src="%s" width="%s" height="%s" loading="lazy" '
                          'alt="%s" decoding="async">\n    ' % (src, w, h, alt))
        body_inner = photo_html + inner
        out.append('''<section>
  <div class="wrap">
    <div class="sec-head">
      <div class="en">%s</div>
      <h2>%s</h2>
      <p>%s</p>
    </div>
    %s
  </div>
</section>''' % (kicker, title, lead, body_inner))

    faq_inner = "".join(block("faq", q, a) for q, a in p["faqs"])
    out.append('''<section id="faq">
  <div class="wrap">
    <div class="sec-head">
      <div class="en">FAQ</div>
      <h2>Frequently Asked Questions</h2>
      <p>Short answers to what people ask most</p>
    </div>
    %s
  </div>
</section>''' % faq_inner)

    rel = " · ".join('<a href="%s">%s</a>' % (u, t) for u, t in p["related"])
    out.append('''<section>
  <div class="wrap">
    <div class="sec-head">
      <div class="en">Related</div>
      <h2>Other Ways We Help</h2>
    </div>
    <p class="note">%s</p>
  </div>
</section>''' % rel)
    return "".join(out)


def build():
    for p in PAGES:
        h = head_for(p)
        h = re.sub(r'<link rel="alternate" hreflang="zh-CN" href="[^"]*">',
                   '<link rel="alternate" hreflang="zh-CN" href="https://shanghaidaoyou.cn/">', h)
        start = h.index('<section class="hero"')
        hero_end = h.index("</section>", h.index('<div class="qr-card"')) + len("</section>")
        # hero 结束位置应为首个 </section>（hero 内无嵌套 section）
        hero_end = h.index("</section>", start) + len("</section>")
        foot = h.index('<footer class="footer">')
        new_body = body_for(p)
        h = h[:start] + new_body + h[hero_end:foot] if False else h[:start] + new_body + h[hero_end:]
        # 修正：把 hero 后的旧正文删掉，保留页脚
        h = head_for(p)
        start = h.index('<section class="hero"')
        hero_end = h.index("</section>", start) + len("</section>")
        foot = h.index('<footer class="footer">')
        h = h[:start] + new_body + h[foot:]
        open(os.path.join(ROOT, p["slug"] + ".html"), "w", encoding="utf-8").write(h)
        print("已生成", p["slug"] + ".html", len(h), "字节")


if __name__ == "__main__":
    build()
