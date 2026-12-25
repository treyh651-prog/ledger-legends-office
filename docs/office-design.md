# Ledger Legends Office View — Design Doc

Last updated 2026-10-28. Converted from the original design doc.

> **Written before the v2 docs.** `docs/OFFICE.md` and `docs/CHARACTERS.md` are newer and win where they differ, notably the floor plan (v2 is a connected building with a hallway, Meeting room, dev wing and Server room), the Watchtower (now a camera wall onto the Breakdown room) and staffing (all 20 temps have their own desk and clients). `docs/fun-layer.md` lists the open conflicts.

## Purpose

The office view is an animated, internal-only window onto the Ledger Legends engine: agent staff work client books on a pixel-art floor, and anything stuck or broken is visible at a glance.

- **Who it's for:** the two accountants. Never shown to clients.
- **Status:** the scene and art are built now in this repo, driven by a labeled demo feed. It connects to the engine once Phase B is closing real books in sandbox.
- **Starting point:** extend Pixel Agents rather than build from scratch, unless inspection shows it can't support the states below.
- **Success test:** an accountant can open the floor and know within five seconds whether anything needs them.

## Build phases

The office is built in two phases so the honest core works before the fun layer piles on.

- **v1, the honest core:** 3/4 office scene and tileset, desks, Breakdown Room, Review office, the engine ping, the two bosses, a first batch of temps, and three or four antics (sleeping, ping-pong, paper airplanes, printer standoff).
- **v2, the fun layer:** noon and midnight shifts, firing and hiring, the full roster of 20, sci-fi events and spooky nights.
- **Until the engine exists:** a labeled demo mode drives the scene from a fake event feed, with a visible DEMO banner. Mock activity never looks real.
- **Work status design** (status strip, alerts, efficiency) is a separate later pass.

## Floor layout

Rooms exist only where a client actually waits or something needs a person; onboarding and import are a doorway, not a room.

![First floor plan, superseded by v2 in docs/OFFICE.md](../reference/v1-floor-plan.png)

Healthy work never leaves the desks except to reach the Review office and then the Archive. A client in the Watchtower, Waiting room or Breakdown Room is the floor telling you where to look. A Vault panel (not a room) shows each client's QuickBooks connection health.

## Look and feel

Dark blue walls and gold-brown wood set a warm, old-firm feel; the floor and characters must stay lighter so the crew pops against the walls.

**Camera: 3/4 top-down.** The room stays square to the screen; you see one back wall per room and the top and front of every desk. Temps sit behind their desks facing you. Chosen over isometric because it needs far less art and fits Pixel Agents' grid.

