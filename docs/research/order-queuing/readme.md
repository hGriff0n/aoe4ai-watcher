# Queuing unit orders

Question: can an agent give a unit several orders in a row, as a player does with shift, and rely on what the unit then does?

Status: future work. The mod and library give a unit [one order at a time](../../interface.md#commandsender-aoe4aigameshimcommands). The [designs below](#designs-tried) were built and cut. Commit `fe64d9c` is the last one that has their code.

What `queued` does for each `LocalCommand_*` call is in [journeys.md](../command-probe/drafts/journeys.md#queued-orders).

## What the games showed

Games 0095 to 0098:

- **A garrison last** in a chain is taken ([live 14](../command-probe/data/run_report.md#live-session-14-2027-01-02-english-against-an-ai)).
- **A garrison in the middle** is skipped and the rest done, for units ordered as a group and by a player's shift-clicks. Units ordered one at a time by script, or arriving apart, went in ([live 13](../command-probe/data/run_report.md#live-session-13-2027-01-01-english-against-an-idle-french-ai)).
- **A garrison first** is skipped when the next order comes too soon ([live 14](../command-probe/data/run_report.md#live-session-14-2027-01-02-english-against-an-ai)): 21 of 23 at 0 or 1 ticks, some at 2 or 3 beside the building, none at 4 to 12.
- **An order behind a `Move`** waits for it: 11 kinds of order did ([live 11](../command-probe/data/run_report.md#live-session-11-2026-12-31-english-against-three-idle-ais)).
- **Once the unit is inside,** everything queued behind going in is gone, whether an ungarrison or a return to work lets it out ([live 12](../command-probe/data/run_report.md#live-session-12-2027-01-01-english-against-an-idle-ai)).
- **Turned away** from a full building, a unit goes on to its next order ([live 13](../command-probe/data/run_report.md#live-session-13-2027-01-01-english-against-an-idle-french-ai), [live 14](../command-probe/data/run_report.md#live-session-14-2027-01-02-english-against-an-ai)).
- **Sent to a unit inside,** an order is dropped, queued or not ([failed translations](../command-probe/data/failed_translations.md#orders-to-a-unit-inside)).
- **On the first tick outside** an order is lost to the game's own walk out. One tick later it replaces that walk, queued or not ([live 12](../command-probe/data/run_report.md#live-session-12-2027-01-01-english-against-an-idle-ai)).
- **Return to work** starts 5 to 12 ticks after the villagers come out. A queued order before that replaces it, and one after it waits ([live 13](../command-probe/data/run_report.md#live-session-13-2027-01-01-english-against-an-idle-french-ai)).

## A garrison with orders behind it

With a `Build` queued behind a garrison that comes first, the building is placed and paid for, the unit goes in, and the building isn't built after the unit comes out ([live 13](../command-probe/data/run_report.md#live-session-13-2027-01-01-english-against-an-idle-french-ai), ticks 1061 to 1155, 7877 and 8069). This is how a garrison works with a queue, not a defect to solve: nothing queued behind a garrison is done after the unit comes out. So an agent shouldn't send such a sequence. To have a unit do something once it is out:

- set the building's rally to it,
- have the unit already doing it when it goes in, and use `ReturnToWork`,
- or send the order once the unit is out.

## Designs tried

| Design | What it did |
|---|---|
| Orders kept per holder and blueprint | held orders to units inside, and sent them on the second tick outside |
| `pending_orders` | listed a unit's queued orders, from what scripts reported, since no getter gives them |
| `unit_orders` | gave each new unit of a building a list of orders, queued behind its walk to the rally |
| Holding behind a first garrison, per unit | kept what was queued until the unit was inside, which dropped it, or turned away, which sent it. `may_drop` marked these in `pending_orders` |
| Waiting behind a return to work | kept a queued order until the villager was on its way back |
| Warnings | told the agent of a garrison between other orders, and of orders behind a first one |

They were cut because the edge cases are too many to handle reliably in the mod, and because the tests can't tell a rule of the game from an effect of sending many orders in one tick.

## Open questions

- **Do the odd cases come from the tests themselves?** The user's hypothesis: they come from sending several orders for the same units in one tick. An agent that spreads them over ticks would get what a player sees. Test this first, with each order some ticks after the last, by script and by hand.
- **Why do units ordered one at a time take a garrison from the middle?**
- **What does a unit do that is turned away with nothing queued?**
- **The town bell and a ram:** are they skipped and dropped as a building's garrison is?
- **Does a new unit's walk to the rally point replace orders queued before it?** The walk shows [one tick after the unit appears](../command-probe/data/run_report.md#live-session-8-2026-12-29-english-against-an-idle-ai). Orders queued 2 ticks after it [follow the walk](../command-probe/data/run_report.md#live-session-10-2026-12-30-english-against-an-idle-ai).
- **Do units let out follow a list as units made there do:** first the walk to the rally point, then the list?
- **Do these work queued:** `pickup_carcass`, `SCMD_Load` into a ram, `SCMD_Attack` onto a building, and `SCMD_BuildStructure` on siege in the field?
- **Is `Squad_IsIdle` true between two queued orders?** The Mod test runner's fake has no queue.
- **How can a player's shifted orders be told?** No event or getter found so far marks them.
