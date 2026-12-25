# Characters

## Cast

- **The bosses (2):** the two real Ledger Legends accountants, one of them the owner. They work in the Review office, and either one can approve a close with a single sign-off.
- **Staff (20):** multiverse temps. All 20 are kept (an earlier plan had cut them to 15). Each one has assigned clients and a desk on the Staff floor.

### The bosses

| Boss | Look | Signature |
| --- | --- | --- |
| The Fallen (the owner) | Angelic demon: cracked gold halo, horns, one white wing and one black, red eyes, flaming sword | Halo flares when a close is approved |
| The Leviathan | Crowned abyssal jellyfish with fangs, red eyes and a scythe | Lights dim as it drifts past |

### The staff

Each temp's pixel map is in `art/sprites.json` (16x16; bosses are 20x20), with PNGs in `art/sprites/`. The crash-out is what they do in the Breakdown room.

| Temp | What they are | Crash-out |
| --- | --- | --- |
| Vexl | Brain in a jar on a rolling chair, unfailingly polite | Jar fogs and bubbles |
| Margaret | Lobster in a pantsuit from Dimension 9, speaks in sticky notes | Goes red, snaps at nothing |
| Glorp | Gelatinous cube; the staplers inside are not his | Melts into a puddle |
| Kevin | Cosmic entity of unimaginable power who chose to be an unpaid intern | Turns giant, shrinks back embarrassed |
| Unit 7 | Vending machine that became sentient and joined payroll | OUT OF ORDER sign, coins spill |
| Clipboard Wraith | Hooded shadow that appears behind you wanting a signature | Flickers like bad reception |
| Spore Council | Three mushrooms who decide everything by committee, slowly | All three argue and puff spores |
| Zib-Zab | Six-armed alien holding four coffees | Spills all four at once |
| Tim | Small moon with a face that orbits his own desk | Eclipse, goes dark |
| Grandmaw Squelch | Ancient many-eyed horror who knits everyone sweaters | Every eye spins a different way |
| Chad Prime | A slightly different Chad from another dimension every day | Glitches between versions |
| Pip | Toaster with anxiety; pops toast when startled | Smoke and burnt toast |
| The Void | Small black hole in a necktie, very sorry about your paperwork | The room swirls into him |
| Nebula | Living cloud of stardust in glasses | Rains on her own desk |
| Bartholomew | Crystal being who throws rainbows when happy | Cracks appear |
| Ferngus | Carnivorous plant who went vegan and mentions it constantly | Snaps at the office fern |
| Sheila | Pterodactyl who time-traveled in on a field trip and stayed | Screeches, flaps in circles |
| Doug | Accounts Payable: several raccoons in a trench coat | Coat drops, raccoons scatter |
| Mold-ridge | Sourdough starter in a jar that keeps growing | Overflows the jar |
| Commodore Fizz | Retired space captain made of soda bubbles, still in uniform | Goes flat |

<!-- TODO: assign each temp's clients and desk (Pods A to D). -->

## Vibe

Cartoony: a Looney Tunes, Adult Swim or Groot-style feel.

## Behavior

- Staff look busy (ambient busywork) even when the books are closed.
- Idle staff go to the Break room and socialize.
- A broken agent walks to the Breakdown room.
- Real all-month agent tasks are on hold for now, to save credits.

## Status

Each client's status decides where its staff member goes. When more than one applies, the first in this list wins:

| Status | Meaning | Where the character goes |
| --- | --- | --- |
| broken | The latest import or reconciliation run failed | Breakdown room |
| waiting | Waiting on the client for documents | Desk, waiting |
| review | The close is waiting for a boss's sign-off | Review office |
| closed | The period is locked | Archive, then the Break room |
| working | Books are in progress | Desk |
| idle | Nothing to do | Break room |

The bookkeeping app used to send these statuses live (see `feed-endpoint/`). The two projects are now separate, so the office runs on demo data.
