# CLAUDE.md — Rauma Interior: Experience Centre Website Mockups

## What this project is

WebSpider Solutions is designing **page mockups** for a new 25-page website for its client: an experience centre (showroom with its own factory) for **modular kitchens, wardrobes, sunroofs/skylights and lighting**, which is also an **Aditya Birla aluminium kitchen partner**.

The mockups are shown to the client **for approval**. Approved mockups become the design reference for the real build, a custom **WordPress** site. That build is out of scope for this folder.

So the priority is how each page looks, reads and convinces, not production code. Every mockup should look like a finished page of the live site.

## Source documents

These are in `project-details/`. The folder is read-only, and client inputs get saved there as they arrive.

- `Website-Proposal-Experience-Centre-WebSpider-Solutions.pdf` is the proposal (18 Dec 2026). It has page-by-page content (pp. 4–8), sample comparison tables for pages 10 and 12 (p. 6), build inclusions (p. 9), and the timeline and client inputs (p. 10).
- `MoU-Experience-Centre-Website-WebSpider-Solutions.pdf` is the MoU (22 Dec 2026). It has the scope, timeline, revision limits and terms.

**Where the proposal and the MoU differ, the MoU wins** (MoU clause 2). If this file disagrees with either document, follow the document and update this file.

## Parties

- **Client: Rauma Interior.** Both PDFs leave the client's name blank. The user chose "Rauma Interior" (singular) for the mockups on 22 Dec 2026. It appears as a text wordmark until the client's logo arrives. This folder's own name (`rauma-interios-…`) has a typo, so don't copy it.
- **Unknown so far:** city, address, phone, WhatsApp number, timings, founders and years in the trade. The proposal only says "in the city". **Keep copy city-neutral** until the city is known (user decision, 22 Dec 2026). Headlines name no city, and the address is a demo value.
- **Agency:** WebSpider Solutions, Delhi NCR, represented by Aditya Kumar, Founder & CEO.
- **Who the site is for:** homeowners, architects and interior designers, and builders.
- **Who reviews the mockups:** the client's team. They are not designers and will often open links on a phone.

## What the site must do

Every page ends in one action: **Book a visit** or **send a WhatsApp enquiry**. The site has three jobs:
1. Show the centre's live displays before people travel.
2. Explain the product in plain language: materials, finishes, machine-pressed boards and hardware.
3. Rank on Google, with one page per service, written around local searches.

Planned visitor path: finds a service page on Google → sees the Aditya Birla badge → compares materials → views projects and reviews → books a visit or WhatsApps → visits the centre.

## The 25 pages

