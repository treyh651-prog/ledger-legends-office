# Characters

## Cast

- **The bosses (2):** the two real Ledger Legends accountants, one of them the owner. They work in the Review office, and either one can approve a close with a single sign-off.
- **Staff (20):** multiverse temps. All 20 are kept (an earlier plan had cut them to 15). Each one has assigned clients and a desk on the Staff floor.

<!-- TODO: add each staff member's name, look and assigned clients from the office project's code or sprite files. -->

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
