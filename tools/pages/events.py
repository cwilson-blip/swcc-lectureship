import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from common import render_page, plain_hero, donate_block, download_chip, REGISTER_URL

IMG = "assets/images/"
WIX_BASE = "https://www.swcclectureship.com/_files/ugd/"

EVENTS_META = [
    dict(slug="founders-day", title="Founder's Day", when="Sunday, Nov 23, 2025 · 2:30–4:00pm CST",
         card_img=IMG + "0775cf_9d39be321e4a4237b9c7d2d5143932d0~mv2.jpg",
         blurb="The 87th Lectureship's cornerstone address, honoring the founders of Southwestern Christian College."),
    dict(slug="musical", title="Lectureship Musical", when="Saturday, Nov 22, 2025 · 5:00–8:00pm CST",
         card_img=IMG + "82aa45_d7d95655d4054952b2c95725c0259cb6~mv2.png",
         blurb="An evening of gospel music from choirs and a cappella groups across the country. Free entry."),
    dict(slug="alumni-weekend", title="Alumni Weekend", when="November 21–23, 2025",
         card_img=IMG + "82aa45_b316c8021c0a4dbfb71a042448393522~mv2.png",
         blurb="A full weekend of reunion — bowling, the annual alumni meeting, chorus practice, and Founder's Day."),
    dict(slug="family-festival", title="Family Festival & Heritage Day", when="Saturday of Alumni Weekend",
         card_img=IMG + "82aa45_0b47952ce0ab40a9a027c5268841a894~mv2.jpg",
         blurb="Heritage breakfast, alumni workshops, food trucks, games, and the Alumni v. Pre-Alum tug of war."),
    dict(slug="basketball-homecoming", title="Homecoming Basketball — Blue Out Game", when="Tuesday, Nov 25, 2025 · 5:00–7:00pm CST",
         card_img=IMG + "0775cf_937de6c4c07e4afcaa8eb16238fd59d6~mv2.jpg",
         blurb="Rams men's basketball homecoming, with a women's inter-squad scrimmage and Homecoming King & Queen at halftime."),
    dict(slug="midnight-madness", title="Midnight Madness", when="Late-night preaching tradition · 10:00pm–Midnight",
         card_img=IMG + "0775cf_23f838d6d35642ce9a1f7af6bb1dda3e~mv2.jpg",
         blurb="Three preachers, three texts, one late night — a Lectureship-week tradition of hard preaching after dark."),
    dict(slug="presidential-awards", title="Presidential Awards Ceremony", when="October 30 · 5:00pm CST",
         card_img=IMG + "0775cf_2fadaf8a49844bb09f95d99ee2d99def~mv2.jpg",
         blurb="President Dr. E. D. Seamster, Jr. honors five couples for their service to the college."),
    dict(slug="journey-of-faith", title="A Journey of Faith Celebration", when="October 29 · 6:00pm CST",
         card_img=IMG + "0775cf_8f19a9c0ad7f41c4b0f6d6dd6c40ab52~mv2.jpg",
         blurb="“My soul looks back and wonders, how I got over” — celebrating President Seamster's leadership and SACS reaffirmation."),
    dict(slug="sunday-worship", title="Sunday Worship Services", when="Sunday morning & evening",
         card_img=IMG + "0775cf_379529c9ac8d47759ff3b092c4ce84d8~mv2.jpg",
         blurb="Morning and evening worship with Ministers Vince Ford II and Andrew Braxter."),
    dict(slug="praise-worship-workshop", title="Praise & Worship Workshop", when="Mon–Wed · 2:00–3:00pm",
         card_img=IMG + "0775cf_f06bcf28137e40cca6e6d3140f377093~mv2.jpg",
         blurb="Three days on building and sustaining a music ministry, with Kenny Collins, Harold Robinson & Jason Walker."),
    dict(slug="how-to-study-the-bible", title="How to Study the Bible Workshop", when="Mon–Wed · 8:45–9:45am CDT",
         card_img=IMG + "0775cf_685d38715b75402c92b828f96d53558e~mv2.jpg",
         blurb="Dean Justin Felder walks through practical tools for personal Bible study, every morning of the Lectureship."),
    dict(slug="marriage-family-workshop", title="Marriage & Family Workshop", when="Mon–Wed · 3:30–4:30pm",
         card_img=IMG + "0775cf_f06bcf28137e40cca6e6d3140f377093~mv2.jpg",
         blurb="Three couples' perspectives on family, priority, and self-care — with Leonard & Matthews, the Rosses, and Dr. Gobin."),
    dict(slug="church-finance-workshop", title="Church & Finance Workshop", when="Mon–Wed · 3:30–4:30pm",
         card_img=IMG + "0775cf_2980e8e89cfb45fe9fa376adf29ffe8c~mv2.jpg",
         blurb="Dr. John H. Dansby teaches breakthrough financial management for the local church."),
    dict(slug="church-social-engagement", title="Church & Social Engagement Workshop", when="Mon–Wed · 2:00–3:00pm",
         card_img=IMG + "0775cf_b118f19745d3434b80894355b918ebcc~mv2.jpg",
         blurb="Vince Ford, Sammy L. Berry, and Sam Morris on the church's role in community and justice."),
]