| # | Page | Folder in `designs/vN/` | Must show (from the proposal) |
|---|------|-------------------------|-------------------------------|
| 1 | Home | `index.html` | Hero photo/video with Book a visit; **Aditya Birla partner badge in the hero**; 3 service blocks (kitchens, wardrobes, sunroof & lighting); Why us (partnership, own factory, machine-pressed boards, branded hardware, warranty); recent projects, reviews, location map |
| 2 | About us | `about/` | Brand story, founders, team, years in the trade; **partner section with certificate and logo**; factory product vs a local carpenter job; brand and material partners |
| 3 | Experience centre | `experience-centre/` | Photo/video walkthrough of every display; aluminium kitchen display as its own zone; what visitors can touch and compare (boards, finishes, hardware, lighting scenes); timings, address, parking, map; **visit booking form with date and time slot** |
| 4 | Our process | `our-process/` | 6 steps: visit/site measurement → 3D design & material selection → quotation & order → factory production → delivery & installation → handover & warranty |
| 5 | Factory and machinery | `factory/` | Each machine with a photo and what it does for the customer: panel saw/CNC, hot press, membrane press, edge banding, multi-boring; quality checks before dispatch |
| 6 | Contact and book a visit | `contact/` | Enquiry form, WhatsApp, call, email; Google Map and directions; **separate enquiry for architects and builders** |
| 7 | Modular kitchens overview | `modular-kitchens/` | What a factory-made modular kitchen is and who it suits; wood-based vs Aditya Birla aluminium side by side; links to pages 9–13; form (kitchen size, layout, budget range) |
| 8 | Aluminium modular kitchens (Aditya Birla partner) | `modular-kitchens/aluminium/` | Range with partner badge and certificate; why aluminium (waterproof, termite-proof, fire-resistant, no swelling or warping, recyclable); best fit (wet zones, sink units, coastal/humid homes, rentals); finish and shutter options; partnership warranty in plain words; photos of the centre display and installed kitchens; **form tagged "Aluminium kitchen"** |
| 9 | Kitchen layouts | `modular-kitchens/layouts/` | L, U, parallel, straight, island, peninsula, each with space needed, pros, limits and a photo; work triangle and storage tips |
| 10 | Kitchen carcass materials | `modular-kitchens/carcass-materials/` | Aluminium (Aditya Birla), BWP ply, BWR ply, HDHMR, MDF, particle board; where each fits; comparison table (sample on proposal p. 6) |
| 11 | Kitchen shutter finishes | `modular-kitchens/shutter-finishes/` | Laminate, acrylic, PU paint, membrane, veneer, glass and aluminium-profile shutters; table of look, durability, cleaning, cost level |
| 12 | Machine-pressed vs hand-pressed | `modular-kitchens/machine-vs-hand-pressed/` | How on-site pressing fails (bubbles, uneven glue, peeling); how a hot press works; machine edge banding vs hand tape; what the buyer gains; comparison table (sample on p. 6) |
| 13 | Hardware, accessories and countertops | `modular-kitchens/hardware-countertops/` | Soft-close hinges, channels, tandem boxes, lift-ups; tall unit, corner carousel, pull-outs, organisers; quartz, granite and solid-surface tops, sinks, taps, appliance planning; hardware brands stocked |
| 14 | Wardrobes overview | `wardrobes/` | Factory-made vs carpenter-made (finish, time on site, accuracy); links to pages 15–17; photos; form (wall size, wardrobe type, budget range) |
| 15 | Wardrobe types | `wardrobes/types/` | Sliding, hinged (with or without loft), walk-in, floor-to-ceiling, corner, each with space, pros, limits and a photo |
| 16 | Wardrobe materials and finishes | `wardrobes/materials-finishes/` | Carcass: aluminium, ply, HDHMR, MDF, particle board. Shutters: laminate, acrylic, PU, membrane, veneer, lacquered glass, mirror, fluted glass with aluminium profile. Machine pressing and edge banding; table of look, durability, cost level |
| 17 | Internal fittings and accessories | `wardrobes/internal-fittings/` | Drawers, pull-down rods, trouser and tie racks, jewellery trays, shoe racks, laundry baskets, lockers; soft-close, sliding systems, sensor lights; sample layouts for a couple, a kids' room and a guest room |
| 18 | Sunroof and skylight solutions | `sunroof-skylight/` | Fixed, openable and motorised; glass and frame options, heat/UV control, waterproofing; balconies, terraces, courtyards, stairwells; before/after photos; form |
| 19 | Lighting solutions | `lighting/` | Profile and cove lights; under-cabinet, in-drawer and wardrobe sensor lights; display and accent lighting; warm, neutral and cool light shown in photos |
| 20 | Lighting automation and smart controls | `lighting/automation/` | Scenes, dimming, motion sensors; app and voice control; live demo at the centre |
| 21 | TV units, vanities, crockery and study units | `storage-units/` | One section per product with photos, materials and finishes |
| 22 | Complete home interiors | `complete-home-interiors/` | Kitchen, wardrobes, storage and lighting as one package; sample 2 BHK and 3 BHK scope |
| 23 | Project gallery | `projects/` | Filters: kitchen (wood / aluminium), wardrobe, lighting, sunroof. Each project shows location, layout, material and finish |
| 24 | Testimonials and warranty | `testimonials-warranty/` | Text and video reviews plus Google reviews; warranty on boards, aluminium kitchens, hardware and installation; after-sales process |
| 25 | Blog and buying guides (with FAQ) | `blog/` | 5 starter articles (e.g. "Aluminium vs plywood kitchens", "Plywood vs HDHMR", "Acrylic vs laminate shutters"; the other two are still to be chosen); FAQ on cost, timelines, materials, warranty |

