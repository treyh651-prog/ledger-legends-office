# Ledger Legends office: the fun layer

Everything that gives the office personality: shifts, firing and hiring, antics, sci-fi
events, spooky nights, celebrations and crash-outs. The machine-readable version of every
event (beats, timing, who's involved) is `art/antics.json`; this page explains the rules
around them.

> **Written before the v2 docs.** `docs/OFFICE.md` and `docs/CHARACTERS.md` are newer and
> win where they differ. Known differences to settle:
>
> - **Staffing:** this page has 5 to 10 temps on shift at a time, with noon and midnight
>   shifts and firing. `CHARACTERS.md` gives all 20 temps their own desk and clients.
>   Shifts and firing would need to be redesigned (or dropped) to fit.
> - **Rooms:** events here name rooms from the first floor plan (stuck places were the
>   Breakdown Room, Watchtower and Waiting room). In v2 the Watchtower is a camera wall
>   onto the Breakdown room, and there are new rooms (hallway, Meeting room, dev wing,
>   Server room) that no event uses yet.

## The one rule above all

Fun never hides a real problem.

- Red, alarms, bells and the flickering lamp belong only to real problems (the Breakdown Room and the Watchtower).
- Antics pause while anyone is in the Breakdown Room. A suddenly quiet floor is a hint.
- Antics only use temps on a break or doing ambient busywork. Real work is never interrupted.
- Sleeping must look nothing like a crash-out: at the desk, Zzz bubbles, breaks only.
- Spooky effects use cold blue and green, never red.
- No client codes or real data appear in any antic.
- Budget: one antic on screen at a time, a few per hour, so they stay surprising.

## Shifts

- A roster of 20 temps; 5 to 10 are on shift at once.
- Two 12-hour shifts, changing at noon and midnight (America/Denver).
- Desks own the client books. Whoever is on shift at a desk works that desk's books.
- Shift change: the incoming crew arrives through the elevator, the outgoing crew clocks out.
- A temp in the middle of real work stays until it finishes, then clocks out late.
- Lighting follows real Denver time, whichever crew is on. After dark: window goes black, desk lamps on, spooky events allowed.

## Firing and hiring

- Each temp has a small base chance of being fired. Every Breakdown Room visit that month raises it.
- Firings happen only at shift change, never mid-task.
- Breakdown history lives on the desk, not the temp. Firing never resets it, so a desk with a pattern keeps showing it.
- Fired temps go back into the pool and can be rehired later, sometimes in a bad disguise.
- The new hire takes the same desk and its books. Nothing real moves.
- Exact base chance and per-visit increase: open question (placeholders in `antics.json`).

## The cast and their crash-outs

Each temp has a signature crash-out used when their real work breaks. Details are in
`art/sprites.json` (`crashOut`), and each temp's quirk feeds their antics.

| Temp | Crash-out |
| --- | --- |
| Vexl | Jar fogs and bubbles |
| Margaret | Goes red, snaps at nothing (her red is the one exception, inside the Breakdown Room only) |
| Glorp | Melts into a puddle |
| Kevin | Turns giant, shrinks back embarrassed |
| Unit 7 | OUT OF ORDER sign, coins spill |
| Clipboard Wraith | Flickers like bad reception |
| Spore Council | All three argue and puff spores |
| Zib-Zab | Spills all four coffees at once |
| Tim | Eclipse, goes dark |
| Grandmaw Squelch | Every eye spins a different way |
| Chad Prime | Glitches between versions |
| Pip | Smoke and burnt toast |
| The Void | The room swirls into him |
| Nebula | Rains on her own desk |
| Bartholomew | Cracks appear |
| Ferngus | Snaps at the office fern |
| Sheila | Screeches, flaps in circles |
| Doug | Coat drops, raccoons scatter |
| Mold-ridge | Overflows the jar |
| Commodore Fizz | Goes flat |

## The bosses

- **The Fallen** (the owner): angelic demon, cracked gold halo, one white wing and one black, flaming sword. Halo flares when a close is approved.
- **The Leviathan** (the other accountant): crowned abyssal jellyfish with fangs and a scythe. Lights dim as it drifts past.
- They walk to whatever they're really reviewing, patrol when free, and break up fights by walking over.

## Event catalog

Full beats and timing in `art/antics.json`. Summary:

**Workplace:** sleeping, spitballs, dancing, fighting, printer standoff, microwave incident,
paper airplanes, ping-pong, hire-date cake, missing mug hunt, rubber duck, robot vacuum.

**Sci-fi:** rift jump, teleporter pad, gravity glitch, parallel visitor, tiny UFO, time loop,
cloning mishap, hologram meeting, window events (meteor shower, space whale, second moon).

**Spooky (after dark only):** ghost printing at 3:33, ghost elevator, spinning chair, bolder
Wraith, eyes in the dark, Archive fog, window shadow, vault creak, phantom footsteps, extra desk.

**Celebrations (tied to real events):** high-five on an approved close, cheer when the
month's last close lands in the Archive, Employee of the Month frame.

**Staffing:** shift change, fired, hired, rehired in disguise.

## Build phases

- **v1:** sleeping, ping-pong, paper airplanes, printer standoff, plus crash-outs and the approve celebration.
- **v2:** everything else here. The event system built in v1 must already support all of it, so v2 is adding content, not re-plumbing.
