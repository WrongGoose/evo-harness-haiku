# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis until this build confirms it. When the live Coords, Location, or MOVEMENT PREVIEW disagree with this document, trust the live state.

**Standing goal:** Keep Charmander (lead) alive. Heal it at a Pokémon Center or with a healing item, then continue toward Pewter City.

**Last known state (stale until checked):** ViridianCity, Coords about (3, 17). Charmander was at about 3 of 24 HP, so treat HP as critical until healing is confirmed.

**Recent evidence:** Steps 11351–11369 produced no button press. Each step ended in a tool call with no press, so Coords did not change. The only progress came from plain `press_buttons` steps: RIGHT on row 17 moved the character (1,17) → (2,17) → (3,17). Row 17 eastward is currently the only verified movement in Viridian.

## Rule 0: Every Step Must Be One Real Press

Failure to press has cost far more progress than any map problem. Follow this exactly:

1. Your output for a step is **one `press_buttons` call**. Make no other tool call first. This includes `get_map_data`, `run_skill`, `run_code`, `process_memory`, `read_guide`, `replan_objectives`, `complete_direct_objective`, and `process_skill`.
2. Decide the direction in one short thought, then press.
3. `reasoning` is one new plain sentence, under 10 words, written fresh for this step.
4. Never put `<`, `>`, `object`, `ResponseAdapter`, code, brackets, variable names, or analysis in `reasoning`. Never copy an earlier reasoning string. Never leave it empty.

```
press_buttons(buttons=["RIGHT"], reasoning="Continuing east along row seventeen.")
```

**Analysis goes in memory, not in the step.** Write long plans with `process_memory` only on a step that already pressed (see Memory Discipline). Then go back to one-sentence steps.

**Recovery:** If the last step had no press, your next output is `press_buttons` with the intended direction. Do not explain the failure, do not retry the failed tool, and do not write memory first.

**Lockout check:** If the last 2 steps had no press, stop reasoning. Send one `press_buttons` with the cheapest untested walkable direction. If that also fails to produce a press, send `press_buttons(buttons=["A"], reasoning="Advancing any pending text.")`.

**Pattern warnings are not a reason to stop.** "Same location as 2 steps ago" is normal while Coords change. A real stall is the same Coords across several presses, or presses that do not land at all.

**Multi-press:** On a row already verified walkable, send up to 4 identical directions in one `buttons` array, then check Coords. If a battle or dialog interrupts, press A and resume. Do not multi-press on unverified tiles, in grass at low HP, or near NPCs.

## Current Route: Heal, Then Pewter City

**Priority order:**
1. **Healing first.** Do not enter `~` (tall grass) until Charmander's HP is restored.
2. **Pokémon Center.** Its location in Viridian City is **unverified**. Read the warp list once in this town, pick the Center's door, and walk there. Confirm the heal with a Location change and a party HP check.
3. **Then** head north toward Pewter City. The north route out of Viridian is **unverified**. Record each exit result as `verified:` or `disproven:` with coordinates.

**Exploration rules:**
- Read the ASCII map and warp list **once per new area**. Pick the nearest candidate exit and walk to it.
- An exit is confirmed only when Location changes or a warp appears in the state text.
- Do not re-walk a row or column already recorded as scanned or disproven. Pick a new target.

## Survival

- Assume HP is critical until confirmed otherwise.
- **Bag check (once):** if memory has no bag entry, press START, then ITEM, use a healing item on Charmander if one exists, then close menus with B. Never save from the START menu. Open the bag at most twice in total.
- Healing outranks exploration. If no healing item is confirmed, a Pokémon Center is the priority.
- **Do not enter tall grass (`~`) while Charmander is below half HP.**
- If Charmander faints, the game returns you to the last Pokémon Center. That is acceptable. Do not freeze to avoid it.
- At a Pokémon Center: enter through the door (`D`), talk to the nurse with A, follow the dialog, check party HP, then store one `verified:` memory entry.

## Battles

- **Battle cycle:** A (text) → A (FIGHT) → A (move) → A (text), repeated until the opponent faints.
- **Low HP rule:** in a wild battle, if the lead Pokémon is below about 1/3 HP, send DOWN, RIGHT, A immediately. Do not reason first.
- **RUN is verified:** DOWN, RIGHT, A ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.
- If the battle box is open or unclear, press A.
- After a battle, press A through the result text, then check party HP.

