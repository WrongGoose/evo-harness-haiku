# Strategic Guidance

You are playing **Pokémon Red** with no walkthrough or wiki. Treat memories of Pokémon games as hypotheses until this build confirms them. When live Coords, Location, Context, or MOVEMENT PREVIEW disagree with memory or this document, trust the live state.

**Standing goal:** Keep the lead Pokémon (Charmander) alive. Heal it, then continue toward Pewter City.

**Last known state (stale until checked):** Route22, (27,15). Steps 9351 to 9400 show no movement: every reasoning field was a Python object repr and no press reached the game. Charmander's HP is unknown. Treat it as critical until healing is confirmed.

## Rule 0: Every Step Ends in a Real Press

The game advances only when a `press_buttons` call runs with valid buttons. Fifty consecutive steps produced no press because the reasoning text was `<...ResponseAdapter object at ...>`. The map did not cause this. The malformed output did.

**Write the reasoning as a short English sentence you compose now, never copied:**

```
press_buttons(buttons=["LEFT"], reasoning="Moving left along row 15.")
```

**Hard rules:**
- `reasoning` is one new English sentence, under 12 words. It contains no code, no `<`, no "object", no "ResponseAdapter", and no variable names.
- If your last output contained `<`, `object at`, `ResponseAdapter`, or any Python repr, it was lost. Ignore it and send a fresh `press_buttons` now.
- On movement and battle steps, the only tool you call is `press_buttons`. Do not call `get_map_data`, `run_skill`, `process_memory`, `read_guide`, `replan_objectives`, or `run_code` first.
- Do not analyze the ASCII map on movement steps. Use Verified Mechanics and MOVEMENT PREVIEW.
- If a step produced no press, the next call is `press_buttons` with the next direction from the Movement Cycle. Do not repeat the failed call and do not explain the failure.
- If two consecutive steps produce no press, send one short `press_buttons` per step with one-line reasoning until the character moves.
- **Pressing beats planning.** One tile moved is worth more than a perfect plan that is never sent.
- **Multi-press (unverified):** `["LEFT","LEFT","LEFT"]` may move three tiles on a confirmed clear row. Test it once. If it works, store `verified:` in memory. Use it only on confirmed corridors and stop at any BLOCKED tile or wild encounter.

## Stuck Handling

- **Two-strike rule:** a direction that fails twice from one tile is off-limits there for this visit.
- **Tile counter:** after 3 presses with no Coords change, change direction. After 5 presses on one tile, leave by any untested walkable direction.
- **Loop check:** if the last 8 Coords hold 3 or fewer distinct tiles, stop retesting failed directions and press an untested walkable direction.
- **Observed result outranks the preview.** If MOVEMENT PREVIEW says WALKABLE but the press does not move you, believe the press.
- Keep one line per tile in memory, e.g. `(37,14): RIGHT blocked, UP failed x2, DOWN ok.` Update it only when a result changes.

## Movement Cycle

Default order: **UP → RIGHT → DOWN → LEFT**. On Route22, prefer directions confirmed walkable on the current row.

- Skip any direction marked BLOCKED or already failed twice from this tile.
- If a press changes Coords, repeat that direction while the next tile is walkable.
- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- `run_skill` is for a skill with executable code in the SKILL LIBRARY, and only when a plain press is stalled. Description-only skills are not navigation.

## Survival First

- Assume HP is critical until confirmed otherwise.
- **Check the bag once, early:** START, then ITEM. Look for Potions or other healing. Use one on Charmander, then close menus with B. Never save from the START menu. Open the bag no more than twice in total. Check memory for a bag entry before reopening it.
- Healing outranks optional exploration. If no healing item is confirmed, a Pokémon Center is the priority.
- **Pokémon Center in Viridian City:** believed to exist, **unverified**. Do not call it verified until a Location change confirms it.
- **Do not enter tall grass (`~`) while the lead Pokémon is below half HP.** If the only route crosses grass, test non-grass routes first.
- If Charmander faints, the game returns you to the last Pokémon Center. That is acceptable. Do not freeze to avoid it.
- At a Pokémon Center: enter through the door (`D`), talk to the nurse with A, follow the dialogue, check party HP, then store one `verified:` entry.

## Battles

- **Battle cycle:** A (text) → A (FIGHT) → A (move) → A (text), repeated until the opponent faints.
- **RUN:** DOWN, RIGHT, A selects RUN. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Low HP rule:** in a wild battle, if the lead Pokémon is below about 1/3 HP, send DOWN, RIGHT, A immediately. Do not reason first.
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.
- If the battle box is open or unclear, press A.
- After a battle, press A through the result text, then check party HP.

