# Claude Code kickoff prompt

Open Claude Code in this folder and paste:

```text
Project: ledger-legends-office, the animated 3/4 office view for Ledger Legends.
Read docs/OFFICE.md and docs/CHARACTERS.md first; they are the source of truth (floor
plan v2, rooms, routes, cast, statuses). Then read docs/fun-layer.md and art/antics.json:
every antic, sci-fi event, spooky event, celebration, shift and firing beat, with
storyboards and timing. Where fun-layer.md disagrees with OFFICE.md or CHARACTERS.md,
the v2 docs win; list each conflict in your plan instead of guessing.
Reference art is in art/ and reference/ (reference/v1-* is the superseded first layout).

Start in Plan Mode. Do not write application code yet.

Scope for this session: v1 of the office.
- This repo (public) never stores client data, credentials or real client names.
- The 3/4 office scene from the v2 floor plan in docs/OFFICE.md (hallway, doors,
  routes), on a 16 px tile grid: temps 16x16, bosses 20x20, whole-number scaling only.
- Placeholder art comes from art/sprites.json and art/tileset.png; keep the JSON as
  the editable source and regenerate PNGs with tools/render_art.py.
- Temps at desks, the two bosses in the Review office, the Breakdown Room with each
  temp's crash-out, and the v1 events in art/antics.json.
- A demo mode that drives the scene from a fake event feed, with a visible DEMO
  banner. Mock activity must never look like real engine activity.
- A clean status interface using the six statuses in docs/CHARACTERS.md (broken,
  waiting, review, closed, working, idle) so the feed in feed-endpoint/ can replace
  the demo data later without touching rendering.

Build the event system so every event in art/antics.json can plug in later as data:
scheduling, the budget, pause rules, eligibility, day/night and shift change. In v1,
implement only the events marked "v1"; the rest are v2 content, not new plumbing.

First evaluate https://github.com/pixel-agents-hq/pixel-agents against the current
source (record the commit) and recommend: extend it, or build a small renderer.
Check art and code licenses separately.

Out of scope: work-status efficiency, any QuickBooks or engine connection, hosting.

Cadence: restate scope, propose a file tree, then build unit by unit. Show it running
in a browser with screenshots as evidence. Stop for approval before each unit.
```

Want the fun layer sooner? Change "implement only the events marked v1" to name the
extra events you want, or move them to "v1" in `art/antics.json`.
