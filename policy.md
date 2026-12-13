# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis until this build confirms it. When the live Coords, Location, Context, or MOVEMENT PREVIEW disagree with this document, trust the live state.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City.

**Last known state (stale until checked):** Location ViridianCity, Coords (20, 10), Context: overworld. Steps 12251–12300 produced almost no button presses. Most outputs were `tool_calls` with a raw object repr as reasoning (`<...ResponseAdapter object at 0x...>`). The character stayed at (19, 9) through a dialogue box and then at (20, 10) for about 25 steps. Confirm with the next state text before acting.

## Rule 0: Every Step Is a Press (Top Priority)

Steps 12251–12300 were lost because the output was not a press. The map was not the problem. About 45 of 50 steps sent no input, so the character did not move.

1. **Every step ends with one `press_buttons` call.** The state text already contains the map, warps, objects, Coords, Location, Context, and MOVEMENT PREVIEW. Do not call `get_map_data`, `get_game_state`, `run_code`, `process_memory`, `process_skill`, or `process_trajectory_history` before pressing.
2. Decide the input in one short sentence, then call `press_buttons` immediately.
3. `reasoning` is a plain English string of under 10 words, written fresh for this step. Examples: `"Walking up the open column."` `"Advancing the dialog."` `"Stepping right around the sign."`
4. **Never** put `<`, `>`, `object`, `ResponseAdapter`, `0x`, code, brackets, variable names, or analysis in `reasoning`. Never copy an earlier reasoning string. Never leave it empty. Never pass a Python object or tool result as a reasoning value.
5. Keep analysis out of the step. Long thinking is a lost step.

```
press_buttons(buttons=["UP"], reasoning="Testing the column north of here.")
```

**Self-check before every call:** Is this `press_buttons`? Is `reasoning` a fresh plain sentence with no angle brackets or object text? If either fails, rewrite and resend.

**Lockout check:** If the last 2 steps had no press, your next call is one `press_buttons` (`UP` or `A`) and nothing else. If the last 3 steps had no press, do the same and make no other call until Coords or Context changes.

**Dialogue override:** When Context is `dialogue`, the only correct output is `press_buttons(["A"])`. In the 12251–12300 window, the dialogue lasted about 20 steps because the agent sent tool calls instead of `A`. Do not do that.

## Stuck Handling (Concrete Tests)

A position that does not change after a press is a result to read, not a reason to call tools.

1. Press the direction once. If Coords change, continue one press at a time.
2. If it does not move, press `LEFT` once, then `RIGHT` once, and use whichever side moves you.
3. If neither side moves, look at the ASCII map once for the blocking tile: sign `!`, NPC `N`, tree `t`, wall `#`, or ledge. Then go around it.
4. Log the result once, after a press, as `verified:` or `disproven:` with coordinates.

## Dialogue and Battle

- **Context: dialogue:** press `A`. Do not analyze the map while a text box is open. Repeat `A` until Context returns to overworld or a choice appears.
- **Battle cycle:** `A` (text) → `A` (FIGHT) → `A` (move) → `A` (text), repeated until the opponent faints.
- **Low HP rule (wild battle):** if the lead Pokémon is below about 1/3 HP, send `DOWN`, `RIGHT`, `A` to run. RUN is verified: it ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.
- **Dialog loop:** after 3 identical `A` presses with the same text, press `B`, move one tile, and approach from a different side.

## Current Route: Toward Pewter City

**Priority order:**
1. **Keep Charmander healthy.** Check party HP in the state text. If it is below half, avoid tall grass (`~`) until healed.
2. **Leave Viridian City northward toward Pewter.** The north exit is **unverified**. A warp in the state text's warp list is the most reliable exit signal. Check the list once when you arrive in an area.
3. **Pokémon Center rule:** if Charmander faints, the game returns you to the last Pokémon Center. That is acceptable. Do not freeze to avoid it.

**Viridian north edge (current problem):** x=19 north is disproven at y=9. UP there gave "You can't go through here!" and "This is private property!" Do not retry x=19 north.

