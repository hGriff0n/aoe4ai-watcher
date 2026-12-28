# Probe game run sheet

One English game to answer the recorder's [open questions](../../unknown_gameplay.md), what the [cancel number](journeys.md#cancel-a-queued-unit-or-research) counts, and whether a building's orders [can be queued](journeys.md#queued-orders). **You** is the person playing: only they can do those steps. **Claude** sends and reads with `code/inject.py` ([live session](../readme.md#live-session)). Allow 40 to 60 minutes (a guess).

## How to read

- `S`, `B`, ... stand for ids: Claude gets them from `status` (the selection) or `find`. "Select it" means you click it and say so.
- A read answers on an `ERROR` line, because an error is the only way a script can answer. `failed:` after a name means that getter is missing or raised; the others on the line still count.
- Every getter, slot and key read here is a guess taken from the API list or the game's `Attrib.sga`, except `pickup_attachments_count`, `COMBAT_TARGET`, `COMMITTED_RESOURCE_DEPOSIT` and `Player_GetStrategicPointCaptureProgress`, which the game's own scripts use. A read that never changes between two states is no answer.
- For another getter on the spot: `ReadSquad(S, "<Lua of s, e and P>")` or `ReadEntity(B, "...")`.

Below, `send X` is `uv run python docs/research/command-probe/code/inject.py send "X"`. Put several commands in one call, each quoted: they run in order in one tick. Write a double quote inside `X` as `\"`, or the shell drops it.

## 1. Setup

1. **You:** build and install the mod from this branch.
2. **You:** start the Watcher with `--observer-mode --ring-size 0`. With ring size 0 every tick keeps its file. Without it, `Scratch` keeps only the last 256 ticks (32 s).
3. **You:** lobby: English against one Easy AI, map Mongolian Heights (plateaus split by a river; if you see no deep water or no cliff in it, Boulder Bay), starting age Castle (III), the highest starting resources, everything revealed if the lobby offers it. Turn the Agent Seats option **on for the AI's seat** and off for yours: that switches the AI off, so it can't disturb a test, and its units take our orders.
4. **Claude:** `status`: right seat, advancing, no "ticks missing" warning. Then `send Watch()`, and `send Watched()`, which should answer without `not_started`. Watch keeps the last 30 of each event the recorder doesn't record; read `Watched()` at each step below that says so.
5. **Claude:** if resources run short: `send ReadEntity(<town center>, "Player_GiftResource(P, RT_Food, 20000)")`, and the same with `RT_Wood`, `RT_Gold`, `RT_Stone`. Not between two reads that measure a refund.
6. **You:** build two barracks (A and B), a blacksmith, a mill, a monastery, an outpost and a siege workshop, and queue villagers. Order nothing at the barracks: their count of orders has to start at zero. Go on with [part 2](#2-carried-resources) while they go up.

## 2. Carried resources

1. **You:** pick one villager `S` that carries nothing, select it, and send it to gold.
2. **Claude:** `send ReadSquad(S, 'carried')` before it starts, twice while it mines, while it walks to the drop-off, and just after.
3. Repeat once with wood.

| Outcome | Meaning |
|---|---|
| A number rises while it mines and falls to 0 at the drop-off | that getter gives the amount, and its name or type the resource |
| Only `Squad_IsGatheringResourceType` changes | the kind is known, not the amount |
| Nothing changes | no getter among these; look at `GE_ResourceGathererAtCapacity` in `Watched()` for a full load |

## 3. Orders

1. **You:** give one spearman or villager each order in turn, by hand, and say which: stand idle, move far, attack-move, gather, build. Then a chain: move, shift-move, shift-gather.
2. **Claude:** `send ReadSquad(S, 'orders')` a second after each, and for the chain on each leg.

| Outcome | Meaning |
|---|---|
| A slot (`ENTITY_COMMAND_TARGET`, `COMMITTED_CONSTRUCT`, ...) or `Entity_GetActiveCommand` differs per order | that is the order and its target |
| `Squad_GetDestination` is the clicked point | the recorder can send a move's target |
| `Squad_HasAcceptedCommands` is true only while the chain has more to come | it shows that orders are queued, not which |
| Nothing shows the later legs | shift-queued orders can't be read; the recorder can only add them up from `GE_SquadCommandIssued` |

Attack is read in [part 7](#7-queued-attacks-from-a-building).

## 4. Cancel number

Send each block's lines with nothing in between: the first unit takes about 20 s. M is a man-at-arms, S a spearman. Two of the three are the same unit, but M, S, M still leaves a different queue whichever one goes. **You** touch neither barracks.

**Barracks A, which has finished 2 units**

1. **Claude:** `send "Train(A, 'spearman')" "Train(A, 'spearman')"`, and wait until both are out and `ReadEntity(A, 'queue')` is empty.
2. **Claude:** `send "Train(A, 'unit_manatarms_3_eng')" "Train(A, 'spearman')" "Train(A, 'unit_manatarms_3_eng')"`, then `send ReadEntity(A, 'queue')`: M, S, M, with the resources.
3. **Claude:** `send CancelProduction(A, 1)`, then the read.
4. **Claude:** `send CancelProduction(A, 4)` (finished + 2), then the read.

| Queue after 1 | Queue after 4 | Meaning |
|---|---|---|
| M S M | M M | running number: 4 is the second item queued |
| S M | S | place in the queue from 1, and a number past the end takes the last |
| S M | S M | place from 1, and a number past the end does nothing |
| M M | M | place from 0, and a number past the end takes the last |
| M S M | M S or M S M | neither; try 2, 3 and 5 alone |

A `GE_BuildItemComplete` at A between two reads spoils the block: do it again, with finished + 2 counted anew.

**Barracks B, which has made nothing**

5. **Claude:** the three `Train`s at B, the read, `send CancelProduction(B, 1)`, the read. Both a running number and a place from 1 take the first M: S M is left.
6. **Claude:** `send CancelProduction(B, 2)`, the read. A running number takes S and leaves M; a place takes the last M and leaves S.

**`Entity_CancelProductionQueueItem`**, where 0 is the item in production, by its description

7. **Claude:** wait until B's queue is empty, then the three `Train`s at B, the read, `send CancelQueueItem(B, 1)`, the read. S should go. If its cost comes back in the resources, the call refunds; if not, it isn't usable for a player.

## 5. Queue contents

1. **You:** queue a unit and then an upgrade at a barracks. **Claude:** `send ReadEntity(A, 'queue')`, and compare it with `queue` in the recording (up to 1 s late). Index 0 should be the unit in production, and the upgrade should have a blueprint name and the type `PITEM_Upgrade` or `PITEM_PlayerUpgrade`.
2. **You:** build a third barracks and queue a unit the moment it is done. **Claude:** the recording's `queue` for it appears within about a second. If it never does, the recorder asks too early whether the building has a queue.

## 6. Queued rallies

The game's own tooltip says [rally points can be queued](journeys.md#queued-orders).

1. **You:** select barracks A, right-click open ground. **Claude:** `send ReadEntity(A, 'rally')` straight away and again 2 s later: does `position1` match the click, and from which read? This is the recorder's 8-tick wait.
2. **You:** shift-right-click two more points. **Claude:** the same read, and the three `GE_EntityCommandIssued` events of type 12 in the recording. Then **you** train a spearman and say whether it visits all three.

    | Outcome | Meaning |
    |---|---|
    | `position1` to `position3` | queued rallies are real, and the getter shows them. The recorder sends only the first |
    | Only one position, and the unit visits all | the getter is blind to them |
    | A field differs between the first event and the shifted ones | that marks a queued order |

3. **You:** shift-queue a rally onto a gold mine, then onto a unit. **Claude:** read again.
4. **Claude:** set one point with `Rally(A, x, z)`, read, then `send QueueRally(A, x2, z2)` and read. Then `QueueRallyToEntity(A, <gold>)` and read. **You** say how many flags there are.

    | Outcome | Meaning |
    |---|---|
    | One more position | the calls take a `queued` argument the API doesn't list |
    | The first position is replaced | the extra argument is ignored |
    | An error | the call refuses it; send `Rally` alone after it, to see it still works |

5. If step 4 fails, try each of these guesses once through `ReadEntity(A, "...")`, reading after each:
    - `LocalCommand_EntityPosSquad(P, egroup('b', {A}), CMD_RallyPoint, World_Pos(x, 0, z), sgroup('t', {}), true)`
    - `LocalCommand_EntityExt(P, egroup('b', {A}), CMD_RallyPoint, 0, true)`, then `Rally` in the same script
6. **You:** clear the rally the way you would in play. **Claude:** read. Then **you** rally onto a sheep or a small tree and have it used up. **Claude:** read. If both give no positions, a cleared rally can't be told from one whose target is gone.

## 7. Queued attacks from a building

1. **Claude:** send four of the AI's villagers next to your outpost, with `Move([...], x, z)` and `--seat <AI seat>`, then stop them. Garrison a villager or archer in the outpost so that it shoots.
2. **You:** select the outpost, right-click the farthest villager, shift-right-click another. **Claude:** `send ReadEntity(<outpost>, 'aim')` before, and after each. Say in which order it kills them. The recording's `GE_EntityCommandIssued` events show whether both clicks sent an order.
3. **Claude:** `TargetFire(<outpost>, V1)`, then `QueueTargetFire(<outpost>, V2)`, reading 'aim' after each.

    | Outcome | Meaning |
    |---|---|
    | It kills V1, then V2, with nearer ones left | attacks queue |
    | It turns to V2 at once | the extra argument is ignored |
    | It kills V1, then the nearest | the second order is dropped |

4. **You:** have a spearman attack one, then shift-attack another. **Claude:** `ReadSquad(S, 'orders')` during each.

## 8. Rams and an opponent's garrison

1. **You:** make a ram at the siege workshop and put 3 spearmen in it. **Claude:** `send ReadSquad(<spearman>, 'inside')`, `send ReadSquad(<ram>, 'holds')`, `Watched()`, and the recording's `garrison` on the spearmen and `contents` on the ram.
    - `Squad_IsInHoldSquad` true and `Squad_GetHoldSquad` the ram: the recorder's reads are right.
    - Both false but `Squad_GetSquadsHeld` lists them: the recorder has to read from the ram's side.
2. **Claude:** `Garrison([...], <the AI's town center>)` with `--seat <AI seat>`, 3 of its villagers. **You:** with a unit in sight of it, click that town center, and say whether the game shows a count, the units, or nothing.

## 9. Relic, holy site and deer

1. **You:** train 2 monks, and have one pick up a relic. **Claude:** `send ReadSquad(<monk>, 'held')` before the pickup, while it carries, and after it drops the relic, and `Watched()` after each.
2. **You:** research Professional Scouts at the mill, kill a deer with the scout, and pick up the carcass. **Claude:** the same three reads, and once with two deer if it can carry two.

    | Outcome | Meaning |
    |---|---|
    | A slot or key gives an entity | that is the item; check its ID against the relic's in `find relic` |
    | Only counts and flags change | the item has to come from an event: the target of `pickup_relic` or `pickup_carcass` in `GE_AbilityExecuted`, or `GE_SquadItemPickup` |
    | `near` lists it with `is_carried` or `is_being_carried` | the item can be found from its own side, by distance |

3. **You:** send the other monk to a holy site. **Claude:** `send ReadEntity(<site>, 'site')` before, halfway, and after the capture, then `Watched()`.
    - The game's religious victory script reads `strategicPointEntity`, `strategicPointOwner`, `instigatorSquad` and `changeType` from `GE_StrategicPointChanged`, with 5 capture started, 2 secured, 3 uncaptured, 4 seized and 1 reverting ([more](journeys.md#capture-a-holy-site-convert-or-heal)). If they arrive, the event is enough.
    - Whichever of `World_OwnsEntity`, `Entity_IsStrategicPointCapturedBy` and the progress changes can be polled as well, for a game joined late.
4. **Claude:** have the AI's side undo it only if there is time: an enemy monk is needed.

## 10. Terrain

1. **You:** put the scout at a shore, and say which way the water is. **Claude:** `send ReadLine(<scout>, x1, z1, x2, z2)` over 20 m across the shore. The type should go from 1 (land) to 2 (water). Repeat at a ford.
2. **You:** stand one unit on top of a cliff and one right below, and say so. **Claude:** the line between them, 20 m, with step 1.
3. **You:** the same at a slope units can walk up. **Claude:** the line.

    | Outcome | Meaning |
    |---|---|
    | The cliff's rise per metre is well above the slope's | height steps tell cliffs. Note both numbers: they set the threshold |
    | They overlap | height isn't enough |
    | `moved` is 0 on the slope and above 0 on the cliff | `World_GetSpawnablePosition` tells what can be walked on, unless a unit or tree stood there |

    No getter for cliffs or passability is in the API. `Path_DrawImpass()` only draws them, for your eyes.

4. **Slow, so last. Claude:** `send ReadMap(0, 1)`, then 4, 16 and 64 rows, with a new `row` each time. After each, note the clock in the answer and the gap between the write times of the tick files around it (0.125 s is no delay at normal speed):

    ```bash
    ls -t --full-time "$HOME/Documents/My Games/Age of Empires IV/Scratch/aoe4ai/game_NNNN" | grep tick_ | head -12
    ```

    **You** say when the game stutters. Stop growing there. Rows times cost gives the price of the whole map, and the size that is safe in one tick. Then draw the rest in safe chunks, with `rise` set from steps 2 and 3, and compare the `~` and `#` with what you see.

## 11. Save the recording

Do this before starting another game or restarting the Watcher. Earlier recordings were lost, so copy, and don't rely on `data/runs/`.

**You** end the game by leaving to the menu, and leave the Watcher up until it has. **Claude** then copies, from the aoe4-ai main checkout, with the run's folder and the game's number from `status`:

```bash
dest="data/probe-game-NNNN"
docs="$HOME/Documents/My Games/Age of Empires IV"
mkdir -p "$dest"
cp -r "data/runs/<date>/<time>" "$dest/run"
cp -r "$docs/Scratch/aoe4ai/game_NNNN" "$dest/scratch"
cp -r "$docs/LogFiles/AoE4_<newest>" "$dest/log"
ls -lh "$dest/run/agent_null/gamestate.jsonl"
```

- `run/agent_null/gamestate.jsonl` is the whole game, with every read's answer in the ticks' `errors`. It is the one that matters.
- `scratch` holds `errors_*.json`, the same answers, which no ring overwrites, and the tick files: all of them with ring size 0, else the last 256.
- `log` holds the scarlog and the session log.

Copy `errors_*.json` and the run folder once in the middle too, after [part 7](#7-queued-attacks-from-a-building), in case the game crashes.