- **Groups:** Core 1–6, Kitchen 7–13, Wardrobe 14–17, Sunroof and lighting 18–20, Other storage 21–22, Trust and SEO 23–25. Kitchens get the most depth because they get the most searches.
- **Folder names** are proposed slugs that mirror the future WordPress URLs. Keep them stable once pages exist.
- **Out of scope:** any page beyond these 25 (privacy policy, 404, extra landing pages and so on). The MoU quotes those separately, so flag such requests to the user instead of just building them.

## The Aditya Birla partnership (the main thing that sets the client apart)

Where it must appear:
- **Home:** a badge in the hero and a point in "Why us". In V1 and V2 the hero badge (and the hero eyebrow) are hidden on phones under 768 px (user decision, 23 Dec 2026); on phones the partnership still shows in the aluminium section, "Why us", the mobile menu and the footer.
- **Page 8:** a full page of its own.
- **About:** a partner section with the certificate and logo.
- **Kitchen overview (7), carcass materials (10) and gallery (23):** aluminium shown as an option, with a cross-link to page 8.
- **Footer:** a partner line on every page.

Rules:
- Use the Aditya Birla name, logo and certificate only as the client supplies and approves them (MoU clause 14). The partner's usage terms are still to be confirmed.
- Until the official partner logo arrives, show a **text badge** ("Aditya Birla aluminium kitchen partner"). Never draw, recreate or download an Aditya Birla logo, and never make up a certificate image.
- Don't invent model names, finishes or warranty terms for the aluminium range; those come from the client. Use generic descriptions until then.

## Lead capture (shown in the mockups; forms are visual only)

- **Book a visit** button in the header on every page.
- Floating **WhatsApp** button on every page, plus **click-to-call** on mobile.
- An enquiry form on every service page, using the fields the proposal gives (see pages 7, 14 and 18).
- The aluminium form (page 8) is visibly tagged "Aluminium kitchen".
- A separate form for architects and builders.
- A visit booking form with date and time slot (pages 3 and 6).
- No backend. Submitting a form only shows a demo success state.

## Design direction

- **A premium interiors brand, mobile-first** (MoU clause 3). Photo-led and calm, with generous white space. Materials and finishes should feel tactile.
- **No client logo, colours or company profile yet.** Until they arrive, propose a palette and type pairing and keep them as CSS variables in one stylesheet, so swapping them later is one edit.
- **Don't use WebSpider's own look from the PDFs** (charcoal and lime green, the WebSpider logo). That is the agency's brand, not the client's.
- **Images:** Pexels stock photos (free for commercial use) until the client sends real photos and videos. `tools/fetch_images.py` downloads and converts them, and `designs/README.md` lists every Pexels ID. View each photo before using it: no visible brand logos, no faces as the focus. The MoU excludes photo and video shoots, so the live site will use the client's own photos.
- **Must be buildable in WordPress:** standard sections, Google Fonts, light vanilla JS. Nothing a WordPress theme can't reproduce.
- **Use templates, not 25 one-off designs.** The MoU scope is "custom home page design and inner page templates". Design the home page first, then a few inner templates, and fill each page with its own real content. Suggested grouping:
  - Overview template: pages 7, 8 (with the partner treatment added), 14, 18, 19, 21 and 22.
  - Guide/comparison template: pages 9, 10, 11, 12, 13, 15, 16, 17 and 20.
  - One-off designs: pages 1–6, 23, 24 and 25.
- **Navigation** is built from the six groups above. The header always carries Book a visit.
- **No on-page "mockup" or "placeholder" labels.** Track version and round in folder names, the `<title>` and `STATUS.md`.

### The two home page directions (22 Dec 2026, awaiting the client's choice)

Both carry the same content and the same footer markup. On 23 Dec 2026 the user moved work to V1: its header now differs from V2 (no top bar; desktop dropdowns with a section label, one-line link descriptions and a photo card; descriptions and cards are hidden in the mobile menu). V2 is unchanged.