def _entry(time, title, meta="", link=None, scripture=""):
    title_html = f'<a class="entry-link" href="{link}">{title}</a>' if link else title
    meta_html = f'<span class="entry-meta">{meta}</span>' if meta else ""
    scripture_html = f'<span class="entry-scripture">{scripture}</span>' if scripture else ""
    return f'''<div class="entry">
    <div class="entry-time">{time}</div>
    <div><div class="entry-title">{title_html}</div>{meta_html}{scripture_html}</div>
  </div>'''


def _flyer_download(hash_id):
    return download_chip("Download Flyer (PDF)", WIX_BASE + hash_id)


def _speaker_link(depth, slug, label):
    prefix = "../" * depth
    return f'<a class="entry-link" href="{prefix}speakers/{slug}.html">{label}</a>'


def build(slug, depth):
    prefix = "../" * depth
    p = prefix
    if slug == "founders-day":
        return f'''
{plain_hero("2025 Lectureship &middot; Sunday, November 23, 2025 &middot; 2:30&ndash;4:00pm CST &middot; GKF Performing Arts Center &middot; Admission Free", "Founder's Day", wine=True)}
<section class="on-surface">
  <div class="container-narrow stack">
    <p class="eyebrow">A letter from the college</p>
    <p>On behalf of the Board of Trustees, faculty, staff and students of Southwestern Christian College, it is my honor to announce the 87th Annual Lectureship, occurring November 23&ndash;26, 2025. This year's theme is <strong>&ldquo;This Is My Story, This Is My Song&rdquo; &mdash; A Study from The Psalms.</strong></p>
    <p>The format of the Lectureship will be offered in a hybrid setting, encompassing both virtual and in-person attendance. Our financial goal &mdash; for the annual Founder's Day Program alone, on Sunday, November 23, 2025 &mdash; is <strong>$175,000</strong>, and we are grateful for every gift toward the future of this church-supported school.</p>
    <p style="color:var(--stone); font-size:0.92rem;">&mdash; Dr. Douglas Howie, Sr., Vice President of Fiscal Affairs</p>
    {_flyer_download("82aa45_fa097927cbb04d1a9d923f75c82e3805.pdf")}
  </div>
</section>
<section class="on-dark">
  <div class="container">
    <div class="section-head"><p class="eyebrow eyebrow-invert">Order of Service</p><h2>Founder's Day Program</h2></div>
    <div class="program" style="background:transparent; border-color:var(--line-on-dark);">
      <div class="program-day" style="border:none;">
        <div class="program-day-body" style="padding-top:0;">
          {"".join(_entry("&mdash;", t) for t in ["Academic Processional","Invocation","Welcome","City Welcome","Board Introduction","Occasion","Choral Presentation","Proclamations","Congregational Hymns","Speaker Introduction","Founder's Day Address","Special Recognition","Offertory","Oath","Final Remarks","School Song","Benediction"])}
        </div>
      </div>
    </div>
  </div>
</section>
<section class="on-surface">{donate_block(depth)}</section>
'''

    if slug == "musical":
        groups = ["Rushing Mighty Wind", "Acappella Alliance", "DFW Choir", "SWCC Alumni Chorus", "Sylvia Rose Legacy Chorus",
                  "Pearland West", "Cedar Valley", "Central Pointe Praise Choral", "Forest Hill Singers", "Dominion Park Acappella Praise"]
        return f'''
{plain_hero("2025 Lectureship &middot; Saturday, November 22, 2025 &middot; 5:00&ndash;8:00pm CST &middot; GKF Performing Art Center &middot; Free Entry", "88th Annual SwCC Lectureship Musical", wine=True)}
<section class="on-surface">
  <div class="container-narrow">
    <p class="lede">To help kick off the 88th Annual SwCC Lectureship, join us for an evening of gospel music featuring:</p>
    <div class="grid grid-2" style="margin-top:28px;">
      {"".join(f'<div class="tag" style="font-size:0.95rem; padding:14px 18px; text-align:left;">{g}</div>' for g in groups)}
    </div>
    <p class="lede" style="margin-top:32px;">Come enjoy some great gospel music!</p>
    <a class="btn btn-brass" href="{REGISTER_URL}" target="_blank" rel="noopener" style="margin-top:10px;">Register for Lectureship Week</a>
  </div>
</section>
'''

    if slug == "alumni-weekend":
        return f'''
{plain_hero("2025 Lectureship &middot; November 21&ndash;23, 2025 &middot; Reunion Hotel: La Quinta Inn, Terrell, TX", "Alumni Weekend", wine=True)}
<section class="on-surface">
  <div class="container">
    <div class="program">
      <div class="program-day">
        <div class="program-day-head"><span class="day-name">Friday, Nov 21</span><span class="day-toggle">+</span></div>
        <div class="program-day-body">
          {_entry("7:00&ndash;9:00pm", "All-Class Alumni Reunion Bowling Party", "Film Alley, Terrell &middot; $35")}
        </div>
      </div>
      <div class="program-day">
        <div class="program-day-head"><span class="day-name">Saturday, Nov 22</span><span class="day-toggle">+</span></div>
        <div class="program-day-body">
          {_entry("10:00am&ndash;12:00pm", "Annual Alumni Meeting", "Evans Foundational Arts Building &middot; Annual Dues &ndash; $25")}
          {_entry("2:00&ndash;4:00pm", "Alumni Chorus Practice", "GKF Performing Art Center")}
          {_entry("5:00&ndash;8:00pm", "88th SwCC Lectureship Musical", "GKF Performing Art Center &middot; Free Entry", link=p+"events/musical.html")}
          {_entry("8:30&ndash;9:30pm", "Mr. &amp; Mrs. Southwestern Coronation", "Ben Foster, Jr. Memorial Chapel")}
        </div>
      </div>
      <div class="program-day">
        <div class="program-day-head"><span class="day-name">Sunday, Nov 23</span><span class="day-toggle">+</span></div>
        <div class="program-day-body">
          {_entry("2:30&ndash;5:00pm", "Founder's Day", "GKF Performing Art Center", link=p+"events/founders-day.html")}
          {_entry("5:00&ndash;6:30pm", "Founder's Day Reception", "Dining Hall")}
        </div>
      </div>
    </div>
    <p style="margin-top:28px; color:var(--stone);">Reunion hotel: La Quinta Inn &amp; Suites, 152 Crossroads Pkwy, Terrell, TX 75160. Campus: 200 Bowser Cr, Terrell, TX 75160.<br>Questions: <a href="tel:4696142905" style="text-decoration:underline;">469-614-2905</a> &middot; <a href="mailto:activities@swcc.edu" style="text-decoration:underline;">activities@swcc.edu</a></p>
  </div>
</section>
<section class="on-dark">{donate_block(depth)}</section>
'''

    if slug == "family-festival":
        return f'''
{plain_hero("2025 Lectureship &middot; An SwCC National Alumni Association tradition &middot; held the Saturday of Alumni Weekend", "Family Festival &amp; Heritage Day", wine=True)}
<section class="on-surface">
  <div class="container">
    <div class="program">
      <div class="program-day">
        <div class="program-day-body" style="padding-top:0;">
          {_entry("8:00am", "Heritage Breakfast", "Thelma Holt Dining Hall &middot; $15")}
          {_entry("10:00am", "Annual Alumni Meeting", "Ben Foster Memorial Chapel")}
          {_entry("11:00am&ndash;1:00pm", "Alumni Training Workshops", "Two tracks: &ldquo;Sustaining Southwestern&rdquo; &amp; &ldquo;Recruiting Future Rams&rdquo;")}
          {_entry("11:00am&ndash;3:00pm", "Bounce Houses, Jenga, Face Painting, Sumo Wrestling, Obstacle Course", "Fun &amp; games on the lawn")}
          {_entry("11:00am&ndash;3:00pm", "Food Trucks &amp; Photo Bus", "The Coffee Man, BK Snack Shack, Stewart's Roasted Corn on the Cob, Heart &amp; Soul Fish &amp; Chicken")}
          {_entry("12:00&ndash;2:00pm", "Trunk or Treat")}
          {_entry("1:00pm", "SwCC Lady Rams Volleyball Game", "*Pay at door")}
          {_entry("3:00pm", "Alumni v. Pre-Alum Tug of War")}
          {_entry("4:00&ndash;6:00pm", "Musical Concert")}
        </div>
      </div>
    </div>
    {_flyer_download("82aa45_7b9e5fccef264066a6007eae142682da.pdf")}
  </div>
</section>
'''

    if slug == "basketball-homecoming":
        return f'''
{plain_hero("2025 Lectureship &middot; Tuesday, November 25, 2025 &middot; 5:00&ndash;7:00pm CST &middot; G.P. Bowser Memorial Gymnasium &middot; $5", "Homecoming Basketball &mdash; Blue Out Game", wine=True)}
<section class="on-surface">
  <div class="container-narrow stack">
    <p class="lede">Wear blue and pack the Bowser Gym as the Rams take on their homecoming opponent. There will also be a women's inter-squad scrimmage, and Homecoming King &amp; Queen will be crowned at halftime.</p>
    <div class="row-gap" style="margin-top:6px;">
      <span class="tag">Blue Out Game &mdash; Wear Blue</span>
      <span class="tag">Halftime: Homecoming King &amp; Queen</span>
      <span class="tag">Women's Inter-Squad Scrimmage</span>
    </div>
    {_flyer_download("0775cf_28024824772040e1a63785317d5ab276.pdf")}
  </div>
</section>
'''

    if slug == "midnight-madness":
        roster = [
            ("Harrell Henton", "&ldquo;Wait for It&rdquo; &middot; Psalm 40:1&ndash;3", "harrell-henton", "0775cf_23f838d6d35642ce9a1f7af6bb1dda3e~mv2.jpg"),
            ("Christopher Enard", "&ldquo;Loyal During My Losses&rdquo; &middot; Job 1:1&ndash;5", "chris-enard", "0775cf_427ef2353f764882b465ef751f29d085~mv2.jpeg"),
            ("Dwayne Case", "&ldquo;Lord I'm Slipping&rdquo; &middot; Psalm 94", None, "0775cf_02581e2a02d04b67a646c12b453cf22e~mv2.jpg"),
        ]
        cards = ""
        for name, topic, spk_slug, photo in roster:
            link_open = f'<a href="{p}speakers/{spk_slug}.html">' if spk_slug else "<div>"
            link_close = "</a>" if spk_slug else "</div>"
            cards += f'''<div class="speaker-card">
              {link_open}<img src="{p}{IMG}{photo}" alt="{name}">{link_close}
              <div class="speaker-card-body">
                <h4>{name}</h4>
                <p class="speaker-card-topic">{topic}</p>
              </div>
            </div>'''
        return f'''
{plain_hero("2025 Lectureship &middot; A Lectureship-week late-night preaching tradition &middot; 10:00pm&ndash;Midnight", "Midnight Madness", wine=True)}
<section class="on-surface">
  <div class="container">
    <p class="lede" style="margin-bottom:32px;">Three preachers. Three texts. One late night. Midnight Madness is the Lectureship's after-hours session for those who want one more word before the day ends.</p>
    <div class="grid grid-3">{cards}</div>
  </div>
</section>
'''

    if slug == "presidential-awards":
        honorees = [
            "Mr. Roderick &amp; Mrs. Wilma Colom", "Dr. Billy &amp; Mrs. Mary Curl",
            "Dr. John &amp; Mrs. Doris Dansby, Sr.", "Dr. Daniel &amp; Mrs. Frances Harrison",
            "Mr. Freddy &amp; Mrs. Lois Holland",
        ]
        return f'''
{plain_hero("2025 Lectureship &middot; Held October 30, 2025 &middot; 5:00pm &middot; Online or In Person", "Presidential Awards Ceremony", wine=True)}
<section class="on-surface">
  <div class="container-narrow stack">
    <p class="lede">President Dr. E. D. Seamster, Jr. honors five couples for their leadership and service to Southwestern Christian College.</p>
    <p>Join us in person on campus at the Ben Foster Memorial Chapel. The ceremony itself will take place in the Historic Roundhouse for honorees only, and will be streamed live to the Ben Foster Memorial Chapel and to the SwCC Lectureship YouTube channel.</p>
    <p class="eyebrow" style="margin-top:18px;">In Honor Of</p>
    <div class="grid grid-2">
      {"".join(f'<div class="tag" style="font-size:0.95rem; padding:14px 18px; text-align:left;">{h}</div>' for h in honorees)}
    </div>
    {_flyer_download("0775cf_9c90d5f681d144d99d8d350ebc0880ae.pdf")}
  </div>
</section>
'''

    if slug == "journey-of-faith":
        return f'''
{plain_hero("2025 Lectureship &middot; Held October 29, 2025 &middot; 6:00pm &middot; G.P. Bowser Memorial Gymnasium", "A Journey of Faith Celebration", wine=True)}
<section class="on-surface">
  <div class="container-narrow stack">
    <p class="eyebrow eyebrow-wine">&ldquo;My soul looks back and wonders, how I got over&rdquo;</p>
    <p class="lede">A celebration honoring President and CEO Dr. E. D. Seamster, Jr. for his leadership in Christian education, and celebrating the college's Southern Association of Colleges and Schools accreditation reaffirmation.</p>
    <video controls preload="none" poster="{p}{IMG}journey-of-faith-poster.jpg" style="width:100%; border-radius:var(--radius-md); box-shadow:var(--shadow-card);">
      <source src="{p}assets/videos/videos-journey-of-faith.mp4" type="video/mp4">
    </video>
    <p class="eyebrow" style="margin-top:24px;">Program</p>
    <div class="program">
      <div class="program-day">
        <div class="program-day-body" style="padding-top:0;">
          {_entry("&mdash;", "Welcoming Remarks", "Vernesha Cathey")}
          {_entry("&mdash;", "Prayer", "Dean Justin Felder")}
          {_entry("&mdash;", "Musical Performance", "Light of the World Church of Christ")}
          {_entry("&mdash;", "Remarks", "Dr. David Beckley (President Emeritus, Rust College), Mayor Pro-Tem Grady Simpson, Dr. John Dansby, Sr.")}
          {_entry("&mdash;", "Closing Prayer", "Dr. Stanley Talbert, Jr.")}
        </div>
      </div>
    </div>
    <p style="margin-top:20px; color:var(--stone);">200 Bowser Circle, Terrell, TX 75160 &middot; <a href="mailto:communications@swcc.edu" style="text-decoration:underline;">communications@swcc.edu</a> &middot; 972.524.3341 ext. 201</p>
    {_flyer_download("0775cf_e43483a66979416eba9142d4edb5bcf9.pdf")}
  </div>
</section>
'''

    if slug == "sunday-worship":
        return f'''
{plain_hero("2025 Lectureship &middot; Sunday Morning &amp; Evening Worship", "Sunday Worship Services", wine=True)}
<section class="on-surface">
  <div class="container">
    <div class="grid grid-2">
      <div class="info-card">
        <img src="{p}{IMG}0775cf_379529c9ac8d47759ff3b092c4ce84d8~mv2.jpg" alt="Vince Ford II">
        <h3>Vince Ford II</h3>
        <p class="addr">Sunday Morning &middot; 10:00am CDT</p>
        <p>Sermon from the book of Acts.</p>
      </div>
      <div class="info-card">
        <img src="{p}{IMG}0775cf_38e5947dfd1249508fee80d062232b39~mv2.jpeg" alt="Andrew Braxter">
        <h3>Andrew Braxter</h3>
        <p class="addr">Sunday Evening &middot; 7:30pm CDT</p>
        <p><strong>&ldquo;What Just Happened Here?&rdquo;</strong> &middot; Exodus 14:30&ndash;31</p>
        <p>In this biblical account, God has just delivered Israel from the hands of the Egyptians by way of the Red Sea. After witnessing what God has done, the people are left in utter amazement.</p>
      </div>
    </div>
  </div>
</section>
'''

    if slug == "praise-worship-workshop":
        rows = [
            ("Monday", "2:00&ndash;3:00pm", "Kenny Collins", "kenneth-collins", "&ldquo;The Function of a Music Ministry&rdquo;"),
            ("Tuesday", "2:00&ndash;3:00pm", "Harold Robinson", "harold-robinson", "&ldquo;Whatchamacallit &mdash; Song Leader, Worship Leader, Music Ministry?&rdquo;"),
            ("Wednesday", "2:00&ndash;3:00pm", "Jason Walker", "jason-walker", "&ldquo;Defining the Music Ministry &mdash; What is it and How to Build One&rdquo;"),
        ]
        return _workshop_page("Praise &amp; Worship Workshop", "2025 Lectureship &middot; Monday&ndash;Wednesday &middot; 2:00&ndash;3:00pm", rows, p, "0775cf_b621063aa0924fd9b423fec19ffbb89d.pdf")

    if slug == "how-to-study-the-bible":
        return f'''
{plain_hero("2025 Lectureship &middot; Monday, Tuesday &amp; Wednesday &middot; 8:45&ndash;9:45am CDT", "How to Study the Bible Workshop", wine=True)}
<section class="on-surface">
  <div class="container-narrow stack">
    <div class="info-card">
      <h3>Dean Justin Felder</h3>
      <p class="addr">Every morning of the Lectureship</p>
      <p>A daily workshop on practical tools and disciplines for personal Bible study &mdash; how to study the Bible for yourself, not just hear it studied.</p>
    </div>
    {_flyer_download("0775cf_e76c0985fe484f5f9880e9b7f829354b.pdf")}
  </div>
</section>
'''

    if slug == "marriage-family-workshop":
        rows = [
            ("Monday", "3:30&ndash;4:30pm", "Wesley T. Leonard &amp; Dr. Cleavon Matthews", "wesley-t-leonard", "&ldquo;The Blessings and Burdens of Family&rdquo;"),
            ("Tuesday", "3:30&ndash;4:30pm", "Lamont &amp; Stacy Ross", "lamont-stacy-ross", "&ldquo;The Power of Priority&rdquo;"),
            ("Wednesday", "3:30&ndash;4:30pm", "Dr. Robyn L. Gobin", "dr-robyn-gobin", "&ldquo;Self-Care as an Antidote to Stress and Self-Image Concerns&rdquo;"),
        ]
        return _workshop_page("Marriage &amp; Family Workshop", "2025 Lectureship &middot; Monday&ndash;Wednesday &middot; 3:30&ndash;4:30pm", rows, p, "0775cf_4a9f4f7045e547b4967f5adc1235141d.pdf")

    if slug == "church-finance-workshop":
        return f'''
{plain_hero("2025 Lectureship &middot; Monday, Tuesday &amp; Wednesday &middot; 3:30&ndash;4:30pm", "Church &amp; Finance Workshop", wine=True)}
<section class="on-surface">
  <div class="container-narrow stack">
    <div class="info-card">
      <h3><a href="{p}speakers/dr-john-h-dansby.html">Dr. John H. Dansby</a></h3>
      <p class="addr">&ldquo;Breakthrough Financial Management&rdquo;</p>
      <p>Complete financial management in the local church &mdash; three days on budgeting, stewardship, and building a financially healthy congregation.</p>
    </div>
    {_flyer_download("0775cf_733ff56a98a94f328de3b3f9084aa49e.pdf")}
  </div>
</section>
'''

    if slug == "church-social-engagement":
        rows = [
            ("Monday", "2:00&ndash;3:00pm", "Vince Ford", None, "&ldquo;Building Inroads: The Church, Community and Justice&rdquo;"),
            ("Tuesday", "2:00&ndash;3:00pm", "Sammy L. Berry", "sammie-berry", "&ldquo;The Church and Social Engagement&rdquo;"),
            ("Wednesday", "2:00&ndash;3:00pm", "Sam Morris", None, "&ldquo;Social Impact 4.0&rdquo;"),
        ]
        return _workshop_page("Church &amp; Social Engagement Workshop", "2025 Lectureship &middot; Monday&ndash;Wednesday &middot; 2:00&ndash;3:00pm", rows, p, "0775cf_60c09bd4aa9949798eb2a5df3c95454e.pdf")

    raise ValueError(f"unknown event slug: {slug}")