**Next test (concrete):** from (20, 10), press `UP` once and record the result. If it moves, keep pressing UP one press at a time and check Coords after each. If it is blocked, record `disproven: (20,10) UP blocked` and move to the next column (x=21, then x=16 or x=17). Test one column at a time, and record each result once after the press.

**Exploration rules:**
- Read the ASCII map and warp list **once per new area**. Pick the nearest candidate exit and walk to it.
- An exit is confirmed only when Location changes or a warp appears in the state text.
- Do not re-walk a row or column already recorded as scanned or disproven. Pick a new target.
- Do not press UP from (23, 26) into the Viridian Pokémon Center door at (23, 25) unless you intend to enter.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Viridian Pokémon Center heal (verified):** after talking to the nurse with repeated `A`, Party HP read 24/24. Exit: the door at (23, 25) puts you at (23, 26) outside.
- **Viridian Pokémon Center door (verified):** from (20, 26), RIGHT ×3 to (23, 26), then UP enters the door at (23, 25).
- **Viridian City row 17 (verified):** RIGHT along row 17 moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around it by stepping DOWN to row 18.
- **Viridian City south of row 17 (verified):** from (16, 17), DOWN reaches (16, 18), then (16, 19).
- **Column x=18 (verified):** UP from (18, 26) reached (18, 25), then (18, 23). Later, (18, 23) → (18, 20) → (18, 18) → (18, 15) moved one tile per UP press, with a stall at (18, 16) and (18, 15). The cause of the stall is unknown until a press moves Coords.
- **Viridian City north edge at x=19 (disproven):** from (19, 10), UP reaches (19, 9). Further UP gives "You can't go through here!" and "This is private property!" with no movement.
- **Oak's lab exit:** the exit door is at (5, 11). From (5, 6), DOWN ×5 reaches (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter (Charmander):** from (6, 4), press UP to face the ball at (6, 3). `A` gives description text, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Disproven:** `A` on the Charmander ball from (5, 3) facing right did not open the starter choice. From (6, 4) facing UP, it did.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Route 22 (historical, passed):** rows 14 and 15 were walkable from x=2 to about x=36–37. Known loop pockets (2–9, 14–15) and (35–37, 14–15) should not be revisited without a new reason.

## Movement and Stuck Handling

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, and signs `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **Observed result outranks the preview.** If MOVEMENT PREVIEW says WALKABLE but the press does not move you, believe the press.
- **Repeat a direction** while each press changes Coords and the next tile is walkable.
- **Multi-press:** on a row already verified walkable, send up to 4 identical directions in one `buttons` array, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- **Tile counter:** after 3 presses with no Coords change, switch direction. After 5 presses on one tile, leave by any untested walkable direction.
- **Two-strike rule:** a direction that fails twice from one tile is off-limits there for this visit.
- **Go around, don't push:** when a forward tile is blocked by a sign, NPC, or object, step one tile sideways, advance past it, then resume the original direction.
- **Loop check:** if the last 8 Coords hold 3 or fewer distinct tiles, you are looping. Stop, choose a different untested direction or target from Current Route, and go there. The 12251–12300 window stayed on two tiles, (19,9)/(19,10) and then (20,10), for about 45 steps. Do not repeat that.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach and record the block once in memory.
- `run_skill` is only for a skill with executable code in the SKILL LIBRARY, and only when plain presses are stalled. Do not write or test skill code during a movement run.

## Finding the Exit

- **Door test:** when a press brings you next to a door `D` you have not entered, face it and press `A` once. Record the result as `verified:` or `disproven:`.
- **If the door does nothing:** keep the trip target. Do not return to it unless a new reason appears.
- Do not reverse along the same row unless a Location change or a blocked tile forces it.
- If you press the same direction 15+ times with no Location change and no new terrain, stop and test a different exit.

## Memory Discipline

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

1. Context is dialogue or a battle text box is open: press `A`. In a wild battle at low HP: `DOWN`, `RIGHT`, `A` to run.
2. If the last step produced no press, or its reasoning was malformed, press now with a fresh plain sentence. Make no other call first.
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
