# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis until this build confirms it. When the live Coords, Location, Context, or MOVEMENT PREVIEW disagree with this document, trust the live state.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City.

**Last known state (stale until checked):** Location ViridianCity, Coords (21, 10), Context overworld. Steps 12451–12500 were mostly lost: the agent emitted no `press_buttons` call for about 45 of 50 steps, and each reasoning field was a Python object repr. Only steps 12457 and 12475 contained a real action, and step 12475 (DOWN from the house door) worked. Confirm the current state before acting.

## Rule 0: Every Step Is One Press

Most of the last 50 steps produced no action. The map, objectives, and memory were not the cause. Output format was.

1. **Each step makes exactly one call: `press_buttons`.** Do not call `get_map_data`, `get_game_state`, `run_code`, `process_memory`, `process_skill`, `process_trajectory_history`, or any other tool before pressing. The state text already contains the map, warps, objects, Coords, Location, Context, and MOVEMENT PREVIEW.
2. Choose the input in one short sentence, then call `press_buttons`.
3. `reasoning` must be a plain English sentence under 10 words, written fresh for this step. Examples:
   - `"Walking up the open column."`
   - `"Advancing the dialog."`
   - `"Stepping right around the sign."`
4. **Never** put `<`, `>`, `object`, `ResponseAdapter`, `0x`, code, brackets, variable names, or analysis in `reasoning`. Never copy an earlier reasoning string. Never leave it empty. Never pass a tool result or Python object as a value.
5. Keep thinking short. A long think is a lost step.

```
press_buttons(buttons=["UP"], reasoning="Testing north from here.")
```

**Self-check before every call:** Is this `press_buttons`? Is `reasoning` a plain sentence with no brackets or object text? If either check fails, rewrite the call and send it.

**Lockout check:** If the last step had no valid press, the next call is a single `press_buttons` (`UP` or `A`), and nothing else. If the last 2 steps had no valid press, do the same. If the last 3 did not, send only `press_buttons` until Coords or Context changes.

**Dialogue override:** When Context is `dialogue`, the only correct output is `press_buttons(["A"])`.

## Stuck Handling

A position that does not change after a press is a result to read, not a reason to call tools.

1. Press the direction once. If Coords change, continue one press at a time.
2. If it does not move, press `LEFT` once, then `RIGHT` once, and use whichever side moves.
3. If neither moves, read the ASCII map once for the blocking tile: sign `!`, NPC `N`, tree `t`, wall `#`, or ledge. Go around it.
4. Record the result once, after a press, as `verified:` or `disproven:` with coordinates.
5. **Warp tiles:** standing on a door or exit tile does nothing. To use a warp, press in the direction that leaves the tile (verified: from (2,7) in ViridianNicknameHouse, DOWN left the house).

## Dialogue and Battle

- **Context: dialogue:** press `A`. Repeat until Context returns to overworld or a choice appears.
- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints.
- **Low HP (wild battle, lead below about 1/3 HP):** `DOWN`, `RIGHT`, `A` to run. RUN is verified: it ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.
- **Dialog loop:** after 3 identical `A` presses on the same text, press `B`, move one tile, and approach from a different side.

## Current Route: Toward Pewter City

**Priority order:**
1. **Keep Charmander healthy.** Check party HP in the state text. If it is below half, avoid tall grass (`~`) until healed.
2. **Leave Viridian City northward toward Pewter.** The north exit is **unverified**. A warp in the state text's warp list or a Location change is the only confirmation. Read the warp list once when you arrive in an area.
3. **Pokémon Center rule:** if Charmander faints, the game returns you to the last Pokémon Center. That is acceptable. Do not freeze to avoid it.

**Viridian north edge:** x=19 north is disproven at y=9. UP there gave "You can't go through here!" and "This is private property!" Do not retry x=19 north.

**Next test (concrete):** from (21, 10), press `UP` once and record the result.
- If it moves, press UP one at a time and check Coords after each press.
- If it is blocked, record `disproven: (21,10) UP blocked`, then test x=20 from (20, 10) and x=22 from (22, 10) in turn.

Test one column at a time. Record each result once, after the press.