- **V1 "Warm Atelier"** (`designs/v1/`): light and editorial. Ivory `#F5F0E8`, walnut `#2B2420`, bronze `#A87B4F` (buttons use `#8A6239` for contrast), sand `#EADFCF`. Cormorant Garamond headings, Manrope body. No top bar; a fixed transparent header over a full-screen photo hero (entrance motion, walkthrough link, frosted trust band) turns solid ivory on scroll. Below it (23 Dec 2026): two-column section heads, full-photo service cards, aluminium benefit tiles, a dark "Why Rauma" band over the factory photo, a centre photo mosaic, a five-column project mosaic, a rating card with paired quotes, a photo-backed trade band, card-style FAQ with a WhatsApp help card and a compact booking form. Sections fade up on scroll ([data-reveal] + main.js). Section padding is height-aware so each home section fits one desktop screen (checked at 1536x735, 1366x657 and 1920x960).
- **V2 "Graphite Showroom"** (`designs/v2/`): dark and modern. Graphite `#15171A`, aluminium `#C9CED4`, champagne `#C6A46C`, light bands `#F2F2F0`. Outfit headings, Inter body. Fixed transparent header, full-screen photo hero (the same `hero-atelier.webp` as V1, with a slow drift) with a quick-book card and the numbers in a frosted band over its bottom, bento services, aluminium vs plywood tabs, machine vs hand-pressed table (its own section), scrolling projects row. On 23 Dec 2026 the user asked for every V1 improvement in V2 too: no line under the header, richer dropdowns, two-line hero heading, walkthrough link, height-aware spacing so each section fits one desktop screen, scroll reveal, and the hero badge and eyebrow hidden on phones. The stock hero clip (`images/hero-loop.mp4`) is kept as a spare.
- Once the client picks one, build every other page in that folder only. The other stays for reference. If the client asks to combine them, record exactly what in `designs/feedback.md` before changing anything.

## Content rules

- **WebSpider writes all the copy** (MoU clause 5), so mockups carry real draft copy, never lorem ipsum. For inner pages, the design and the content are approved in the same round (Days 4–8).
- **Write in plain language** for a buyer comparing a factory-made product with a local carpenter's work.
- **Make pages easy for Google and AI search to read:** one clear H1 per page, opening lines that answer the question first, FAQ blocks phrased as questions, and comparison data in HTML tables (never as images). Pages 10, 11, 12 and 16 need comparison tables; start from the samples on proposal p. 6.
- **Fill unknown facts with realistic demo values** (address, phone, years, project counts, warranty years, reviews) so pages look finished. Keep them consistent across pages and list every one in `designs/README.md` under "Demo values to replace", together with the stock images to replace.
- **Demo reviews are only for mockups.** They must be replaced with the client's real reviews before anything goes live.

## Folder structure

```
project-details/                client documents and inputs (read-only; git-ignored)
temp/                           raw stock downloads (git-ignored)
tools/                          fetch_images.py, check_links.py (see "Tools")
STATUS.md                       approval status of every page (see below)
designs/
  index.html                    client-facing picker: links both home directions (later: review hub for all 25 pages)
  README.md                     demo values, stock photos (Pexels IDs) and fonts to replace, for both directions
  feedback.md                   client feedback, newest first, with dates and what changed (create when feedback arrives)
  v1/                           direction 1 "Warm Atelier"
    index.html                  page 1, Home
    <folder>/index.html         every other page, at the folder given in the page table
    css/style.css               design tokens (:root variables) first, then components, then responsive rules
    js/main.js                  shared behaviour, identical in v1 and v2
    images/
  v2/                           direction 2 "Graphite Showroom", same layout
  archive/<vN>-round<N>/        copy of a folder exactly as the client saw it, made before changing it
```

- `v1` and `v2` are **competing design directions**, not revision rounds.
- Create files and folders when they are needed, not ahead of time.
- All paths are relative, and internal links end in `index.html`, so pages work when opened from disk and on any static host.
- Each direction folder is self-contained: no paths that point into another folder. `js/main.js` must stay identical in both: edit one, then copy it to the other.
- Links to pages not built yet point at their future path and carry `data-page="<page name>"`. Demo-only actions (calls, WhatsApp, maps, videos, social links) carry `data-demo="<what it would do>"`. `main.js` shows a short note for both instead of navigating. When a page is built, remove its `data-page`.
- **Never change what the client has already seen without keeping a copy.** Before editing a folder that was sent, copy it to `designs/archive/<vN>-round<N>/`.
- The header, footer and floating WhatsApp/call buttons are shared and must be identical on every page. Change them in one source and copy them to every page; write a small sync script once there are several pages. Never hand-edit a single page's copy.

