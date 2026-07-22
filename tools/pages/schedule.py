import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from common import plain_hero, donate_block
from data import SPEAKER_BY_SLUG

# (name, slug-or-None)
_LINK = {
    "Dr. Jeff Caruthers": "jefferson-caruthers",
    "Dr. Jefferson R. Caruthers, Jr.": "jefferson-caruthers",
    "Dr. John Dansby": "dr-john-h-dansby",
    "Wesley T. Leonard": "wesley-t-leonard",
}


def _link_name(name, depth):
    slug = _LINK.get(name)
    if not slug:
        return name
    p = "../" * depth
    return f'<a class="entry-link" href="{p}speakers/{slug}.html">{name}</a>'


def _entry(time, title, meta="", scripture=""):
    meta_html = f'<span class="entry-meta">{meta}</span>' if meta else ""
    scripture_html = f'<span class="entry-scripture">{scripture}</span>' if scripture else ""
    return f'''<div class="entry">
    <div class="entry-time">{time}</div>
    <div><div class="entry-title">{title}</div>{meta_html}{scripture_html}</div>
  </div>'''


def _group(label):
    return f'<div class="session-group-label">{label}</div>'


def build(depth=0):
    L = lambda n: _link_name(n, depth)
    days = []

    days.append(("Saturday", "November 22, 2025", [
        (None, [
            _entry("10:00am&ndash;12:00pm", "Annual Alumni Meeting", "Evans Foundational Arts Building &middot; Annual Dues &ndash; $25"),
            _entry("1:00&ndash;3:00pm", "SwCC Women's Basketball Game", "White Out Game &ndash; Wear White &middot; G.P. Bowser Memorial Gymnasium &middot; $5"),
            _entry("2:00&ndash;4:00pm", "Alumni Chorus Practice", "Graham Kennedy Farmer Performing Art Center"),
            _entry("5:00&ndash;8:00pm", "88th SwCC Lectureship Musical", "Graham Kennedy Farmer Performing Art Center &middot; Free Entry"),
            _entry("8:30&ndash;9:30pm", "Mr. &amp; Ms. Southwestern Coronation", "Ben Foster, Jr. Memorial Chapel"),
        ]),
    ]))

    days.append(("Sunday", "November 23, 2025", [
        (None, [
            _entry("10:30am&ndash;12:00pm", "Sunday Morning Worship Service", f"Speaker &ndash; {L('Derren Smith')} &middot; Ben Foster, Jr. Memorial Chapel"),
            _entry("2:30&ndash;4:30pm", "Founder's Day", f"Founder's Day Address &ndash; {L('Dr. Harold Redd')}"),
            _entry("5:00&ndash;6:30pm", "Founder's Day Reception", "Dining Hall"),
            _entry("6:30&ndash;8:00pm", "Sunday Evening Worship Service", f"Musical Prelude &middot; Speaker &ndash; {L('Shane Mushonga')} &middot; Graham Kennedy Farmer Performing Art Center"),
        ]),
    ]))

    days.append(("Monday", "November 24, 2025", [
        ("Morning Activities", [
            _entry("8:00&ndash;9:30am", "Breakfast", "Dining Hall &middot; Open for a Fee"),
            _entry("8:00am&ndash;12:00pm", "Ladies Program", "Ben Foster, Jr. Memorial Chapel &middot; Evans Foundational Arts Building"),
            _entry("8:45&ndash;9:45am", "How to Study the Bible Workshop", f"{L('Dean Justin Felder')} &middot; Learning Center"),
            _entry("9:00&ndash;11:30am", "Registration", "Learning Center"),
        ]),
        ("Opening Morning Session", [
            _entry("10:00am&ndash;12:00pm", "Workshop: Biblical Perspectives on the Psalms", f"{L('Dr. Femi Adeyemi')} &middot; Speaker &ndash; {L('Andrew Braxter')} &middot; Learning Center"),
            _entry("12:00&ndash;1:30pm", "Lunch on Your Own", "Dining Hall &middot; Open for a Fee"),
        ]),
        ("Afternoon Session", [
            _entry("1:30&ndash;3:00pm", "Church &amp; Social Engagement Workshop", f"{L('Vince Ford')} &middot; &ldquo;Building Inroads: The Church, Community and Justice&rdquo;"),
            _entry("2:00&ndash;3:00pm", "Praise &amp; Worship Workshop", f"{L('Kenny Collins')} &middot; &ldquo;The Function of a Music Ministry&rdquo;"),
            _entry("1:30&ndash;3:30pm", "Workshop &amp; Panel Discussion", f"{L('Robert Gardenhire')} &middot; &ldquo;The Winds of Change&rdquo; &mdash; {L('Dr. Billy Curl')}, {L('Dr. John Dansby')}, {L('Dr. Harold Redd')}, {L('Dr. Jeff Caruthers')}, {L('Dr. David Lane')} &middot; Learning Center"),
            _entry("3:30&ndash;4:30pm", "Marriage &amp; Family Workshop", f"{L('Wesley T. Leonard')} &amp; {L('Dr. Cleavon Matthews')} &middot; &ldquo;The Blessings and Burdens of Family&rdquo;"),
            _entry("3:30&ndash;4:30pm", "Church &amp; Finance Workshop", f"{L('Dr. John Dansby')} &middot; &ldquo;Breakthrough Financial Management&rdquo;"),
            _entry("4:00&ndash;5:30pm", "BAWS Planning Meeting", "Presidential Suite &ndash; Blue Room"),
            _entry("5:30&ndash;6:45pm", "Dinner on Your Own", "Dining Hall &middot; Open for a Fee"),
        ]),
        ("Monday Evening &middot; 7:00&ndash;9:00pm", [
            _entry("7:00&ndash;9:00pm", "Evening Session", f"Speaker &ndash; {L('Vincent Ford')} &middot; Speaker &ndash; {L('James Glenn')} &middot; Speaker &ndash; {L('Dr. Richard Price')} &middot; Announcements &amp; Prayer &middot; Graham Kennedy Farmer Performing Art Center"),
        ]),
    ]))

    days.append(("Tuesday", "November 25, 2025", [
        ("Morning Activities", [
            _entry("8:00&ndash;9:30am", "Breakfast", "Dining Hall &middot; Open for a Fee"),
            _entry("8:45&ndash;9:45am", "How to Study the Bible Workshop", f"{L('Dean Justin Felder')} &middot; Learning Center"),
            _entry("9:00am&ndash;12:00pm", "Registration", "Learning Center"),
            _entry("10:00am&ndash;12:00pm", "Workshops", f"{L('Dr. Ben Foster')} &middot; Speaker &ndash; {L('Michael Williams')} &middot; Learning Center"),
            _entry("12:00&ndash;1:30pm", "J.S. Winston Sound Doctrine Honorary Reception", "Dining Hall"),
            _entry("12:00&ndash;1:30pm", "Lunch on Your Own", "Presidential Suite &ndash; Blue Room &middot; Open for a Fee"),
        ]),
        ("Afternoon Session", [
            _entry("2:00&ndash;3:00pm", "Praise &amp; Worship Workshop", f"{L('Harold Robinson')} &middot; &ldquo;Whatchamacallit &mdash; Song Leader, Worship Leader, Music Ministry?&rdquo;"),
            _entry("2:00&ndash;3:00pm", "Church &amp; Social Engagement Workshop", f"{L('Sammy L. Berry')} &middot; &ldquo;The Church and Social Engagement&rdquo;"),
            _entry("1:30&ndash;4:00pm", "Workshop &amp; Panel Discussion", f"{L('Vincent Ford')} &middot; &ldquo;Building Anti-Violent and Community-Focused Ministries&rdquo; &middot; &ldquo;After Botham&rdquo; Book Talk &amp; Panel &mdash; Author {L('Allisa Charles Findley')} &middot; Learning Center"),
            _entry("3:30&ndash;4:30pm", "Marriage &amp; Family Workshop", f"{L('Lamont &amp; Stacy Ross')} &middot; &ldquo;The Power of Priority&rdquo;"),
            _entry("3:30&ndash;4:30pm", "Church &amp; Finance Workshop", f"{L('Dr. John Dansby')} &middot; &ldquo;Breakthrough Financial Management&rdquo;"),
            _entry("5:00&ndash;7:00pm", "SwCC Men's Basketball Game", "Blue Out Game &ndash; Wear Blue &middot; Halftime &ndash; Homecoming King &amp; Queen &middot; G.P. Bowser Memorial Gymnasium &middot; $5"),
            _entry("5:00&ndash;6:30pm", "BAWS &ndash; Rainbow of States Banquet", "Dining Hall &middot; $35"),
            _entry("5:30&ndash;6:45pm", "Dinner on Your Own", "Presidential Suite &ndash; Blue Room"),
        ]),
        ("Tuesday Evening Session &middot; 7:00&ndash;9:00pm", [
            _entry("7:00&ndash;9:00pm", "Congregational Singing", f"Speaker &ndash; {L('Dr. Jeff Caruthers')} &middot; Speaker &ndash; {L('Dr. Ervin D. Seamster')} &middot; Speaker &ndash; {L('Alvin Daniels')} &middot; Announcements &amp; Prayer"),
        ]),
    ]))

    days.append(("Wednesday", "November 26, 2025", [
        ("Morning Opening Session &middot; 8:00am&ndash;12:00pm", [
            _entry("8:00&ndash;9:30am", "Breakfast", "Dining Hall &middot; Open for a Fee"),
            _entry("8:45&ndash;9:45am", "How to Study the Bible Workshop", f"{L('Dean Justin Felder')} &middot; Learning Center"),
            _entry("10:00am&ndash;12:00pm", "Workshops: Pastoral Care", f"{L('Professor Justin Felder')} &middot; Speaker &ndash; {L('Albert Scurry')} &middot; Learning Center"),
            _entry("12:00&ndash;1:30pm", "Lunch on Your Own", "Dining Hall &middot; Open for a Fee"),
        ]),
        ("Afternoon Session", [
            _entry("1:30&ndash;3:00pm", "Praise &amp; Worship Workshop", f"{L('Jason Walker')} &middot; &ldquo;Defining the Music Ministry &mdash; What is it and How to Build One&rdquo;"),
            _entry("1:30&ndash;3:00pm", "Church &amp; Social Engagement Workshop", f"{L('Sam Morris')} &middot; &ldquo;Social Impact 4.0&rdquo;"),
            _entry("1:30&ndash;3:30pm", "Premiere of Golden Voices II"),
            _entry("3:30&ndash;4:30pm", "Marriage &amp; Family Workshop", f"{L('Dr. Robyn L. Gobin')} &middot; &ldquo;Self-Care as an Antidote to Stress and Self-Image Concerns&rdquo;"),
            _entry("3:30&ndash;4:30pm", "Church &amp; Finance Workshop", f"{L('Dr. John Dansby')} &middot; &ldquo;Breakthrough Financial Management&rdquo;"),
        ]),
        ("Evening Session &middot; 6:00&ndash;7:30pm", [
            _entry("4:30&ndash;6:00pm", "Dinner on Your Own", "Dining Hall"),
            _entry("6:00&ndash;7:30pm", "Congregational Singing", f"Speaker &ndash; {L('Dr. David Lane')} &middot; Speaker &ndash; {L('Wesley T. Leonard')} &middot; Announcements &amp; Prayer"),
        ]),
    ]))

    day_html = ""
    for name, date, groups in days:
        body = ""
        for label, entries in groups:
            if label:
                body += _group(label)
            body += "".join(entries)
        day_html += f'''<details class="program-day">
      <summary class="program-day-head"><span class="day-name">{name}</span><span class="day-date">{date}</span><span class="day-toggle">+</span></summary>
      <div class="program-day-body">{body}</div>
    </details>'''

    return f'''
{plain_hero("88th Annual Lectureship, 2025 &middot; &ldquo;This Is My Story, This Is My Song&rdquo; &mdash; A Study from The Psalms", "Last Year's Full Schedule", "November 22&ndash;26, 2025 &middot; Southwestern Christian College, Terrell, TX. The 89th Annual Lectureship is set for November 21&ndash;24, 2026 &mdash; the full schedule will post here once finalized. Tap a day below to expand last year's order of service.")}
<section class="on-surface">
  <div class="container">
    <div class="program">{day_html}</div>
    <div class="grid grid-2" style="margin-top:40px;">
      <div class="info-card">
        <p class="eyebrow">Praise Leaders</p>
        <p>Hamilton Landrum &middot; Marsalis Avenue COC<br>Austin Williams &middot; Cedar Crest COC<br>Chris Tanner &middot; Community COC<br>Dwayne Pugh &middot; Light of the World COC</p>
      </div>
      <div class="info-card">
        <p class="eyebrow">Masters of Ceremony</p>
        <p>Thomas Fitzgerald &middot; Founder's Day MC<br>Dr. Stanley Talbert &middot; Evening MC<br>Justin Felder &middot; Evening MC</p>
      </div>
    </div>
  </div>
</section>
<section class="on-dark">{donate_block(0)}</section>
'''
