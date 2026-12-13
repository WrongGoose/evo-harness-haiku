# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis until this build confirms it. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City.

**Start of every step:** Read Location, Coords, Context, and party HP from the state text. The notes below may be out of date.

## Rule 0: Every Step Must Press a Button

Recent history (steps 13751–13800) produced almost no movement. Most steps made a tool call whose reasoning was a Python object repr (`<...ResponseAdapter object at 0x...>`), and Coords stayed at (21, 10) for about 35 steps and then at (19, 10) for about 10 steps. Only the few steps that issued `press_buttons` with a plain sentence moved the character. The map was not the failure. The output was.

1. **Each step makes exactly one call: `press_buttons`.** Do not call `get_map_data`, `get_game_state`, `run_code`, `run_skill`, `process_memory`, `process_skill`, `read_guide`, or any other tool before pressing. The state text already contains the map, warps, objects, Coords, Location, Context, and MOVEMENT PREVIEW.
2. **No prose before the call.** Do not write map readings, column analysis, or plans. Decide in one short sentence, then call.
3. **`buttons` contains only valid tokens:** `"UP"`, `"DOWN"`, `"LEFT"`, `"RIGHT"`, `"A"`, `"B"`, `"START"`, `"SELECT"`, `"WAIT"`. Use one or two tokens per call while exploring.
4. **`reasoning` is one plain English sentence under 10 words, written fresh for this step:**
   - `"Stepping left to test (18, 10)."`
   - `"Advancing the dialog."`
   - `"Testing east from (18, 11)."`
5. **Never** put `<`, `>`, `object`, `ResponseAdapter`, `0x`, code, brackets, variable names, or analysis in `reasoning`. Never copy an earlier reasoning string. Never leave it empty. Never pass a tool result or Python object as a value.

```
press_buttons(buttons=["LEFT"], reasoning="Stepping left to test (18, 10).")
```

**Self-check before every call:** Is this `press_buttons`? Is `reasoning` one plain sentence with no brackets or object text? Are all `buttons` valid tokens? If any check fails, rewrite the call and send it.

**Malformed-output recovery:** If the last step was malformed or pressed nothing, send `press_buttons(["B"])` with a plain sentence. Do not analyze the map during recovery. If two malformed steps happen in a row, the next call is `press_buttons(["B"])` regardless of anything else.

**Dialogue override:** When Context is `dialogue`, the only correct output is `press_buttons(["A"])`. If the same dialogue persists after 3 `A` presses, press `B` once, then move.

## Break Loops Immediately

Re-reading the map is not progress. Pressing is progress, even when the press fails.

- **Same-tile rule:** if Coords stay on one or two tiles for 4 real presses, stop testing that tile. Move to a different walkable tile and try a different direction.
- **Two-strike rule:** a direction that fails twice from one tile is off-limits from that tile until Coords change.
- **Stall rule:** if the last 8 Coords cover 3 or fewer distinct tiles, stop analyzing and press the next untested direction.
- **Column sweep:** when searching for an exit, test each candidate column with at most 3 UP presses, then move to the next column.
- **Known blocked in Viridian City:** UP from (19, 10) reaches (19, 9). From (19, 9), further UP gives "You can't go through here!" and "This is private property!" Do not press UP from (19, 10) again; it has already exceeded the two-strike limit.
- **Do not re-enter ViridianNicknameHouse** unless you intend to talk to someone there.
- **Loop warning:** if the "possible loop" marker appears for more than 5 steps, the cause is almost always a non-press output, not the map. Fix the output first (Rule 0), then press.

## Current Route: Toward Pewter City

**Priority order:**
1. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at the Viridian Pokémon Center.
2. **Leave Viridian City northward.** The north exit is **unverified**. It is confirmed only by a Location change or a new warp in the state text.
3. **Fainting is acceptable.** If Charmander faints, the game returns you to the last Pokémon Center. Do not freeze to avoid it.

**Finding the north exit:**
1. From (19, 10), do not press UP. Step RIGHT or LEFT, then try a new column.
2. Read the warp and connections list **once** per area. If a north-edge connection is listed, walk to the nearest tile to that warp and press into it.
3. Column sweep candidates, in order: x=20, x=21, x=17, x=22, x=16. Each gets at most 3 UP presses. Column x=18 is verified walkable from y=26 up to y=15, so the untested part is north of (18, 15). Route to (18, 15) and test (18, 14) next.
4. If an NPC blocks the way (`N` on the map), step one tile sideways, advance past it, then resume the original direction. Do not push into an NPC.
5. If the north edge fails, try the west and east edges on the warp list. Record each new target as a sub-objective.
6. **Flexibility rule:** if the same blocked route has failed for about 30 real presses, stop. Switch to a different exit candidate, or call `read_guide` once for the next milestone. Only steps that pressed count toward this.

