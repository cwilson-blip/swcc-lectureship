import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from common import plain_hero, donate_block
from data import SPEAKERS


def hub_page(depth=0):
    p = "../" * depth
    cards = ""
    for s in SPEAKERS:
        cards += f'''<a class="speaker-card" href="{p}speakers/{s['slug']}.html" style="color:inherit;">
          <img src="{p}{s['photo']}" alt="{s['name']}">
          <div class="speaker-card-body">
            <h4>{s['name']}</h4>
            <span class="speaker-card-role">{s['title'].split(',')[0]}</span>
            <p class="speaker-card-topic">{s['topic']}</p>
          </div>
        </a>'''
    body = f'''
{plain_hero("From the 88th Annual Lectureship &middot; 2025", "Speakers", "Preachers, professors, counselors and musicians from across the brotherhood, gathered for a week of study in the Psalms. The 2026 speaker lineup will be announced closer to the 89th Annual Lectureship.")}
<section class="on-surface">
  <div class="container">
    <div class="grid grid-4">{cards}</div>
  </div>
</section>
'''
    return body


def detail_page(s, depth=1):
    p = "../" * depth
    blurb_html = f'<p class="lede" style="margin-top:14px;">{s["blurb"]}</p>' if s.get("blurb") else ""
    bio_html = "".join(f"<p>{para}</p>" for para in s["bio"])
    tags = [t.strip() for t in s["topic"].split("·")] if s.get("topic") else []
    tags_html = "".join(f'<span class="tag">{t}</span>' for t in tags)
    body = f'''
<section class="page-hero-plain" style="padding-bottom:0;">
  <div class="container">
    <p class="eyebrow eyebrow-wine">Lectureship Speaker</p>
  </div>
</section>
<section class="on-surface" style="padding-top:24px;">
  <div class="container speaker-detail">
    <div>
      <div class="speaker-photo-frame">
        <img src="{p}{s['photo']}" alt="{s['name']}">
      </div>
      <div class="speaker-tags">{tags_html}</div>
    </div>
    <div class="speaker-bio">
      <h1>{s['name']}</h1>
      <p class="lede" style="margin-top:10px;">{s['title']}</p>
      {blurb_html}
      <div style="margin-top:24px;">{bio_html}</div>
    </div>
  </div>
</section>
<section class="on-dark">{donate_block(depth)}</section>
'''
    return body


def PAGES(depth=1):
    out = []
    for s in SPEAKERS:
        body = detail_page(s, depth)
        desc = s.get("blurb") or f"{s['name']} — {s['title']}"
        out.append((f"speakers/{s['slug']}.html", s["name"], desc, body))
    return out