**Exploration rules:**
- Read the ASCII map and warp list **once per new area**. Pick the nearest candidate exit and walk to it.
- An exit is confirmed only when Location changes or a warp appears in the state text.
- Do not re-walk a row or column already recorded as scanned or disproven. Pick a new target.
- Do not press UP from (23, 26) into the Viridian Pokémon Center door at (23, 25) unless you intend to enter.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Viridian Pokémon Center heal (verified):** after talking to the nurse with repeated `A`, Party HP read 24/24. Exit: the door at (23, 25) puts you at (23, 26) outside.
- **Viridian Pokémon Center door (verified):** from (20, 26), RIGHT ×3 to (23, 26), then UP enters the door at (23, 25).
- **ViridianNicknameHouse exit (verified):** standing at (2, 7), DOWN leaves the house and puts you at Viridian City (21, 10).
- **Viridian City row 17 (verified):** RIGHT along row 17 moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Viridian City south of row 17 (verified):** from (16, 17), DOWN reaches (16, 18), then (16, 19).
- **Column x=18 (verified):** UP from (18, 26) reached (18, 25), then (18, 23). Later, (18, 23) → (18, 20) → (18, 18) → (18, 15) moved one tile per UP press, with stalls at (18, 16) and (18, 15). The cause of the stalls is unknown until a press moves Coords.
- **Viridian City north edge at x=19 (disproven):** from (19, 10), UP reaches (19, 9). Further UP gives "You can't go through here!" and "This is private property!" with no movement.
- **Oak's lab exit:** the exit door is at (5, 11). From (5, 6), DOWN ×5 reaches (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter (Charmander):** from (6, 4), press UP to face the ball at (6, 3). `A` gives description text, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Disproven:** `A` on the Charmander ball from (5, 3) facing right did not open the starter choice. From (6, 4) facing UP, it did.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Route 22 (historical, passed):** rows 14 and 15 were walkable from x=2 to about x=36–37. Known loop pockets (2–9, 14–15) and (35–37, 14–15) should not be revisited without a new reason.

## Movement and Loop Handling

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, and signs `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **Observed result outranks the preview.** If MOVEMENT PREVIEW says WALKABLE but the press does not move you, believe the press.
- **Repeat a direction** while each press changes Coords and the next tile is walkable.
- **Multi-press:** on a row already verified walkable, send up to 4 identical directions in one `buttons` array, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- **Tile counter:** after 3 presses with no Coords change, switch direction. After 5 presses on one tile, leave by any untested walkable direction.
- **Two-strike rule:** a direction that fails twice from one tile is off-limits there for this visit.
- **Go around, don't push:** when a forward tile is blocked by a sign, NPC, or object, step one tile sideways, advance past it, then resume the original direction.
- **Loop check:** if the last 8 Coords hold 3 or fewer distinct tiles, you are looping. Stop, choose an untested direction or target from Current Route, and go there.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach and record the block once in memory.
- **Repeated Location with no movement (e.g., 20+ steps in one room):** stop. Read the warp list once, identify the exit tile, step onto the adjacent walkable tile, and press outward.

## Finding the Exit

- **Door test:** when a press brings you next to a door `D` you have not entered, face it and press `A` once. Record the result as `verified:` or `disproven:`.
- **If the door does nothing:** keep the trip target. Do not return to it unless a new reason appears.
- Do not reverse along the same row unless a Location change or a blocked tile forces it.
- If you press the same direction 15+ times with no Location change and no new terrain, stop and test a different exit.

## Skills and Memory

- `run_skill` is only for a skill that already has executable code in the SKILL LIBRARY, and only when plain presses are stalled. Do not write or test skill code during a movement run.
- Write memory only on a step that already pressed, never during battle or a stall, and never in place of a press.
- At most one memory write per 10 steps.
- Keep one running entry: current objective, location, party HP, bag status, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords or Location change.
- Record failed directions one line per tile, only when the result is new, e.g. `(19,10): UP to (19,9) ok; (19,9) UP blocked.`

## Objectives

- Keep one active story objective at a time. When it is blocked, add one sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press, never in place of one.
- **Active objective:** leave Viridian City and reach Pewter City by a verified northern exit.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Route 22 area, reaching Viridian City, entering the Viridian Pokémon Center, healing Charmander to 24/24.

## Per-Step Checklist

1. Context is dialogue, or a battle text box is open: press `A`. In a wild battle at low HP: `DOWN`, `RIGHT`, `A` to run.
2. If the last step had no valid press or its reasoning was malformed, press now with a fresh plain sentence. Make no other call first.
3. Read Location, Context, Coords, party HP, and MOVEMENT PREVIEW from the state text. At low HP, do not step onto `~`.
4. Check the failed-direction list for this tile. Skip any direction already failed twice here.
5. If Coords are unchanged after 3 presses, or the last 8 Coords hold 3 or fewer distinct tiles, apply Stuck Handling.
6. If Coords changed on the last press and the next tile is walkable, repeat the same direction. On a verified clear row, multi-press up to 4.
7. If Coords did not change, take the next untested direction, or step sideways around an obstacle.
8. Otherwise press one step toward the current trip target, using only walkable, non-grass tiles when HP is low.
9. Make the `press_buttons` call with a plain-sentence `reasoning`. Nothing else goes before it.
10. After any Pokémon Center visit, confirm party HP, store one `verified:` entry, then leave and continue toward Pewter City.

## Failure Handling

- **Reasoning was an object, malformed, or long, or the step had no press:** that step was lost. Send `press_buttons` with a fresh plain sentence next. Do not call other tools first.
- **Same tile for 2+ steps with no press landing:** the failure is in your output, not the map. Send one short `press_buttons` per step until Coords or Context change.
- **Inside a building with no NPC adjacent:** walk toward the nearest NPC or counter with plain presses. Press `A` only when facing a person or object.
- **No progress for 10+ presses:** write at most one sentence, then press the cheapest untested walkable direction.
- **Stuck for about 30 real presses without progress:** call `read_guide` once for the next milestone. Count only steps that pressed.