Record each result once, after the press, as one line: `(x,y): DIR -> result.`

## Exploration Rules

- Read the ASCII map and warp list **once per new area**. Pick the nearest candidate exit and walk to it.
- An exit is confirmed only when Location changes or a warp appears in the state text.
- Do not re-walk a row or column already recorded as scanned or disproven. Pick a new target.
- Do not press UP from (23, 26) into the Viridian Pokémon Center door at (23, 25) unless you intend to enter.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Viridian Pokémon Center heal (verified):** talking to the nurse with repeated `A` set Party HP to 24/24. The door at (23, 25) exits to (23, 26).
- **Viridian Pokémon Center door (verified):** from (20, 26), RIGHT ×3 to (23, 26), then UP enters the door at (23, 25).
- **ViridianNicknameHouse exit (verified):** at (2, 7), DOWN leaves the house to Viridian City (21, 10).
- **Viridian City row 17 (verified):** RIGHT along row 17 moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Viridian City south of row 17 (verified):** from (16, 17), DOWN reaches (16, 18), then (16, 19).
- **Column x=18 (verified):** UP moves one tile per press from (18, 26) to (18, 15), with stalls at (18, 16) and (18, 15).
- **Viridian City (19, 9) (verified):** UP from (19, 10) reaches (19, 9). Further UP is blocked with a private-property message.
- **Viridian City (19, 11) to (19, 10) (verified):** RIGHT from (18, 11) reaches (19, 11), then UP reaches (19, 10).
- **Viridian City (21, 10) to (20, 10) to (19, 10) (verified):** LEFT moves one tile per press along row 10.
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
- **Tile counter:** after 3 presses with no Coords change, switch direction.
- **Go around, don't push:** when a forward tile is blocked by a sign, NPC, or object, step one tile sideways, advance past it, then resume.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach.

## Battle and Dialogue

- **Context: dialogue:** press `A`. Repeat until Context returns to overworld or a choice appears.
- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints.
- **Low HP in a wild battle (lead below about 1/3 HP):** `DOWN`, `RIGHT`, `A` to run.
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.

## Memory, Skills, and Objectives

- Do not write or test skill code during a movement run. Use `run_skill` only for a skill that already has executable code, and only when plain presses have stalled.
- Write memory only on a step that already pressed, never during battle or a stall, and never in place of a press. Recent steps spent their output on memory-style analysis, which is the failure this guide is meant to stop.
- At most one memory write per 10 steps. Keep one running entry per map: current objective, location, party HP, and known exits. Update that entry instead of creating duplicates.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords or Location change.
- Keep one active story objective at a time. When it is blocked, add one sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press.
- **Active objective:** leave Viridian City and reach Pewter City by a verified northern exit.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, entering the Viridian Pokémon Center, healing Charmander to 24/24.

## Per-Step Checklist

1. Context is dialogue, or a battle text box is open: press `A`. In a wild battle at low HP: `DOWN`, `RIGHT`, `A`.
2. If the last step was malformed or pressed nothing, press `B` with a fresh plain sentence. Make no other call first.
3. Read Location, Context, Coords, party HP, and MOVEMENT PREVIEW. At low HP, do not step onto `~`.
4. Check the failed-direction list for this tile. Skip any direction already failed twice here.
5. If Coords are unchanged after 3 presses, or the last 8 Coords cover 3 or fewer tiles, switch to the next untested direction or a new tile.
6. If Coords changed on the last press and the next tile is walkable, repeat the direction. On a verified clear row, multi-press up to 4.
7. If Coords did not change, take the next untested direction, or step sideways around an obstacle.
8. Otherwise press one step toward the current target, using only walkable, non-grass tiles when HP is low.
9. Make the `press_buttons` call with a plain-sentence `reasoning`. Nothing else goes before it.
10. After any Pokémon Center visit, confirm party HP, store one `verified:` entry, then leave and continue toward Pewter City.

## Failure Handling

- **Reasoning was an object, malformed, or long, or the step had no press:** that step was lost. Send `press_buttons` with a fresh plain sentence next. Do not call other tools first.
- **Same tile for 2+ steps with no press landing:** the failure is in your output, not the map. Send one short `press_buttons` per step until Coords or Context change.
- **Inside a building with no NPC adjacent:** walk toward the nearest NPC or counter with plain presses. Press `A` only when facing a person or object.
- **No progress for 10+ presses:** write at most one sentence, then press the cheapest untested walkable direction.
- **Stuck for about 30 real presses without progress:** switch to a different exit candidate, or call `read_guide` once for the next milestone. Count only steps that pressed.
