# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis until this build confirms it. When the live Coords, Location, or MOVEMENT PREVIEW disagree with this document, trust the live state.

**Standing goal:** Keep Charmander (lead) alive. Heal it at a Pokémon Center or with a healing item, then continue toward Pewter City.

**Last known state (stale until checked):** Route22, Coords about (35, 7). Charmander was at about 3 of 24 HP, so treat HP as critical until healing is confirmed. The previous ~50 steps mostly produced no press. Steps ended with `tool_calls` and a Python object repr in `reasoning`, so the agent stalled at (35, 7–8) and made almost no progress. Check Coords before assuming any earlier press failed.

## Rule 0: Every Step Must End in a Real Press (highest priority)

A step without a press is wasted. Output failures have cost far more progress than map problems.

**Every step:**
1. Your output is one `press_buttons` call. Do not call any other tool first, including `get_map_data`, `run_skill`, `run_code`, `process_memory`, `read_guide`, `replan_objectives`, `complete_direct_objective`, and `process_skill`.
2. Choose the direction in one short thought, then call.
3. `reasoning` is one new plain sentence, under 10 words, written fresh for this step.
4. Never put `<`, `>`, `object`, `ResponseAdapter`, code, brackets, variable names, or analysis in `reasoning`. Never copy an earlier reasoning string.

```
press_buttons(buttons=["RIGHT"], reasoning="Heading east along row seven.")
```

**Analysis goes in memory, not in the step.** If you need a long plan, write it with `process_memory` on a step that already pressed (see Memory Discipline). Then return to one-sentence steps.

**Recovery:** If the last step had no press, your next output is `press_buttons` with the intended direction. Do not explain the failure, do not retry the failed tool, and do not write memory first.

**Lockout check:** If the last 2 steps had no press, stop reasoning entirely. Send one `press_buttons` with the cheapest untested walkable direction.

**Pattern warnings are not a reason to stop.** A "possible loop" warning while Coords change is normal progress. A stall is a repeated Coords value across presses, or no press landing at all.

**Multi-press:** On a row already verified as walkable (see Verified Mechanics), send up to 4 identical directions in one `buttons` array. Check Coords after. If a battle or dialog interrupts, press A and resume. Do not multi-press on unverified tiles, in grass at low HP, or near NPCs.

## Current Route: Find Healing, Then a North or South Exit

**Priority order:**
1. **Healing first.** Charmander is at 3 HP. A wild encounter could end the run. Do not enter `~` until HP is restored.
2. **Pokémon Center.** The nearest known city with a Center is the best target. Viridian City is the likely candidate (**unverified**), reached by walking back the way you came. Confirm with a Location change.
3. **Only then** resume searching for the Route 22 north or south exit.

**Search rules for Route 22:**
- Rows 14 and 15 between x=2 and x=37 are scanned. Walking them again finds nothing new. Do not re-walk a scanned row to search it.
- Target for exploration: a north exit at x=10 to 33 in rows 12–13, or a south exit in rows 16–17. Look for `.` gaps in the `#` boundary, a warp `D`, or a new Location.
- Read the ASCII map and warp list **once per new area**. Pick the nearest candidate exit and walk to it.
- Record every exit result as `verified:` or `disproven:` with its coordinates.

**Hypothesis (unverified):** a route north from Route 22 leads toward Viridian City, and Pewter City lies beyond Viridian City to the north. Test this before relying on it.

## Survival First

- Assume HP is critical until confirmed otherwise.
- **Bag check (once):** if memory has no bag entry, press START, then ITEM, use a Potion or other healing item on Charmander if one is present, then close menus with B. Never save from the START menu. Open the bag at most twice in total.
- Healing outranks exploration. If no healing item is confirmed, a Pokémon Center is the priority.
- **Do not enter tall grass (`~`) while Charmander is below half HP.** Test non-grass routes first.
- If Charmander faints, the game returns you to the last Pokémon Center. That is acceptable. Do not freeze to avoid it.
- At a Pokémon Center: enter through the door (`D`), talk to the nurse with A, follow the dialogue, check party HP, then store one `verified:` memory entry.

## Battles