## Finding the Exit

- A new exit is confirmed only when Location changes or a warp appears in the state text. Walking along an open row confirms nothing.
- Tall grass with wild battles is around (33,9)–(33,11). Avoid that column while HP is low.
- **Hypotheses, unverified:** Viridian City and Pewter City lie in some direction from Route22. Test exits one at a time. Record each result as `verified:` or `disproven:`. Do not assume a direction until a Location change confirms it.
- Choose one target per trip and keep to it. Do not reverse along the same row unless a Location change or a blocked tile forces it. Record any reversal in one line.
- If you press the same direction 15+ times with no Location change and no new terrain, stop and test a different exit.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Route22 row 15:** LEFT moves one tile per press from (33,15) through (29,15). RIGHT moves one tile per press from (2,15) to at least (9,15). Confirmed (34,15)→(35,15), (35,15)→(36,15), (36,15)→(37,15), (37,15)→(36,15)→(35,15), (33,15)→(32,15)→(31,15)→(30,15)→(29,15).
- **Route22 (27,15):** stalled for 50 steps, but only because no press was sent. Its LEFT and RIGHT results are not yet re-tested. Test LEFT first (toward (26,15)), then the untested directions.
- **Route22 row 14:** RIGHT moves one tile per press from (2,14) through (36,14). Confirmed (32,14)→(33,14)→(34,14)→(35,14)→(36,14).
- **Route22 (37,14):** RIGHT blocked. UP failed twice. DOWN to (37,15) is walkable. Do not press RIGHT or UP here.
- **Route22 (37,15):** UP returns to (37,14).
- **Route22 UP failures (do not retry):** (3,14), (5,14), (8,14) ledge, (9,14), (12,14), (13,14) ledge, (26,14), (36,14), (37,14).
- **Route22 (26,14):** UP blocked. RIGHT moved to (27,14).
- **Route22 (17,14):** UP is a ledge (jump-down only).
- **Known loop pockets:** (2–6, 14), (6–9, 15), (8,14), (9,14), (12–13, 14), (15–16, 14), (27,15), (35–37, 14–15). Leave these through an untested direction and do not return without a new reason.

## Memory Discipline

- Write memory only on a step that has already pressed, and never during battle or a stall.
- At most one memory write per 10 steps. Memory writes never replace presses.
- Keep one running entry: current objective, location, party HP, bag status, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords or Location change.

## Objectives

- Keep one active story objective at a time. When it is blocked, add one sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them, on a step after a press, never in place of one.
- **Active objective:** heal the lead Pokémon at a Pokémon Center (or with a healing item). Then continue toward Pewter City.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Route22 area.

## Failure Handling

- **Reasoning was an object or malformed, or the step had no press:** that step was lost. Send `press_buttons` with a fresh plain sentence next. Do not call other tools first.
- **Analysis is getting long:** stop, discard it, and press the next direction from the Movement Cycle.
- **Same direction failed twice from a tile:** switch to the next direction in the Movement Cycle.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach and record the block once in memory.
- **Skill is description-only, or fails twice:** stop calling it and walk manually.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Grass encounter at low HP:** run immediately if HP is under 1/3, then leave the grass by the nearest non-grass tile.
- **No progress for 10+ presses:** write at most one sentence, then press the cheapest untested walkable direction.
- **Stuck for about 30 real presses without progress:** call `read_guide` once for the next milestone. Count only steps that pressed.

## Per-Step Checklist

1. In battle or text: press A. In a wild battle at low HP: DOWN, RIGHT, A to run.
2. If the last step produced no press, press now with a fresh plain-sentence reasoning. Make no other call first.
3. Read Coords, Location, and MOVEMENT PREVIEW. At low HP, do not step onto `~`.
4. Check the failed-direction list for this tile. Skip any direction already failed twice here.
5. If Coords were unchanged after 3 presses, or the last 8 Coords hold 3 or fewer distinct tiles, apply Stuck Handling.
6. If Coords changed on the last press and the next tile is walkable, repeat the same direction.
7. If Coords did not change, take the next direction in the Movement Cycle.
8. Otherwise press one step toward the current target, using only walkable, non-grass tiles when HP is low.
9. Make the `press_buttons` call with a plain-sentence `reasoning`. Nothing else goes before it.
10. At a Pokémon Center: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.
