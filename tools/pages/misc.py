import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from common import plain_hero, donate_block, download_chip, REGISTER_URL, VENDOR_REGISTER_URL, MAIN_SITE_URL

IMG = "assets/images/"
WIX_BASE = "https://www.swcclectureship.com/_files/ugd/"
WIX_PRODUCT_BASE = "https://www.swcclectureship.com/product-page/"


def ladies_page():
    return f'''
{plain_hero("From the 88th Annual Lectureship &middot; Monday, November 24, 2025 &middot; Ben Foster, Jr. Memorial Chapel", "2025 Ladies Program", wine=True)}
<section class="on-surface">
  <div class="container">
    <p class="lede" style="margin-bottom:28px;">The 2026 Ladies Program will be announced closer to the 89th Annual Lectureship. Here's last year's program as a look at what to expect.</p>
    <div class="grid grid-2">
      <img src="{IMG}82aa45_20b1dde4fee148eaaa84248cf2863a26~mv2.jpg" alt="2025 Ladies Program Flyer" style="border-radius:var(--radius-md); box-shadow:var(--shadow-card);">
      <img src="{IMG}82aa45_d411fea665d140d38a19dd7c8063185c~mv2.jpg" alt="2025 Ambassador Ladies Program Flyer" style="border-radius:var(--radius-md); box-shadow:var(--shadow-card);">
    </div>
    <div class="row-gap" style="margin-top:24px;">
      {download_chip("Ladies Program Flyer", WIX_BASE + "82aa45_d55fbaeca63d46e5b244d33102449715.pdf")}
      {download_chip("Ambassador Program Flyer", WIX_BASE + "82aa45_5466f675f49f4e0989e46b72cdd0bc4c.pdf")}
    </div>
    <p style="margin-top:22px; color:var(--stone);">200 Bowser Circle, Terrell, TX 75160</p>
  </div>
</section>
<section class="on-dark">
  <div class="section-head"><p class="eyebrow eyebrow-invert">Featured</p><h2>Ladies Program Speakers</h2></div>
  <div class="grid grid-2">
    <a class="speaker-card" href="speakers/dorothy-dye.html" style="color:inherit;">
      <img src="{IMG}0775cf_a5dfe5b7369c4482b07579f3e5534bc2~mv2.jpg" alt="Dorothy M. Dye">
      <div class="speaker-card-body"><h4>Dorothy M. Dye</h4><p class="speaker-card-topic">&ldquo;Standing at the Crossroads&rdquo;</p></div>
    </a>
    <a class="speaker-card" href="speakers/beverly-ross.html" style="color:inherit;">
      <img src="{IMG}0775cf_fe6a8ddb41b74f24811103be02649dca~mv2.jpg" alt="Beverly Ross">
      <div class="speaker-card-body"><h4>Beverly Ross, M.A., LPC-S</h4><p class="speaker-card-topic">&ldquo;Standing at the Crossroads&rdquo;</p></div>
    </a>
  </div>
</section>
<section class="on-surface">
  <div class="container">
    <div class="section-head"><p class="eyebrow">From the Archive</p><h2>Past Ladies Day Highlights</h2></div>
    <div class="info-card">
      <img src="{IMG}82aa45_26caefd21aee4ac193eea698278a6ce3~mv2.jpg" alt="2023 SwCC Ladies Day Flyer">
      <h3>“A Bridge Over Troubled Water”</h3>
      <p class="addr">Speakers: Shawna Watkins (Tulsa, OK) &amp; Shalonda Dulin (Dallas, TX) &middot; MC: Barbara Lockert &middot; Song Leader: Tessie Smith</p>
      <p>Bridge Builders: Mary Christopher, Phyllis Davis &amp; Doris Dansby. Special segment &ldquo;The Bridge I'm Building&rdquo; &mdash; Queen Hunt (Atlanta, TX).</p>
      <a class="download-chip" href="https://youtu.be/eNVLVYzxcDM" target="_blank" rel="noopener" style="margin-top:16px;">Watch the Recap Video</a>
    </div>
  </div>
</section>
<section class="on-dark">{donate_block(0)}</section>
'''