| Element | Color (placeholder hex) | Note |
| --- | --- | --- |
| Walls | Company dark blue (#1B2A4A until the real hex is set) | Swap in the brand hex |
| Wall trim and lettering | Ledger gold #D4A84B | Logo, frames, lamp brass |
| Desks | Gold-brown #A67C3D | Lighter top edge for depth |
| Chairs | Darker brown #6E4E26 | Reads separately from desks |
| Floor | Warm light wood #C9B28A or muted blue-gray carpet #5B6A82 | Must be lighter than the walls |
| Characters | Varied, mostly mid and light tones | Avoid navy clothing, which vanishes on the walls |
| Alert red | Breakdown Room only | Nowhere else on the floor |

**Decor:**

- **Plants:** snake plants by the door, a big monstera in the corner, hanging pothos over desks, and the drooping overwatered fern (Ferngus keeps snapping at it).
- **Hall of Legends wall:** gold-framed pixel portraits of each staffer, plus an Employee of the Month frame earned by real data, such as most closes with zero breakdowns.
- **Window:** a Denver mountain view that follows real local time, from sunrise to a night skyline. Desk lamps switch on after dark.
- **Vault door:** a round vault door in the wall whose light shows connection health (green connected, amber expiring soon). It never shows secrets.
- **Close board:** a corkboard with the real month-end count, such as 14 of 22 closed, and a countdown to month end.
- **Library touches:** shelves of leather-bound ledgers, brass desk lamps, filing cabinets, a wall clock.
- **Break room:** coffee machine, water cooler, ping-pong table, microwave, fridge covered in notes.
- **Seasonal:** holiday decor that goes up and comes down on its own.
- **Logo:** Ledger Legends in gold lettering on the main wall.

## Art spec

Every sprite and tile follows one spec, so placeholders and final art are interchangeable without code changes.

| Item | Spec |
| --- | --- |
| Tile grid | 16 px native |
| Temps | 16 x 16 px, one body, chunky cartoon proportions |
| Bosses | 20 x 20 px, so they loom over the temps |
| Desk | 2 tiles wide: 32 px top surface plus a 32 px front face |
| Back wall | 3 tiles tall (48 px) with a 2 px gold trim line at the bottom |
| Render scale | Whole-number scaling only (3x or 4x), nearest-neighbor, no smoothing |
| Facing | Down, up and side; the other side is a mirror flip |
| Outline | Near-black #16121f on every character |
| Light | From the top left; shadows on the lower right |
| Core palette | Wall #1B2A4A (swap for the brand hex), gold #D4A84B, desk #A67C3D and #C8995A, chair #6E4E26, wood floor #C9B28A, crash-out red #C0392B (Breakdown Room only) |
| Files | One PNG sprite sheet per character, one row per animation, frames left to right; pixel maps kept as JSON source |

**Animations per temp (parked until the office is final):** sit and type, walk in three directions, break pose, sleep, crash-out, fired walk with a box. Bosses add a patrol walk and an approve gesture.

## Staff and shifts

A roster of 20 multiverse temps rotates through 5 to 10 desks, in two 12-hour shifts that change at noon and midnight.

- **Desks own the books.** Each desk holds a fixed set of client books. Whichever temp is on shift at that desk works them, so nothing real moves when crews swap.
- **One character per running agent.** The on-shift temps wear the real agents. If three closes run at once, three temps are typing.
- **Shift change:** the incoming crew arrives through the dimensional elevator and the outgoing crew clocks out.
- **Client codes on screen** (LL-014), never business names.
- **Visibly not human.** Temps are cartoon creatures and objects; the two accountants are the bosses (below).

**The roster (20):**

| Temp | What they are | Crash-out |
| --- | --- | --- |
| Vexl | Brain in a jar on a rolling chair | Jar fogs and bubbles |
| Margaret | Lobster in a pantsuit, Dimension 9 | Goes red, snaps at nothing |
| Glorp | Gelatinous cube full of office supplies | Melts into a puddle |
| Kevin | All-powerful cosmic entity, unpaid intern | Turns giant, shrinks back embarrassed |
| Unit 7 | Sentient vending machine on payroll | OUT OF ORDER, coins spill |
| Clipboard Wraith | Hooded shadow that wants a signature | Flickers like bad reception |
| Spore Council | Three mushrooms deciding by committee | Argue and puff spores |
| Zib-Zab | Six-armed alien, four coffees | Spills all four at once |
| Tim | Small moon with a face | Eclipse, goes dark |
| Grandmaw Squelch | Many-eyed horror who knits sweaters | Every eye spins |
| Chad Prime | A slightly different Chad each day | Glitches between versions |
| Pip | Toaster with anxiety | Smoke and burnt toast |
| The Void | Apologetic black hole in a necktie | Room swirls into him |
| Nebula | Stardust cloud in glasses | Rains on her desk |
| Bartholomew | Crystal being who throws rainbows | Cracks appear |
| Ferngus | Carnivorous plant, newly vegan | Snaps at the office fern |
| Sheila | Time-traveling pterodactyl | Screeches, flaps in circles |
| Doug | Several raccoons in a trench coat | Coat drops, raccoons scatter |
| Mold-ridge | Ever-growing sourdough starter | Overflows the jar |
| Commodore Fizz | Space captain made of soda bubbles | Goes flat |

**Fired and hired:**

- Each temp has a small base chance of being fired; every Breakdown Room visit that month raises it.
- Firings happen only at shift change, never mid-task. The temp packs a box (plant, mug) and walks to the elevator.
- A new temp arrives from the roster pool and takes the same desk and its books.
- Fired temps are recycled into the pool. A returning temp may show up in a bad disguise.
- A desk that keeps getting new hires is a hint its work keeps breaking.
- **Breakdown history lives on the desk, not the temp.** Firing a temp never resets it, so a desk with a pattern of crashes keeps showing it.

## Accountants and review

Both real accountants are the bosses, review everything, and either one can approve a close with a single sign-off. Their characters:

- **The Fallen (the owner):** an angelic demon with a cracked gold halo, horns, one white wing and one black, red eyes and a flaming sword. The halo flares when a close is approved.
- **The Leviathan (the other accountant):** a crowned abyssal jellyfish with fangs, red eyes and a scythe. The lights dim as it drifts past.

Both sit at gold-trimmed desks on the purple rug in the Review office.

- **Their walk mirrors their real activity.** Opening a client's review walks their character to that staffer's desk. Investigating an anomaly takes them to the Watchtower; checking an error, to the Breakdown Room.
- **Patrol when free.** Not reviewing anything means strolling the floor, glancing over shoulders, stopping for coffee.
- **Claiming.** An accountant standing at a desk has claimed that close. The other sees it is taken and moves on, so nobody approves something the other is rejecting.
- **Single sign-off.** First accountant to the desk approves; the folder goes to the Archive.
- **Optional warning badges.** Big-stuff items (large adjustments, closed-month changes, voids, equity or debt accounts, forced reconciliations, sales tax or payroll, overridden flags, first closes) can show a badge before approval. No second signature required.
- **Audit trail.** Every approve or reject is logged with who, when and why.

## Daily rhythm

On-shift temps look busy all month: real work during close, ambient busywork the rest of the time, with breaks in between.

- **Real work:** temp at their desk typing, with an open folder showing the client code. Only while a real process runs.
- **Ambient busywork:** generic paperwork, no client code. Pure animation, no credits used.
- **Breaks:** coffee, water cooler, ping-pong, then back to the desk.
- **Shifts:** crews swap at noon and midnight through the elevator.
- **Lighting follows real Denver time,** whichever crew is on: daylight in the window by day; after dark the window goes black, desk lamps switch on, and the spooky events can start.
- **Liveness gate:** busywork and antics run only while the engine answers a local ping, about once a minute, no credits. If it stops answering, the whole crew walks to the Breakdown Room.
- **Override:** any real error sends that temp to the Breakdown Room, whatever they were doing.
- **Shift change never interrupts real work.** A temp mid-task stays until it finishes, then clocks out late.

## Office antics

Random, harmless moments happen for no reason, giving the floor personality without ever being mistaken for a real signal.

**Workplace antics:**

| Antic | What happens |
| --- | --- |
| Sleeping | A nap at the desk with Zzz bubbles, on breaks only |
| Spitballs | A sneak attack across desks; the victim looks around confused |
| Dancing | A dance-off by the water cooler that others join |
| Fighting | A cartoon dust-cloud brawl with stars and papers, until a boss walks over and it stops instantly |
| Printer standoff | Two temps stare down a jammed printer; one kicks it and it works |
| Microwave incident | Something smelly gets reheated; the break room empties |
| Paper airplanes | A plane drifts across the floor; another answers |
| Ping-pong | A quick rally on break |
| Hire-date cake | Everyone gathers, then back to desks |

**Sci-fi events:**

| Event | What happens |
| --- | --- |
| Rift jump | A temp opens a purple-gold rift and steps through to the break room |
| Teleporter pad | Someone beams in from the corner with a shimmer |
| Gravity glitch | Everyone floats for a few seconds, then thuds back down |
| Parallel visitor | A temp's double walks in; they stare; the double leaves |
| Tiny UFO | Abducts someone's coffee mug |
| Time loop | The same moment replays three times; one temp notices |
| Cloning mishap | Two Kevins for ten seconds, then one pops |
| Hologram meeting | Blue figures flicker over a desk |
| Window events | Meteor shower, passing space whale, a second moon |
| Robot vacuum | Wanders, bumps into chairs, gets kicked |

**Spooky nights (after dark only):**

| Event | What happens |
| --- | --- |
| Ghost printing | The printer prints one blank page at 3:33 |
| Ghost elevator | It dings and opens on no one |
| Spinning chair | An empty chair turns slowly |
| Bolder Wraith | The Clipboard Wraith appears behind more people |
| Eyes in the dark | Grandmaw Squelch's eyes glow when the lights dim |
| Archive fog | Fog rolls along the Archive floor |
| Window shadow | Something too big to be a bird passes |
| Vault creak | The vault door opens an inch, then shuts |
| Phantom footsteps | Dust puffs cross an empty floor |
| Extra desk | A desk appears in a corner, gone by morning |

**Celebrations tied to real events:** a high-five when a boss approves a close, and a cheer when the month's last close lands in the Archive.

**Rules for antics:**

- Never in the Breakdown Room, and never red, alarms or bells. Those belong to real problems.
- Spooky effects use cold blue and green, never the Breakdown Room's red or its flickering lamp.
- Sleeping must look nothing like a crash-out: at the desk, Zzz bubbles, breaks only.
- Antics use only temps on a break or doing ambient busywork. Real work is never interrupted.
- If anyone is in the Breakdown Room, antics pause.
- No client codes or real data in any antic.
- **Antic budget:** one antic on screen at a time and a few per hour, so they stay surprising.

## Breakdown Room

A staffer whose software broke goes to the Breakdown Room to "crash out," so a real failure is impossible to miss.

- **Triggers:** process crashed, timed out, lost its QuickBooks connection, failed the same step repeatedly, or the engine stopped answering its ping (whole crew goes).
- **What they carry in:** a note naming what broke and for which client code. Clicking the character shows the actual error and the last few log lines.
- **Getting noticed:** a badge count on the room, plus a nudge if anyone has been there longer than about 15 minutes.
- **Leaving:** a staffer walks back to their desk only after the run is retried or fixed and actually working again. Never on a timer.

The three "stuck" places mean different things and need different people:

| Place | What it means | Who acts |
| --- | --- | --- |
| Breakdown Room | The software broke | Fix the system |
| Watchtower | The numbers look wrong | An accountant reviews the books |
| Waiting room | The client owes us something | Nudge the client |

## Honesty rules

The floor is only useful if it never hides a problem, so these rules override every animation choice.

1. Status comes from engine events (API results, anomaly checks, staged writes), never from an agent saying it is done.
2. A client-code folder on a desk means real work is running. Generic paperwork means it is not.
3. Busywork and antics run only while the engine answers its ping.
4. Any real error sends that staffer to the Breakdown Room, overriding everything else.
5. Red, alarms and bells are reserved for real problems. Antics never use them.
6. Staff count matches real concurrent agents when work is running.
7. Accountant characters move only to reflect what the real accountant is doing, or patrol when free.
8. Every state has a written definition before it is built (see open questions).

## Constraints

The office view sits on top of the engine and must not weaken any of the engine's security or business rules.

- **Rooms are not isolation.** Client separation is enforced by per-client tokens, working directories and processes. Rooms and desks are only labels.
- **Separate repo****.** Its own private repo, never the storefront repo and never on Railway. It holds no client data or credentials and talks to the engine only through a local status feed.
- **Local only for v1.** Pixel Agents' token-bearing URL stays private on localhost. Remote or phone access is a separate security project.
- **Every QuickBooks write is staged.** Nothing writes to a client's books until an accountant approves.
- **Vault shows health, never secrets.** Connection status per client (connected, expiring soon, needs re-auth), never token values.
- **Authentication to verify.** Check Anthropic's terms on running client work through Claude Code versus API credentials before live client data flows through it.
- **Internal only.** No AI or automation in client-facing copy, so no screenshots of the floor in sales material.
- **Licensing.** Pixel Agents is MIT. Check artwork licenses separately before using any art.

## Parked and open questions

**Parked** **for later****:**

- Character animations (typing, breaks, crash-outs, antics) until the office is final.
- Real all-month work: rolling categorization, receipt matching, collections prep, quality review.
- A no-AI daily heartbeat: a plain script checking each client's QuickBooks connection once a day.

**Open questions:**

- [ ] Write the state definition table: exactly what puts a client in each room and what counts as stuck.
- [ ] Do categorizing and reconciling run as one batch, or take real time per client?
- [ ] Exact desk count per shift (5 to 10) and how client books are split across desks.
- [ ] Base firing chance and how much each Breakdown visit raises it.
- [ ] How often antics and spooky events fire, so they stay surprising.
- [ ] Is desk-only review acceptable for v1, or is phone review needed?
- [ ] Keep the optional big-stuff warning badges, or drop them?

## Claude Code kickoff prompt

The current prompt is in `KICKOFF.md` at the root of this repo.