def _workshop_page(title, meta, rows, p, flyer_hash):
    entries = ""
    for day, time, name, spk_slug, topic in rows:
        link = f"{p}speakers/{spk_slug}.html" if spk_slug else None
        entries += _entry(f"{day}<br>{time}", name, link=link)
        entries += f'<div class="entry" style="border-top:none; padding-top:0;"><div></div><div class="entry-meta">{topic}</div></div>'
    return f'''
{plain_hero(meta, title, wine=True)}
<section class="on-surface">
  <div class="container">
    <div class="program"><div class="program-day"><div class="program-day-body" style="padding-top:0;">{entries}</div></div></div>
    {_flyer_download(flyer_hash)}
  </div>
</section>
'''


def PAGES(depth=1):
    out = []
    for meta in EVENTS_META:
        body = build(meta["slug"], depth)
        out.append((
            f"events/{meta['slug']}.html",
            meta["title"],
            meta["blurb"],
            body,
        ))
    return out


def hub_page(depth=0):
    p = "../" * depth
    cards = ""
    for m in EVENTS_META:
        cards += f'''<a class="event-card" href="{p}events/{m['slug']}.html" style="color:inherit;">
          <img src="{p}{m['card_img']}" alt="{m['title']}">
          <div class="event-card-body">
            <span class="event-card-when">{m['when']}</span>
            <h3>{m['title']}</h3>
            <p>{m['blurb']}</p>
            <span class="event-card-cta">View Details &rarr;</span>
          </div>
        </a>'''
    body = f'''
{plain_hero("From the 88th Annual Lectureship &middot; 2025", "All Events", "Fourteen gatherings across worship, workshops, homecoming, and celebration &mdash; the full week of last year's Lectureship, and a preview of what the 89th Annual (Nov 21&ndash;24, 2026) will include.")}
<section class="on-surface">
  <div class="container">
    <div class="grid grid-3">{cards}</div>
  </div>
</section>
'''
    return body
