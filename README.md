# SwCC Lectureship — swcclectureship.com

Static site for the Southwestern Christian College Annual Lectureship. Plain
HTML/CSS/JS, no build step required to serve — everything in this repo is
ready to deploy as-is.

## Structure

- `index.html`, `schedule.html`, `speakers.html`, `events.html`, `ladies.html`,
  `baws.html`, `vendors.html`, `ads.html`, `hotel.html`, `shop.html` — top-level pages
- `speakers/` — one page per speaker
- `events/` — one page per event/workshop
- `css/style.css` — design system (tokens, type, components)
- `js/main.js` — nav toggle/dropdown + schedule accordion behavior
- `assets/images/`, `assets/videos/` — all site graphics, downloaded from the
  original Wix site and re-optimized (resized/compressed) for the web

## Regenerating pages

The HTML files are generated from Python templates in `tools/`, so content
changes (a new speaker, a corrected date, a new event) should be made in
`tools/data.py` / `tools/pages/*.py`, not by hand-editing the `.html` files
directly — otherwise a future regeneration will overwrite your edit.

```
python3 tools/generate.py
```

This rewrites every `.html` file at the project root from the templates.

## Previewing locally

```
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Deploying to GitHub Pages

1. Push this repo to GitHub.
2. In the repo settings, under **Pages**, set the source to the `main`
   branch, root folder.
3. Point the `swcclectureship.com` DNS (CNAME) at the GitHub Pages URL, or
   add a `CNAME` file containing `swcclectureship.com` to the repo root.

## Content notes for next year's update (90th Annual, 2027)

- The homepage currently promotes the **89th Annual Lectureship, November
  21–24, 2026** ("A Change Is Going to Come — A Study from Exodus"), pulled
  from the current Save-the-Date flyer.
- The detailed schedule, speaker bios, and event pages are preserved from the
  **88th Annual Lectureship (November 2025)** — the fullest data available at
  time of migration — and are explicitly labeled "2025 Lectureship" /
  "last year's" throughout so they read as an archive/preview, not as this
  year's confirmed program. Update `tools/data.py` and the schedule/events
  page builders with 2026 details as they're finalized, then re-run
  `tools/generate.py`.
- Large flyer PDFs were intentionally **not** re-hosted in this repo (several
  were 20–35MB scans); "Download Flyer" links point to the original files on
  `swcclectureship.com/_files/ugd/...`. If the old Wix site is ever taken
  down, those links will break and the flyers should be re-uploaded here.
- Souvenir book purchases (`shop.html`) and the two product pages still link
  to the original Wix store, since this static site has no checkout backend.
