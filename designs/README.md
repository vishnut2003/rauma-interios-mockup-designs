# Rauma Interior: home page designs

Two home page directions for the client to choose between. Open `index.html` (the picker) in a browser.

| Folder | Direction | Look | Fonts |
|---|---|---|---|
| `v1/` | Warm Atelier | Light, editorial. Ivory, walnut, bronze | Cormorant Garamond + Manrope |
| `v2/` | Graphite Showroom | Dark, modern. Graphite, aluminium silver, champagne | Outfit + Inter |

Both carry the same content, in the same order. Fonts load from Google Fonts, so the pages need an internet connection to show the right type; without one they fall back to system fonts.

## Demo values to replace

These appear on both directions. Real values come from the client (MoU clause 7). Replace each one in both folders.

| Demo value | Where it appears | Replace with |
|---|---|---|
| Brand shown as the text wordmark "RAUMA / INTERIOR" | Header, footer, favicon "R" | Client's logo files and confirmed brand name |
| Phone and WhatsApp `+91 98765 43210` | V2 header, visit section, footer, mobile bar, every WhatsApp button | Real phone and WhatsApp numbers |
| Email `hello@raumainterior.com` | Visit section, footer | Real email |
| Address "Plot 14, Main Ring Road, Industrial Area Phase 2" and the "Main Ring Road" map label | Visit section, map, footer | Real address and a Google Maps embed |
| Timings "Mon–Sat, 10:00 am – 7:30 pm; Sunday by appointment" | V2 quick-book card, centre section, visit section, footer | Real timings |
| "Free parking", "right outside the centre" | Centre section, visit section, V2 quick-book card | Real parking details |
| "15+ years" making modular interiors | V1 trust strip, V2 numbers strip | Real years in the trade |
| "2,500+ homes" delivered | V1 trust strip, V2 numbers strip | Real count |
| "Up to 10 years" warranty on boards and carcasses, "1 year on installation" | Trust/numbers strip, Why us, FAQ | Real warranty terms, including the aluminium partnership warranty |
| Google rating "4.8 from 320+ reviews" | Reviews, V2 numbers strip | Real Google rating and count |
| Reviews by "Neha & Arjun S.", "Ramesh K.", "Priya M." and the video review ("Video review · 1 min") | Reviews section | **Real customer reviews. The sample reviews must never go live.** |
| "Starts at about ₹1.5 lakh" for a typical 2 BHK kitchen | FAQ | Real starting price, or remove the figure |
| "3–4 weeks: 2–3 weeks in the factory, 2–4 days of fitting" | FAQ | Real timelines |
| "Confirmed on WhatsApp within two working hours" | Booking forms | Real response promise |
| Time slots 11:00 am, 1:00 pm, 3:00 pm, 5:00 pm, 6:30 pm (V2 quick-book: 11 am, 3 pm, 6 pm) | Booking forms | Real visit slots |
| "2-minute walkthrough" video | Experience centre section | The client's real walkthrough video |
| Six project cards (names, home type, layout, material, finish) | Projects section | Real projects |
| Social links point to the generic Instagram, Facebook and YouTube home pages | Footer | Client's profile links |

Content taken from the proposal (not demo values): the aluminium benefits and "best for" list, the aluminium vs BWP plywood comparison (proposal p. 6), the machine-pressed vs hand-pressed comparison (proposal p. 6), the five "why us" points and the experience-centre items.

**Aditya Birla partnership:** shown as text only ("Aditya Birla aluminium kitchen partner"). There is no logo or certificate image. Add the official partner logo and certificate only once the client supplies them and confirms the usage terms (MoU clause 14).

## Stock photos to replace

All photos are from Pexels (free for commercial use). The ID is the number in `pexels.com/photo/<id>`. They are downloaded and converted by `python tools/fetch_images.py`.

| File (in `images/`) | Pexels ID | Used for | Replace with |
|---|---|---|---|
| `hero-warm.webp` | 35021550 | Spare (was the V1 hero until 23 Dec 2026) | — |
| `hero-dark.webp` | 6903160 | Spare for V2 (not used on the page yet) | — |
| `hero-atelier.webp` (V1 and V2) | — (AI-generated, supplied by WebSpider on 23 Dec 2026; not from Pexels, not written by `fetch_images.py`) | V1 and V2 heroes and both picker cards | Client's own photo of the centre's kitchen display. It shows a kitchen that does not exist, so it must not go live |
| `hero-loop.mp4` + `hero-loop-poster.webp` | video 29466032 | Spare (was the V2 hero video until 23 Dec 2026; to bring it back, swap the hero `<img class="hero-media">` for a `<video class="hero-media" autoplay muted loop playsinline>`) | Short clip of the experience centre |
| `kitchen-wood.webp` | 30857234 | Modular kitchens card or tile | Client's wood-based kitchen |
| `kitchen-aluminium.webp` | 32177980 | Aluminium feature, V2 Kitchens menu | Client's aluminium kitchen display |
| `wardrobe.webp` | 37797447 | Wardrobes card or tile | Client's wardrobe |
| `skylight.webp` | 20111726 | Sunroof card or tile | Client's sunroof or skylight project |
| `lighting.webp` | 7166945 | V2 lighting tile | Client's lighting project |
| `factory-cnc.webp` | 7480234 | Why us / machine-pressed panel | Client's own factory machines |
| `samples-laminates.webp` | 6568684 | Experience centre | Samples at the centre |
| `samples-wall.webp` | 7505560 | Experience centre | Samples at the centre |
| `centre-walkthrough.webp` | 35443238 | Walkthrough video cover | Still from the centre video |
| `project-wood-kitchen.webp` | 14615701 | Project card | Real project |
| `project-alu-grey.webp` | 32177985 | Project card, video review cover | Real project |
| `project-alu-white.webp` | 7515855 | Project card | Real project |
| `project-wardrobe.webp` | 35189675 | Project card | Real project |
| `project-crockery.webp` | 32178151 | Project card | Real project |
| `project-lighting.webp` | 26886878 | Project card | Real project |

## What works on the pages (demo only)

- **Forms** (booking, V2 quick-book) check the required fields, then show a thank-you message. Nothing is sent anywhere.
- **Links to the other 24 pages** show a short note ("This page comes next: …") instead of opening, because those pages are not built yet.
- **Call, WhatsApp, email, map, social and video buttons** show a note describing what they will do, so nobody dials or messages the demo number by mistake.
- **Menus, FAQ, project filters, time-slot chips**, and in V2 the comparison tabs and project scroller, all work as they will on the live site.

## Checks

- `python tools/check_links.py` must report OK.
- Check pages at 375, 768 and 1440 px before sending (see CLAUDE.md).