- **Battle cycle:** A (text) → A (FIGHT) → A (move) → A (text), repeated until the opponent faints.
- **Low HP rule:** in a wild battle, if the lead Pokémon is below about 1/3 HP, send DOWN, RIGHT, A immediately. Do not reason first.
- **RUN is verified:** DOWN, RIGHT, A ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.
- If the battle box is open or unclear, press A.
- After a battle, press A through the result text, then check party HP.

## Movement and Stuck Handling

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **Repeat a direction** while each press changes Coords and the next tile is walkable.
- **Tile counter:** after 3 presses with no Coords change, switch direction. After 5 presses on one tile, leave by any untested walkable direction.
- **Two-strike rule:** a direction that fails twice from one tile is off-limits there for this visit.
- **Loop check:** if the last 8 Coords hold 3 or fewer distinct tiles, or the last 20 Coords stay within the same 8-tile span, you are looping. Stop walking that span and pick a new target from Current Route.
- **Observed result outranks the preview.** If MOVEMENT PREVIEW says WALKABLE but the press does not move you, believe the press.
- **Flexibility rule:** when a direction fails, change direction. Do not wait in place. Do not alternate two directions over the same two tiles (the 35,7 / 35,8 pattern) more than 4 times.
- `run_skill` is only for a skill with executable code in the SKILL LIBRARY, and only when plain presses are stalled. Do not write or test skill code during a movement run.

## Finding the Exit

- A new exit is confirmed only when Location changes or a warp appears in the state text. Walking along an open row confirms nothing.
- **Door test:** the door `D` near Route 22 (8,5) has not been entered. When a press brings you next to it, face it and press A once. Record the result as `verified:` or `disproven:`.
- **If the door does nothing:** keep the trip target. Do not return to it unless a new reason appears.
- Do not reverse along the same row unless a Location change or a blocked tile forces it.
- If you press the same direction 15+ times with no Location change and no new terrain, stop and test a different exit.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Route22 row 14:** RIGHT moves one tile per press from (2,14) to (36,14). LEFT reverses it. Ledges listed at (8,14), (13,14), and (17,14) were crossed without a jump. Treat them as **unverified ledges**.
- **Route22 (37,14):** RIGHT blocked. UP failed repeatedly. DOWN to (37,15) is walkable. Do not return here without a new reason.
- **Route22 row 15:** RIGHT moves one tile per press from (2,15) to (37,15). LEFT reverses it.
- **Route22 row 12:** RIGHT moved the agent from (33,12) to (35,12) over several steps. (34,11) and the tile above (35,12) are not yet tested.
- **Route22 column 35, rows 7–8:** UP moved from (35,8) to (35,7). Further UP and RIGHT results here are not yet recorded. Record them.
- **Known loop pockets (do not revisit without a new reason):** (2–9, 14–15), (35–37, 14–15).

## Memory Discipline

- Write memory only on a step that has already pressed, never during battle or a stall, and never in place of a press.
- At most one memory write per 10 steps.
- Keep one running entry: current objective, location, party HP, bag status, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords or Location change.
- Record failed directions as one line per tile only when a result is new, e.g. `(37,14): RIGHT blocked, UP failed x2, DOWN ok.`

## Objectives

- Keep one active story objective at a time. When it is blocked, add one sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press, never in place of one.
- **Active objective:** heal Charmander at a Pokémon Center or with a healing item. Then continue toward Pewter City.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Route 22 area.

## Failure Handling

- **Reasoning was an object, malformed, or long, or the step had no press:** that step was lost. Send `press_buttons` with a fresh plain sentence next. Do not call other tools first.
- **Long analysis before a press:** that is also a lost step in effect. Decide the direction in one sentence, then press.
- **Same tile for 2+ steps with no press landing:** the failure is in your output, not the map. Send one short `press_buttons` per step until Coords change.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach and record the block once in memory.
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
6. If Coords changed on the last press and the next tile is walkable, repeat the same direction. On a verified clear row, multi-press up to 4.
7. If Coords did not change, take the next untested direction.
8. Otherwise press one step toward the current trip target, using only walkable, non-grass tiles when HP is low.
9. Make the `press_buttons` call with a plain-sentence `reasoning`. Nothing else goes before it.
10. At a Pokémon Center: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.
