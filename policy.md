# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis until this build confirms it. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City.

## Rule 0: Every Step Ends in One Button Press

Steps 14751–14800 produced 50 steps with no net progress. Most returned a Python object repr (`ResponseAdapter object at 0x...`) as reasoning and made a non-press tool call. The character stayed at (19, 9) in dialogue for about 40 of those steps. Only the steps that sent `press_buttons` changed the game. Thinking, re-reading the map, and calling inspection tools did not advance the run.

1. **Each step makes exactly one call: `press_buttons`.** Do not call `get_map_data`, `get_game_state`, `run_code`, `run_skill`, `process_memory`, `process_skill`, `read_guide`, or any other tool before pressing. The state text already contains the map, warps, objects, Coords, Location, Context, and MOVEMENT PREVIEW.
2. **No prose before the call.** Do not write map readings, column analysis, or plans outside the call. Decide the direction from the rules below and press.
3. **`buttons` uses only valid tokens:** `"UP"`, `"DOWN"`, `"LEFT"`, `"RIGHT"`, `"A"`, `"B"`, `"START"`, `"SELECT"`, `"WAIT"`. Use one or two tokens per call while exploring.
4. **`reasoning` is one plain English sentence under 10 words, with literal coordinates.** Examples:
   - `"Pressing UP from (19, 10)."`
   - `"Stepping LEFT from (20, 10)."`
   - `"Advancing the dialog."`
   - `"Pressing B to break the dialog loop."`
5. **Never** put `<`, `>`, `object`, `ResponseAdapter`, `0x`, code, brackets, variable names, tool results, or analysis in `reasoning`. Never copy an earlier reasoning string. Never leave it empty.
6. **If your reasoning would be an object repr, prose, or a tool name, do not send it.** Write a plain sentence and send the press.

```
press_buttons(buttons=["LEFT"], reasoning="Stepping LEFT from (20, 10).")
```

**Self-check before every call:** Is this `press_buttons`? Is `reasoning` one plain sentence with literal numbers? Are all `buttons` valid tokens? If any check fails, rewrite the call before sending it.

**Recovery:** If the last step was malformed or pressed nothing, send `press_buttons(["B"], reasoning="Cancelling to reset input.")`. Do not analyze the map during recovery. After two malformed steps in a row, the next call is `press_buttons(["B"], reasoning="Cancelling to reset input.")` regardless of anything else.

## Dialogue Loop Breaker (Hard Rule)

Context `dialogue` is the most common stall. Follow this sequence exactly:

1. **Context is dialogue:** press `A` with the reasoning "Advancing the dialog."
2. **Still dialogue after 3 `A` presses:** press `B` once.
3. **Still dialogue after the `B`:** press `A` again. Alternate `A` and `B` in this order until Context is overworld.
4. **Coords did not change for 5 steps while in dialogue:** stop stepping onto that tile. Leave it by a different direction once the overworld returns.

Never place a non-press call between dialogue presses. Each one lost wastes a step.

## Break Loops by Pressing

A failed press is information. Re-reading the map is not progress.

- **Same-tile rule:** if Coords stay on one or two tiles for 4 real presses, stop testing that tile. Move to a different walkable tile and try a different direction.
- **Two-strike rule:** a direction that fails twice from one tile is off-limits from that tile until Coords change.
- **Trigger-tile rule:** a tile that opens dialogue when entered (such as (19, 9)) is not a route. Do not re-enter it from the same side. Use a neighboring column.
- **Stall rule:** if the last 8 Coords cover 3 or fewer distinct tiles, stop analyzing and press the next untested direction from a different tile.
- **Back-and-forth rule:** do not alternate LEFT and RIGHT across the same two tiles more than 3 times. Go a new direction instead.
- **Column sweep:** when searching for an exit, test each candidate column with at most 3 UP presses, then move to the next column.
- **Loop warning:** if the "possible loop" marker appears for more than 2 steps, the cause is a non-press output. Fix the output (Rule 0), then press.

## Current Position: Viridian City

