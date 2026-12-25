# The office

An animated view of the Ledger Legends building, drawn in 3/4 top-down. It's for fun: staff characters walk between rooms and work on client books. Characters in the Breakdown Room tell you an agent needs attention.

## Look

- Walls: company dark blue
- Desks and chairs: gold-brown
- Plants throughout
- Pixel-art characters, cartoony

## Floor plan (v2, "connected building")

One building where rooms share walls and doors line up, so characters walk from door to door instead of jumping between separate panels. Design canvas: https://claude.ai/artifact/5FgUvQPW9k7WN7Nz8Cet6m (private to the owner).

A main hallway runs east to west through the middle, and every room has a door onto it.

**North of the hallway, west to east**

| Room | Purpose |
| --- | --- |
| Elevator | Where characters enter, at the west end of the hallway |
| Waiting room | New clients wait here |
| Meeting room | Client calls and onboarding |
| Main office (dev wing) | Claude Code sessions build the engine |
| Server room | Where the QuickBooks engine runs |

**South of the hallway, west to east**

| Room | Purpose |
| --- | --- |
| Break room | Idle staff socialize (coffee bar, ping-pong table) |
| Staff floor | 20 desks in 4 pods of 5 (Pods A to D) |
| Review office | The two bosses sign off closes |
| Breakdown room | Broken agents go here. It's next to the Review office so the bosses notice. |
| Archive | Approved months get filed here |
| Watchtower | A camera wall with one feed per room. A red feed means someone is in the Breakdown room. It has glass onto the Breakdown room. |

## Routes (direct doors that skip the hallway)

| Route | Path |
| --- | --- |
| Close and file | Staff floor → Review office → Archive |
| Break | Staff floor ↔ Break room |
| Breakdown | Staff floor → Breakdown room |
| Dev | Main office ↔ Server room |
| Visitors | Elevator → Waiting room → Meeting room |

Each door is a fixed point on a shared wall. A character walks to the door, steps through, and comes out at the matching door in the next room.
