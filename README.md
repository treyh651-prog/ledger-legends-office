# Ledger Legends Office

The animated "office" view of Ledger Legends staff. It is a separate project from the bookkeeping app (`treyh651-prog/ledger-legends`) and shares no code with it.

See `docs/OFFICE.md` for the building and floor plan, and `docs/CHARACTERS.md` for the cast and how they behave. To start building, paste `KICKOFF.md` into Claude Code.

## What's here

| Path | What it is |
| --- | --- |
| `docs/OFFICE.md` | The building, floor plan v2, rooms and routes (source of truth) |
| `docs/CHARACTERS.md` | The two bosses and 20 temps, behavior and statuses (source of truth) |
| `docs/office-design.md` | The full original design doc: purpose, build phases, look and feel, art spec, staff, bosses, daily rhythm, antics, Breakdown Room, honesty rules, constraints and open questions. Written before v2 |
| `docs/fun-layer.md` | Shifts, firing and hiring, crash-outs, and every antic, sci-fi and spooky event, with the rules that keep fun from hiding real problems. Written before v2; its note at the top lists what still conflicts |
| `art/antics.json` | All 38 fun events as data: when each can run, who's in it, a beat-by-beat storyboard, timing, v1 or v2 |
| `art/sprites.json` | Editable pixel maps for all 22 characters (temps 16x16, bosses 20x20) |
| `art/sprites/` | Each character as a PNG at native size and at 4x |
| `art/cast-contact-sheet.png` | All 22 characters on one sheet |
| `art/tileset.png`, `art/tileset.json` | Placeholder 16 px tiles: walls, floors, desk, boss desk, chair, plant, monitor, vault door, coffee machine |
| `art/scale-test.png` | Temps and bosses against a desk and the back wall at 4x |
| `reference/*.dc.html` | Source of the cast sheet and the first 3/4 mockup (colors, props, placement) |
| `reference/v1-layout.json`, `reference/v1-floor-plan.png` | The first floor plan, superseded by v2 in `docs/OFFICE.md` |
| `tools/render_art.py` | Regenerates every PNG in `art/` from `sprites.json` (Python and Pillow) |
| `tools/extract_sprites.js` | Rebuilds `sprites.json` from `reference/cast-sheet.dc.html` |
| `tools/render_layout.py` | Regenerates the v1 reference layout |
| `KICKOFF.md` | The prompt to paste into Claude Code |

All art is placeholder, drawn to one spec so final art can replace it file for file. To change a character, edit its rows in `art/sprites.json`, then run `python3 tools/render_art.py .`.

## feed-endpoint/

`business-feed.ts` and its test were taken out of the bookkeeping app. They held the `GET /api/business-feed` route, which gave the office each client's live status: broken, waiting, review, closed, working or idle. Without it, the office runs on demo data.

The code reads the bookkeeping app's Postgres database, so it only runs inside that app. It's kept here for reference in case you ever reconnect the two. To bring it back, restore the route in the app (see commit `0ff34fe` in `ledger-legends`) and set the same `BUSINESS_FEED_TOKEN` on both sides.