def baws_page():
    return f'''
{plain_hero("From the 88th Annual Lectureship &middot; November 2025", "BAWS Weekend", "Everyone please register so we have a correct count of attendees! (2026 details to be announced.)", wine=True)}
<section class="on-surface">
  <div class="container">
    <img src="{IMG}82aa45_2243c547b0d14e66b65326494b0b7247~mv2.jpg" alt="2025 BAWS Flyer" style="max-width:360px; border-radius:var(--radius-md); box-shadow:var(--shadow-card); margin-bottom:32px;">
    <div class="grid grid-2">
      <div class="info-card">
        <h3>Founder's Day</h3>
        <p class="addr">Sunday, Nov 23 &middot; Begins 2:30pm &middot; Graham Kennedy Farmer Performing Arts Center</p>
        <p>Attire: Royal Blue &middot; <strong>Free</strong></p>
      </div>
      <div class="info-card">
        <h3>Ladies Program</h3>
        <p class="addr">Monday, Nov 24 &middot; 8:00am&ndash;12:00pm &middot; Ben Foster, Jr. Memorial Chapel</p>
        <p>Contact: Jarilyn Fox &middot; <a href="mailto:jarilyn@jdfoxinspires.com" style="text-decoration:underline;">jarilyn@jdfoxinspires.com</a></p>
      </div>
      <div class="info-card">
        <h3>BAWS Planning Meeting</h3>
        <p class="addr">Monday, Nov 24 &middot; Begins 4:00pm &middot; Presidential Suite &ndash; Dining Hall</p>
        <p>Contact: Alice Jones &middot; <a href="mailto:alicesib1@yahoo.com" style="text-decoration:underline;">alicesib1@yahoo.com</a></p>
      </div>
      <div class="info-card">
        <h3>Rainbow of States Banquet</h3>
        <p class="addr">Tuesday, Nov 25 &middot; 5:00&ndash;6:30pm &middot; SwCC Dining Hall</p>
        <p>$35 &middot; Attire: Dress to Impress &middot; Contact: Alice Jones &middot; <a href="mailto:alicesib1@yahoo.com" style="text-decoration:underline;">alicesib1@yahoo.com</a></p>
      </div>
    </div>
    <div class="row-gap" style="margin-top:26px; align-items:center;">
      <a class="btn btn-wine" href="{REGISTER_URL}" target="_blank" rel="noopener">Register for BAWS Events</a>
      {download_chip("Download BAWS Flyer", WIX_BASE + "82aa45_07fb6d2d95694d39bfb2020db1521306.pdf")}
    </div>
    <p style="margin-top:20px; color:var(--stone); font-size:0.92rem;">Cash, check, PayPal or CashApp accepted. If paying by check or in person, please note your full name and the event you're registering for.</p>
  </div>
</section>
<section class="on-dark">{donate_block(0)}</section>
'''


def vendors_page():
    return f'''
{plain_hero("89th Annual Lectureship &middot; Vendor Setup &middot; November 21, 2026 &middot; 10:00am&ndash;5:00pm", "Vendors", wine=True)}
<section class="on-surface">
  <div class="container-narrow">
    <table class="pricing-table">
      <tr><th>Option</th><th>Includes</th><th>Price</th></tr>
      <tr><td>1st Option &mdash; Vendor Table</td><td>Includes a registration for the Conference</td><td>$200</td></tr>
      <tr><td>2nd Option &mdash; Vendor Table Only</td><td>Table space only</td><td>$150</td></tr>
    </table>
    <p style="margin-top:24px;">Make your payment online when you register, or send your payment to Southwestern Christian College, c/o Lois Walker or Kenny Fox, P.O. Box 10, Terrell, Texas 75160-9002.</p>
    <p>Thank you for your support, which will greatly benefit our church-supported school, Southwestern Christian College. We look forward to receiving an ad from your church congregation or organization.</p>
    <a class="btn btn-wine" href="{VENDOR_REGISTER_URL}" target="_blank" rel="noopener" style="margin-top:10px;">Register as a Vendor</a>
  </div>
</section>
'''