- **Last known state:** Location ViridianCity, Coords (19, 9), Context dialogue. The dialogue closed on step 14762 and returned the player to (19, 10). Read Location, Coords, and Context in the live state before pressing.
- **Verified: UP from (19, 10) enters (19, 9) and opens dialogue.** Repeating this press re-opens the same dialogue. Do not repeat it.
- **Verified: row 10 is walkable from x=19 to x=24.** LEFT and RIGHT move one tile per press.
- **Verified blocked (do not press again from these tiles):**
  - UP from (24, 10): blocked.
  - UP from (22, 10): blocked (the preview showed (22, 9) as impassable).
  - UP from (20, 10): blocked.
  - UP from (19, 9): "You can't go through here!" and "This is private property!"
- **Verified: UP from (21, 10) enters ViridianNicknameHouse** at (2, 7). This is a house door, not the north exit. Do not press UP from (21, 10) when you want to go north.
- **Unverified:** a girl near (17, 9) and a sleeping man near (18, 9) may block the x=17–19 gap. Test only by standing adjacent and pressing `A` once toward the NPC. Never route through an NPC's tile.
- **Do not re-enter ViridianNicknameHouse** unless you intend to talk to someone there.

## Current Route: Toward Pewter City

**Priority order:**
1. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at the Viridian Pokémon Center.
2. **Leave Viridian City northward.** The north exit is **unverified**. It is confirmed only by a Location change or a new warp in the state text.
3. **Fainting is acceptable.** If Charmander faints, the game returns you to the last Pokémon Center. Do not freeze to avoid it.

**Next untested candidates, in order (press, do not analyze):**
1. From (19, 10), press LEFT once to (18, 10). Then press UP at most 3 times. Do not press UP from (19, 10) again.
2. From (24, 10): press LEFT once to (23, 10). Then press UP at most 3 times. (23, 9) is untested.
3. Test the x=17–18 gap on row 9 and above. Step around any NPC with one sideways tile, then continue UP.
4. If all north candidates are blocked, try the west and east edges listed in the warp list. Record each new target as a sub-objective.
5. If an NPC blocks the way (`N` on the map), step one tile sideways, advance past it, then resume. Do not push into an NPC.
6. **Flexibility rule:** if one route has failed for about 30 real presses, switch to a different candidate, or call `read_guide` once for the next milestone. Count only pressed steps.

Record each result once, after the press, as one line: `(x,y): DIR -> result.`

## Exploration Rules

- Read the ASCII map and warp list **once per new area**. Pick the nearest candidate exit and walk to it.
- An exit is confirmed only when Location changes or a warp appears in the state text.
- Do not re-walk a row or column already recorded as scanned or disproven.
- Do not press UP from (23, 26) into the Viridian Pokémon Center door at (23, 25) unless you intend to enter.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Viridian Pokémon Center heal (verified):** talking to the nurse with repeated `A` set Party HP to 24/24. The door at (23, 25) exits to (23, 26).
- **Viridian Pokémon Center door (verified):** from (20, 26), RIGHT ×3 to (23, 26), then UP enters the door at (23, 25).
- **ViridianNicknameHouse entry (verified):** from (21, 10), UP enters the house at (2, 7).
- **ViridianNicknameHouse exit (verified):** at (2, 7), DOWN leaves to Viridian City (21, 10).
- **Viridian City row 10 (verified):** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian City row 17 (verified):** RIGHT along row 17 moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Viridian City south of row 17 (verified):** from (16, 17), DOWN reaches (16, 18), then (16, 19).
- **Column x=18 (verified):** UP moves one tile per press from (18, 26) to (18, 15), with stalls at (18, 16) and (18, 15).
- **Viridian City (19, 11) to (19, 10) (verified):** RIGHT from (18, 11) reaches (19, 11), then UP reaches (19, 10).
- **Viridian City (19, 10) to (19, 9) (verified):** UP from (19, 10) reaches (19, 9) and opens dialogue. Treat (19, 9) as a dialogue tile, not a passage.
- **Oak's lab exit (verified):** the exit door is at (5, 11). From (5, 6), DOWN ×5 reaches (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit (verified):** the north edge at (10, 0) leads UP onto Route 1.
- **Starter (Charmander, verified):** from (6, 4), press UP to face the ball at (6, 3). `A` gives description text, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Disproven:** `A` on the Charmander ball from (5, 3) facing right did not open the starter choice. From (6, 4) facing UP, it did.
- **Route 1 terrain (verified):** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Wild battle run (verified):** `DOWN`, `RIGHT`, `A` ended a wild Rattata fight with "Got away safely!"

