import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "pages"))

from common import render_page
from pages import home, misc, schedule, speakers, events

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def write(filename, title, description, body, active=None):
    depth = filename.count("/")
    html = render_page(title, description, body, active=active, depth=depth)
    path = os.path.join(ROOT, filename)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w") as f:
        f.write(html)
    print("wrote", filename)


def main():
    write("index.html", "Home",
          "The 87th–88th Annual Southwestern Christian College Lectureship — November 22–26, 2025 in Terrell, Texas. This Is My Story, This Is My Song: A Study from the Psalms.",
          home.page())

    write("schedule.html", "Full Schedule",
          "The complete day-by-day order of service for the SwCC Lectureship, November 22–26, 2025.",
          schedule.build(depth=0))

    write("speakers.html", "Speakers",
          "Meet the preachers, scholars, counselors and musicians speaking at the SwCC Lectureship.",
          speakers.hub_page(depth=0))
    for filename, title, description, body in speakers.PAGES(depth=1):
        write(filename, title, description, body)

    write("events.html", "All Events",
          "Every gathering of Lectureship week — worship services, workshops, homecoming, and celebrations.",
          events.hub_page(depth=0))
    for filename, title, description, body in events.PAGES(depth=1):
        write(filename, title, description, body)

    write("ladies.html", "Ladies Program", "The 2025 SwCC Ladies Program — a morning of fellowship, counsel, and worship for the sisters of the brotherhood.", misc.ladies_page())
    write("baws.html", "BAWS Weekend", "Bowser Association of Women — Founder's Day, the Ladies Program, and the Rainbow of States Banquet.", misc.baws_page())
    write("vendors.html", "Vendors", "Reserve a vendor table at the SwCC Lectureship.", misc.vendors_page())
    write("ads.html", "Purchase an Ad", "Place an ad in the SwCC Lectureship souvenir program book.", misc.ads_page())
    write("hotel.html", "Area Hotels", "Where to stay during the SwCC Lectureship in Terrell, Texas.", misc.hotel_page())
    write("shop.html", "Shop", "Order the SwCC Lectureship souvenir book, printed or digital.", misc.shop_page())

    print("\ndone")


if __name__ == "__main__":
    main()