def ads_page():
    return f'''
{plain_hero("89th Annual Lectureship &middot; Ad Submission Deadline &middot; November 16, 2026", "Purchase an Ad", wine=True)}
<section class="on-surface">
  <div class="container-narrow">
    <p class="lede">In addition to a printed souvenir ad program, an e-book will be produced for the event. Place an ad for your church congregation or organization in the program book &mdash; proceeds benefit the college.</p>
    <table class="pricing-table">
      <tr><th>Size</th><th>Dimensions</th><th>Price</th></tr>
      <tr><td>Full Page</td><td>8.5&Prime; &times; 11&Prime; (trims to 8.625&Prime; &times; 11.125&Prime; with .125&Prime; bleed)</td><td>$125.00</td></tr>
      <tr><td>Half Page</td><td>8.5&Prime; &times; 5.5&Prime; (trims to 8.625&Prime; &times; 5.625&Prime; with .125&Prime; bleed)</td><td>$75.00</td></tr>
    </table>
    <p style="margin-top:20px;">Submit ads electronically at high resolution as a JPEG or PDF. Please ensure a .125&Prime; bleed area, and keep text clear of the trim edge.</p>
    <div class="info-card" style="margin-top:24px;">
      <p class="eyebrow">Submit Your Ad</p>
      <p>Email your ad to <strong>Camille Wilson</strong> at <a href="mailto:cwilson@destinypmc.net" style="text-decoration:underline;">cwilson@destinypmc.net</a> (214-235-4791) and send payment to Southwestern Christian College, c/o Lois Walker or Kenny Fox, P.O. Box 10, Terrell, Texas 75160-9002 &mdash; or pay online when you register.</p>
    </div>
  </div>
</section>
'''


def hotel_page():
    hotels = [
        dict(name="Fairfield Inn &amp; Suites Terrell", addr="351 Market Center, Terrell, TX 75160", phone="972-551-3200",
             url="https://www.marriott.com/en-us/hotels/dalte-fairfield-inn-and-suites-terrell/overview/", img=None),
        dict(name="Holiday Inn Express Hotel &amp; Suites", addr="300 Tanger Dr, Terrell, TX 75160", phone="844-201-6709",
             url="https://www.ihg.com/holidayinnexpress/hotels/us/en/find-hotels/select-roomrate?qDest=Holiday%20Inn%20Express%20%26%20Suites%20Terrell&qSlH=DALTR", img=None),
        dict(name="Tru by Hilton Terrell", addr="200 Olivia Drive, Terrell, TX 75160", phone="888-312-2399",
             url="https://www.hilton.com/en/hotels/daltrru-tru-terrell/", img=None),
        dict(name="La Quinta Inn &amp; Suites by Wyndham Terrell", addr="152 Crossroads Parkway, Terrell, TX 75160", phone="469-614-2905",
             url="https://www.wyndhamhotels.com/laquinta/terrell-texas/la-quinta-inn-and-suites-terrell/overview", img=IMG + "0775cf_4a1fa2fec73a4deeaa53aad3f0b68906~mv2.jpg"),
    ]
    cards = ""
    for h in hotels:
        img_html = f'<img src="{h["img"]}" alt="{h["name"]}">' if h["img"] else ""
        cards += f'''<div class="info-card">
          {img_html}
          <h3>{h['name']}</h3>
          <p class="addr">{h['addr']} &middot; <a href="tel:{h['phone'].replace('-', '')}" style="text-decoration:underline;">{h['phone']}</a></p>
          <a class="btn btn-outline-dark btn-sm" href="{h['url']}" target="_blank" rel="noopener">Book Hotel Now</a>
        </div>'''
    return f'''
{plain_hero("Where to Stay", "Area Hotels", "Reunion headquarters is the La Quinta Inn &amp; Suites, walking distance from the reserved room block for Alumni Weekend.", wine=True)}
<section class="on-surface">
  <div class="container">
    <div class="grid grid-2">{cards}</div>
  </div>
</section>
'''


def shop_page():
    return f'''
{plain_hero("Take the Lectureship Home", "Shop the Souvenir Book", wine=True)}
<section class="on-surface">
  <div class="container">
    <div class="grid grid-2">
      <div class="info-card">
        <img src="{IMG}0775cf_1459debef4dd40c99d3219714bfdcd21~mv2.jpg" alt="Printed Hard Copy of Souvenir Book">
        <h3>Printed Hard Copy of Souvenir Book</h3>
        <p class="addr">$25.00</p>
        <a class="btn btn-wine btn-sm" href="{WIX_PRODUCT_BASE}hard-copy-of-souvenir-book" target="_blank" rel="noopener">Order Online</a>
      </div>
      <div class="info-card">
        <img src="{IMG}0775cf_7301cb4a335d49fe911054b6427e8bd2~mv2.jpg" alt="Digital Souvenir Book">
        <h3>Digital Souvenir Book</h3>
        <p class="addr">$25.00</p>
        <a class="btn btn-wine btn-sm" href="{WIX_PRODUCT_BASE}digital-souvenir-book" target="_blank" rel="noopener">Order Online</a>
      </div>
    </div>
  </div>
</section>
<section class="on-dark">{donate_block(0)}</section>
'''
