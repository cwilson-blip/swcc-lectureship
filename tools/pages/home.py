import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from common import donate_block, REGISTER_URL, TICKET_TAILOR_URL
from data import SPEAKERS

IMG = "assets/images/"

WEEK_AT_A_GLANCE = [
    ("SAT", "Nov 22", "Lectureship Musical &amp; Coronation", "events/musical.html"),
    ("SUN", "Nov 23", "Founder's Day", "events/founders-day.html"),
    ("MON", "Nov 24", "Opening Sessions &amp; Ladies Program", "ladies.html"),
    ("TUE", "Nov 25", "Homecoming Basketball", "events/basketball-homecoming.html"),
    ("WED", "Nov 26", "Golden Voices II &amp; Closing Session", "schedule.html"),
]

# NOTE: the 89th Annual Lectureship (Nov 21–24, 2026, "A Change Is Going to
# Come" — A Study from Exodus) is the upcoming edition per the current Save
# the Date flyer. The rich day-by-day program below is preserved from the
# 88th Annual Lectureship (November 2025) — the fullest schedule/speaker
# data available — and is framed throughout as last year's program rather
# than asserted as this year's confirmed schedule.


def page():
    featured = SPEAKERS[:8]
    speaker_cards = "".join(f'''<a class="speaker-card" href="speakers/{s['slug']}.html" style="color:inherit;">
      <img src="{s['photo']}" alt="{s['name']}">
      <div class="speaker-card-body">
        <h4>{s['name']}</h4>
        <span class="speaker-card-role">{s['title'].split(',')[0]}</span>
      </div>
    </a>''' for s in featured)

    week_html = "".join(f'''<a class="entry" href="{href}" style="text-decoration:none;">
      <div class="entry-time">{d}<br>{date}</div>
      <div class="entry-title">{label}</div>
    </a>''' for d, date, label, href in WEEK_AT_A_GLANCE)

    events_preview = [
        ("Founder's Day", "Sun, Nov 23 &middot; 2:30pm", IMG + "0775cf_9d39be321e4a4237b9c7d2d5143932d0~mv2.jpg", "events/founders-day.html"),
        ("Lectureship Musical", "Sat, Nov 22 &middot; 5:00pm", IMG + "82aa45_d7d95655d4054952b2c95725c0259cb6~mv2.png", "events/musical.html"),
        ("Alumni Weekend", "Nov 21&ndash;23", IMG + "82aa45_b316c8021c0a4dbfb71a042448393522~mv2.png", "events/alumni-weekend.html"),
    ]
    events_html = "".join(f'''<a class="event-card" href="{href}" style="color:inherit;">
      <img src="{img}" alt="{t}">
      <div class="event-card-body">
        <span class="event-card-when">{when}</span>
        <h3>{t}</h3>
        <span class="event-card-cta">View Details &rarr;</span>
      </div>
    </a>''' for t, when, img, href in events_preview)

    return f'''
<section class="event-hero">
  <div class="container event-hero-grid">
    <div class="event-hero-copy">
      <p class="eyebrow eyebrow-invert">89th Annual Lectureship &middot; Save the Date</p>
      <h1>A Change Is<br>Going to Come</h1>
      <p class="lede">A study from Exodus. Join Southwestern Christian College for a week of preaching, worship, and fellowship in Terrell, Texas.</p>
      <p class="event-hero-dates">SATURDAY&ndash;TUESDAY &middot; NOVEMBER 21&ndash;24, 2026</p>
      <div class="event-hero-actions">
        <a class="btn btn-brass" href="{REGISTER_URL}" target="_blank" rel="noopener">Register Now</a>
        <a class="btn btn-outline-light" href="#last-year">See Last Year's Lectureship</a>
      </div>
    </div>
    <div class="event-hero-art">
      <img src="{IMG}82aa45_e2fab67c057e4c8fab7a1cb5c2219275~mv2.png" alt="89th Annual SwCC Lectureship — Save the Date, November 21–24, 2026, A Change Is Going to Come, A Study from Exodus">
      <div class="event-hero-ticket">
        Reserved auditorium seating &middot; <a href="{TICKET_TAILOR_URL}" target="_blank" rel="noopener" style="text-decoration:underline; color:var(--wine);">Purchase a seat &rarr;</a>
      </div>
    </div>
  </div>
</section>

<section class="on-surface" id="last-year">
  <div class="section-head">
    <p class="eyebrow">88th Annual Lectureship &middot; November 2025</p>
    <h2>What a week of Lectureship looks like</h2>
    <p class="lede" style="margin-top:14px;">The full 2026 schedule is still being finalized. Here's the day-by-day program, speaker roster, and events from last year's 88th Annual Lectureship &mdash; &ldquo;This Is My Story, This Is My Song,&rdquo; a study from the Psalms &mdash; as a preview of what to expect.</p>
  </div>
  <div class="program">{week_html}</div>
</section>

<section class="on-dark">
  <div class="section-head">
    <p class="eyebrow eyebrow-invert">Speakers &middot; 2025</p>
    <h2>A brotherhood of preachers, scholars &amp; musicians</h2>
  </div>
  <div class="grid grid-4">{speaker_cards}</div>
  <div style="text-align:center; margin-top:36px;">
    <a class="btn btn-outline-light" href="speakers.html">View All Speakers</a>
  </div>
</section>

<section class="on-surface">
  <div class="section-head">
    <p class="eyebrow">Featured Events &middot; 2025</p>
    <h2>Last year's centerpieces</h2>
  </div>
  <div class="grid grid-3">{events_html}</div>
  <div style="text-align:center; margin-top:36px;">
    <a class="btn btn-outline-dark" href="events.html">View All Events</a>
  </div>
</section>

<section class="on-wine">
  <div class="container">
    <div class="grid grid-2" style="align-items:center;">
      <div>
        <p class="eyebrow eyebrow-invert">Ladies &amp; BAWS</p>
        <h2>Two programs built for the sisters of the brotherhood</h2>
        <p style="margin-top:6px; color:rgba(255,255,255,0.6); font-size:0.85rem;">Shown: the 2025 Ladies Program &mdash; 2026 details coming soon.</p>
        <p style="margin-top:14px;">The Ladies Program and the Bowser Association of Women (BAWS) weekend run alongside the main Lectureship &mdash; counseling, fellowship, and a banquet built just for them.</p>
        <div class="row-gap" style="margin-top:22px;">
          <a class="btn btn-outline-light" href="ladies.html">Ladies Program</a>
          <a class="btn btn-outline-light" href="baws.html">BAWS Weekend</a>
        </div>
      </div>
      <img src="{IMG}82aa45_20b1dde4fee148eaaa84248cf2863a26~mv2.jpg" alt="2025 Ladies Program" style="border-radius:var(--radius-md); box-shadow:var(--shadow-card);">
    </div>
  </div>
</section>

<section class="on-surface">
  <div class="container">
    <div class="grid grid-2" style="align-items:center;">
      <img src="{IMG}82aa45_17d3ee67e6e74e1982abfac9104aa2db~mv2.jpg" alt="SwCC Lectureship Auditorium Seating Chart" style="border-radius:var(--radius-md); box-shadow:var(--shadow-card);">
      <div>
        <p class="eyebrow">Purchase a Seat</p>
        <h2>Reserve your seat in the auditorium</h2>
        <p style="margin-top:14px;">Choose your exact seat for the week's main sessions through Ticket Tailor &mdash; see the chart, pick your row, and reserve online.</p>
        <a class="btn btn-wine" href="{TICKET_TAILOR_URL}" target="_blank" rel="noopener" style="margin-top:20px;">Purchase Seats &rarr;</a>
      </div>
    </div>
  </div>
</section>

<section class="on-dark">{donate_block(0)}</section>
'''
