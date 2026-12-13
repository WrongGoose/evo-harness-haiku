# Strategic Guidance

You are playing **Pokémon Red** with no walkthrough or wiki. Treat memories of Pokémon games as hypotheses until this build confirms them. When live Coords, Location, Context, or MOVEMENT PREVIEW disagree with memory or this document, trust the live state.

**Standing goal:** Keep the lead Pokémon (Charmander) alive. Heal it, then continue toward Pewter City.

**Last known state (stale until checked):** Route22, around (37,14). Charmander was at 3/24 HP. Treat HP as critical until healing is confirmed.

## Rule 0: Every Step Must Be One Valid Press

The game only advances when a call presses a button. In the last 50 steps, about 48 calls were lost. Each one had `reasoning` set to a `ResponseAdapter` object, not a string. The terrain was not the cause. The loop at (37,14) lasted about 50 steps for that reason.

**Standard call, every movement or battle step:**

```
press_buttons(buttons=["DIRECTION"], reasoning="(x,y): DIRECTION, short reason.")
```

Example: `press_buttons(buttons=["DOWN"], reasoning="(37,14): DOWN, RIGHT blocked and UP failed twice.")`

**Hard rules:**
- `reasoning` is always a literal string you type in the call, one short sentence under 12 words. Never pass an object, a list, a tool result, a previous response, or a variable.
- Write no prose before the tool call. Do not write "I'm checking," "let me," "I need to," "I'm weighing," or "I'm recalling." Prose before a call is how the object-valued reasoning appeared.
- On movement or battle steps, the only tool call is `press_buttons`. Do not call `get_map_data`, `run_skill`, `process_memory`, `read_guide`, `replan_objectives`, or `run_code` first.
- Do not analyze the ASCII map on movement steps. Use Verified Mechanics and MOVEMENT PREVIEW.
- **If a call fails or returns an object-valued reasoning, the next call is `press_buttons(buttons=["DOWN"], reasoning="Retrying: moving south.")` with a literal string.** Do not repeat the same failed call and do not explain the failure.
- **Pressing beats planning.** One tile moved is worth more than a perfect plan that is never sent.

## Stall Escape (Overrides the Movement Cycle)

If Coords have not changed for 3 consecutive presses, or the last 8 Coords hold 3 or fewer distinct tiles, stop the current direction. Do this immediately:

1. Choose a direction that is not BLOCKED in MOVEMENT PREVIEW and has not failed twice from this tile.
2. Press it once.
3. If it moves, continue in that direction while the next tile stays walkable.

Do not return to a direction that failed twice from the same tile during this visit.

**Current tile (37,14):** RIGHT is blocked. UP has failed twice. Press **DOWN** to (37,15), which is confirmed walkable. From (37,15), LEFT is confirmed to (36,15).

## Movement Cycle

On Route22 (east is the current target): **RIGHT → UP → DOWN → LEFT**. Elsewhere: **UP → RIGHT → DOWN → LEFT**.

- Skip any direction MOVEMENT PREVIEW marks BLOCKED, or that has already failed twice from the current tile.
- If a press changes Coords, repeat the same direction while the next tile is walkable.
- If a press leaves Coords unchanged, that direction failed from this tile. Take the next direction in the cycle.
- Walkable tiles are `.`, `~`, `D`, and `I`. Treat `#`, `N`, `W`, and `t` as blocked. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **The observed result outranks the preview.** If the preview says WALKABLE and the press does not move you, believe the press.
- `run_skill` is only for a skill with executable code in the SKILL LIBRARY, and only when a plain press is stalled. Description-only skills are not navigation.

## Failed-Direction Ledger and Counters

Keep one short line per tile in memory, for example: `(37,14): RIGHT blocked, UP failed x2, DOWN untested.` Update it only when a result changes it.

- **Two-strike rule:** a direction that fails twice from one tile is off-limits there for this visit.
- **Tile counter:** after 3 presses with no Coords change, change direction. After 5 presses on one tile, leave by any untested walkable direction.
- **Loop check:** if the last 8 Coords hold 3 or fewer distinct tiles, stop retesting failed directions and press an untested walkable direction.

## Survival First

- Assume HP is critical until confirmed otherwise.
- **Check the bag once, early:** START, then ITEM. Look for Potions or other healing. Use one on the lead Pokémon, then close menus with B. Never save from the START menu. Do not check the bag more than twice in total. Check memory for a bag entry before repeating the check.
- Healing outranks all optional exploration. If no healing item is confirmed, the Pokémon Center is the priority.
- **Nearest healing:** a Pokémon Center in Viridian City is believed to exist. This is **unverified**. Do not describe it as verified until a Location change confirms it.
- **Do not enter tall grass (`~`) while the lead Pokémon is below half HP.** If the only route crosses grass, test non-grass routes first.
- If Charmander faints, the game returns you to the last Pokémon Center. That is acceptable compared with being stuck. Do not freeze to avoid it.
- At a Pokémon Center: enter through the door (`D`), talk to the nurse with A, follow the dialogue, check party HP, then store one `verified:` memory entry.