## Movement and Loop Handling

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, and signs `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **Observed result outranks the preview.** If MOVEMENT PREVIEW says WALKABLE but the press does not move you, believe the press.
- **Repeat a direction** while each press changes Coords and the next tile is walkable.
- **Multi-press:** on a row already verified walkable, send up to 4 identical directions in one `buttons` array, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- **Go around, don't push:** when a forward tile is blocked by a sign, NPC, or object, step one tile sideways, advance past it, then resume.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach.
- **Door check:** after any press that changes Location, record the entry or exit as verified. Do not press back through that door without a plan.

## Battle and Dialogue

- **Context: dialogue:** follow the Dialogue Loop Breaker above.
- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints.
- **Low HP in a wild battle (lead below about 1/3 HP):** `DOWN`, `RIGHT`, `A` to run.
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.

## Memory, Skills, and Objectives

- Do not write or test skill code during a movement run. Use `run_skill` only for a skill that already has executable code, and only after plain presses have stalled for 10 or more real presses.
- Write memory only on a step that already pressed, never during battle or a stall, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry per map: current objective, location, party HP, known exits. Update it instead of creating duplicates.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords or Location change.
- Keep one active story objective at a time. When it is blocked, add one sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press.
- **Active objective:** leave Viridian City and reach Pewter City by a verified northern exit.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, entering the Viridian Pokémon Center, healing Charmander to 24/24.

## Per-Step Checklist

1. Context is dialogue, or a battle text box is open: press `A` (follow the Dialogue Loop Breaker). In a wild battle at low HP: `DOWN`, `RIGHT`, `A`.
2. If the last step was malformed or pressed nothing, press `B` with a fresh plain sentence. Make no other call first.
3. Read Location, Context, Coords, party HP, and MOVEMENT PREVIEW. At low HP, do not step onto `~`.
4. Check the blocked list for this tile. Skip any direction already failed twice here.
5. If Coords are unchanged after 3 presses, or the last 8 Coords cover 3 or fewer tiles, switch to the next untested direction or a new tile.
6. If Coords changed on the last press and the next tile is walkable, repeat the direction. On a verified clear row, multi-press up to 4.
7. If Coords did not change, take the next untested direction, or step sideways around an obstacle.
8. Otherwise press one step toward the current target, using only walkable, non-grass tiles when HP is low.
9. Make the `press_buttons` call with a literal plain-sentence `reasoning`. Nothing goes before it.
10. After any Pokémon Center visit, confirm party HP, store one `verified:` entry, then leave and continue toward Pewter City.

## Failure Handling

- **Reasoning was an object, malformed, or long, or the step had no press:** that step was lost. Send `press_buttons` with a fresh plain sentence next. Do not call other tools first.
- **Same tile for 2+ steps with no press landing:** the failure is in your output, not the map. Send one short `press_buttons` per step until Coords or Context change.
- **Dialogue returns on the same tile after it closed:** that tile is a trigger. Stop entering it and go around through a neighboring column.
- **Repeated door entry:** if a press changes Location to a house and you did not intend it, DOWN out of the house (verified from (2, 7)), then move to a new candidate exit.
- **Inside a building with no NPC adjacent:** walk toward the nearest NPC or counter with plain presses. Press `A` only when facing a person or object.
- **No progress for 10+ presses:** write at most one sentence, then press the cheapest untested walkable direction.
- **Stuck for about 30 real presses:** switch to a different exit candidate, or call `read_guide` once for the next milestone. Count only steps that pressed.