## Approval workflow and limits

Timeline (MoU clause 6), counted from the day the advance payment **and** the client inputs arrive:

| Stage | Working days |
|---|---|
| Home page design and approval | 1–3 |
| Inner page design and content | 4–8 |
| Development, forms and SEO setup (WordPress, not this folder) | 9–11 |
| Testing, client review and go-live | 12 |

1. **Home page first.** It locks the design system: header, footer, buttons, cards, forms and tables.
2. **Then the inner templates**, filled with each page's content.
3. **The client gives feedback within 2 working days** of each review, through one point of contact. Client delays push the timeline back by the same number of days.
4. **Revision limits (MoU clause 8):** up to 2 rounds on the home page design, and 1 consolidated round per inner page and its content. Changes after approval and pages beyond the 25 are quoted separately. **When a request goes past these limits, flag it to the user** instead of quietly doing it.
5. **Mark a page `approved` only when the user says the client approved it in writing.** Email or WhatsApp counts (MoU clause 17).

`STATUS.md` has one row per page with these columns: # | Page | Version | Status | Rounds used | Client feedback | Date. Status values are `draft`, `sent for review`, `changes requested` and `approved`. Update `designs/index.html` whenever `STATUS.md` changes.

## Before sending anything to the client

- Check every page at 375 px, 768 px and 1440 px. For headless Chrome screenshots, use `--window-size=1440,<height>` for desktop. For phone width, load the page inside a 375 px-wide iframe wrapper, because headless Chrome enforces a minimum window width.
- The header, footer and floating buttons are identical across pages, and `python tools/check_links.py` reports OK.
- Every page ends with Book a visit or WhatsApp, every service page has an enquiry form, and the partner badge or line appears wherever the partnership section above lists it.
- No lorem ipsum, and every demo value is logged in `designs/README.md`.
- No confidential MoU content (fee, payment terms, GSTIN) appears on any page.
- **Ask the user before sharing or publishing anything outward**, whether that is a zip to the client, a hosted preview link or a Claude artifact.

## Tools

- `python tools/fetch_images.py` downloads the chosen Pexels photos into `temp/stock/` and writes WebP copies into both `images/` folders. It also builds V2's looping hero clip, which needs ffmpeg. To change a photo, edit the `PHOTOS` table and re-run.
- `python tools/check_links.py` checks every local `href`/`src`, anchor, sprite icon and CSS `url()` in `designs/`. It must report OK before anything is sent.
- **Python note:** Pillow is installed in the user site-packages, so run these scripts with plain `python`, not `python -I`.
- **Interaction check:** load the page in an iframe from a small harness page with `--allow-file-access-from-files --virtual-time-budget=15000 --dump-dom`, script the clicks, and print the results into the DOM. Smooth scrolling does not advance under virtual time, so check the projects scroller by hand.

## Still needed from the client (MoU clause 7)

- Logo, brand colours and company profile.
- Aditya Birla partnership certificate, partner logo and usage guidelines.
- Aluminium kitchen range: models, finishes and warranty terms.
- Photos and videos of the centre, factory, machines and projects.
- List of materials, finishes and hardware brands.
- Sunroof and lighting product range.
- Warranty terms and customer reviews.
- Domain and hosting login, if already bought.

The mockups also need these, which clause 7 doesn't list: the exact brand name, city and address, phone and WhatsApp number, and timings.

When an input arrives, save it in `project-details/` and replace the matching demo values in the next version.

## Current status

**22 Dec 2026:** the MoU is dated today. No client inputs yet; `project-details/` holds only the proposal and the MoU.

- Home page built in two directions: `designs/v1/index.html` (Warm Atelier) and `designs/v2/index.html` (Graphite Showroom), with the picker at `designs/index.html`. Both have been checked at 375, 768 and 1440 px, interaction-tested, and pass `tools/check_links.py`.
- Status: draft, ready for the user's internal review. Nothing has been sent to the client.
- Next: the user reviews and sends the picker to the client, who picks a direction (home page round 1 of 2). Then build the inner templates in the chosen folder.