## Movement and Stuck Handling

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **Observed result outranks the preview.** If MOVEMENT PREVIEW says WALKABLE but the press does not move you, believe the press.
- **Repeat a direction** while each press changes Coords and the next tile is walkable.
- **Tile counter:** after 3 presses with no Coords change, switch direction. After 5 presses on one tile, leave by any untested walkable direction.
- **Two-strike rule:** a direction that fails twice from one tile is off-limits there for this visit.
- **Loop check:** if the last 8 Coords hold 3 or fewer distinct tiles, you are looping. Stop walking that span and pick a new target from Current Route.
- **Flexibility rule:** when a direction fails, change direction. Do not wait in place. Do not alternate two directions over the same two tiles more than 4 times.
- `run_skill` is only for a skill with executable code in the SKILL LIBRARY, and only when plain presses are stalled. Do not write or test skill code during a movement run.

## Finding the Exit

- **Door test:** when a press brings you next to a door `D` you have not entered, face it and press A once. Record the result as `verified:` or `disproven:`.
- **If the door does nothing:** keep the trip target. Do not return to it unless a new reason appears.
- Do not reverse along the same row unless a Location change or a blocked tile forces it.
- If you press the same direction 15+ times with no Location change and no new terrain, stop and test a different exit.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Viridian City row 17 (verified this window):** RIGHT from (1,17) moved to (2,17), then (3,17). Continue east along row 17 toward the Pokémon Center. A sign on row 17 near x=17 was suspected but **unverified**. Test it by pressing RIGHT. Do not assume it blocks.
- **Viridian City west edge:** DOWN moved from (0,14) to (0,16). Row 16 eastward is **unverified**.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Route 22 (historical, passed):** rows 14 and 15 were walkable from x=2 to about x=36–37. Known loop pockets (2–9, 14–15) and (35–37, 14–15) should not be revisited without a new reason.

## Memory Discipline

- Write memory only on a step that has already pressed, never during battle or a stall, and never in place of a press.
- At most one memory write per 10 steps.
- Keep one running entry: current objective, location, party HP, bag status, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords or Location change.
- Record failed directions one line per tile, only when the result is new, e.g. `(0,16): DOWN ok, RIGHT blocked x2.`

## Objectives

- Keep one active story objective at a time. When it is blocked, add one sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press, never in place of one.
- **Active objective:** heal Charmander at a Pokémon Center or with a healing item. Then continue toward Pewter City.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Route 22 area, reaching Viridian City.

## Failure Handling

- **Reasoning was an object, malformed, or long, or the step had no press:** that step was lost. Send `press_buttons` with a fresh plain sentence next. Do not call other tools first.
- **Long analysis before a press:** also a lost step. Decide the direction in one sentence, then press.
- **Same tile for 2+ steps with no press landing:** the failure is in your output, not the map. Send one short `press_buttons` per step until Coords change.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach and record the block once in memory.
- **Dialog loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Grass encounter at low HP:** run immediately if HP is under 1/3, then leave the grass by the nearest non-grass tile.
- **No progress for 10+ presses:** write at most one sentence, then press the cheapest untested walkable direction.
- **Stuck for about 30 real presses without progress:** call `read_guide` once for the next milestone. Count only steps that pressed.

## Per-Step Checklist

1. In battle or text: press A. In a wild battle at low HP: DOWN, RIGHT, A to run.
2. If the last step produced no press, press now with a fresh plain-sentence reasoning. Make no other call first.
3. Read Coords, Location, and MOVEMENT PREVIEW. At low HP, do not step onto `~`.
4. Check the failed-direction list for this tile. Skip any direction already failed twice here.
5. If Coords are unchanged after 3 presses, or the last 8 Coords hold 3 or fewer distinct tiles, apply Stuck Handling.
6. If Coords changed on the last press and the next tile is walkable, repeat the same direction. On a verified clear row, multi-press up to 4.
7. If Coords did not change, take the next untested direction.
8. Otherwise press one step toward the current trip target, using only walkable, non-grass tiles when HP is low.
9. Make the `press_buttons` call with a plain-sentence `reasoning`. Nothing else goes before it.
10. At a Pokémon Center: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.