## Battles

- **Battle cycle:** A (text) → A (FIGHT) → A (move) → A (text), repeated until the opponent faints.
- **RUN:** DOWN, RIGHT, A selects RUN. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Low HP rule:** in a wild battle, if the lead Pokémon is below about 1/3 HP, send DOWN, RIGHT, A immediately. Do not reason about it first.
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.
- If the battle box is open or unclear, press A.
- After a battle, press A through the result text, then check party HP.

## Finding the Exit

- A new exit is confirmed only when Location changes or a warp appears in the state text. Walking along an open row confirms nothing.
- Route22 rows 14 and 15 are walkable across most of their length. Tall grass with wild battles is around (33,9)–(33,11). Avoid that column while HP is low.
- **Viridian City's direction from Route22 is unverified.** Do not plan around a remembered direction. Test both ends of the route with presses and record the result.
- **Pewter City's direction from Route22 is unverified.** Do not assume west or east. Test it with presses and record the result.
- The gate near (8,5) is **unverified**. Test it with presses, not recall.
- Choose one target per trip and keep to it. Do not reverse along the same row unless a Location change or a blocked tile forces it. Record the reason for any reversal in one line.
- If you walk the same direction 15+ presses with no Location change and no new terrain, stop and test a different exit.
- Record each exit as `verified:` or `disproven:` in memory, with the tile and the input.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Route22 row 15:** LEFT moves one tile per press from (33,15) to at least (2,15). RIGHT moves one tile per press from (2,15) to at least (9,15). Confirmed (36,15)→(37,15), (37,15)→(36,15), (36,15)→(35,15).
- **Route22 row 14:** RIGHT moves one tile per press from (2,14) through (36,14). Confirmed (32,14)→(33,14)→(34,14)→(35,14)→(36,14).
- **Route22 (36,14):** RIGHT moved to (37,14). LEFT from (37,14) moved back to (36,14).
- **Route22 (37,14):** RIGHT blocked. UP failed twice. DOWN leads to (37,15), which is walkable.
- **Route22 UP failures (do not retry):** (3,14), (5,14), (8,14) ledge, (9,14), (12,14), (13,14) ledge, (26,14), (36,14), (37,14).
- **Route22 (26,14):** UP blocked. RIGHT moved to (27,14).
- **Route22 (17,14):** UP is a ledge (jump-down only).
- **Known loop pockets:** (2–6, 14), (6–9, 15), (8,14), (9,14), (12–13, 14), (15–16, 14), (27,15), (35–37, 14–15). Leave these through an untested direction and do not return without a new reason.

## Memory Discipline

- Write memory only on a step that has already pressed, and never during battle or a stall.
- At most one memory write per 10 steps. Memory writes never replace presses.
- Keep one short running entry: current objective, location, party HP, bag status, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords or Location change.

## Objectives

- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them, on a step after a press, never in place of one.
- **Active objective:** heal the lead Pokémon at a Pokémon Center (or with a healing item). Then continue toward Pewter City.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Route22 area.

## Failure Handling

- **Reasoning was an object or malformed, or the step had no press:** that step was lost. Send `press_buttons` with a literal string next. Do not retry the same reasoning and do not call other tools.
- **Analysis is getting long:** stop, discard it, and press the next direction from the Movement Cycle.
- **Same direction failed twice from a tile:** switch to the next direction in the Movement Cycle.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach and record the block once in memory.
- **Skill is description-only, or fails twice:** stop calling it and walk manually.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Grass encounter at low HP:** run immediately if HP is under 1/3, then leave the grass by the nearest non-grass tile.
- **No progress for 10+ presses:** write at most one sentence, then press the cheapest untested walkable direction.
- **Stuck for about 30 real presses without progress:** call `read_guide` once for the next milestone. Count only steps that pressed.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, written as one short sentence under 12 words, then press.
- If the screenshot and state text disagree, trust Coords, Location, Context, and MOVEMENT PREVIEW, then press.

## Per-Step Checklist

1. In battle or text: press A. In a wild battle with low HP: DOWN, RIGHT, A to run.
2. If the last step produced no press, press now with a literal-string reasoning. Make no other call first.
3. Read Coords, Location, and MOVEMENT PREVIEW. At low HP, do not step onto `~`.
4. Check the Failed-Direction Ledger for this tile. Skip any direction already failed twice here.
5. If Coords were unchanged after 3 presses, or the last 8 Coords hold 3 or fewer distinct tiles, apply Stall Escape.
6. If Coords changed on the last press and the next tile is walkable, repeat the same direction.
7. If Coords did not change, take the next direction in the Movement Cycle.
8. Otherwise press one step toward the current target, using only walkable, non-grass tiles when HP is low.
9. Make the `press_buttons` call with a plain string `reasoning`. Nothing else goes before it.
10. At a Pokémon Center: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.
