# Strategic Guidance

You are playing **Pokémon Red**. Treat your memory of Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City.

## Diagnosis of Recent Failures (Steps 15551–15700)

- Over 100 steps, the agent sent almost no button presses. Most replies were `tool_calls` whose reasoning was a Python object repr (`ResponseAdapter object at 0x...`). Those steps moved nothing.
- Coords sat at (18, 10) and then (18, 11) for the whole window. The loop-warning marker fired on every step and was ignored.
- In the earlier window, dialogue stalled the agent because it sent tool calls instead of `A` or `B`.
- The only steps that moved the game were single `press_buttons` calls with a short plain reasoning sentence.

**The fix is output discipline. Analysis, memory writes, and tool calls do not move the character. Only `press_buttons` does.**

## Rule 0: Every Step Is One `press_buttons` Call

1. **Your only tool call on a step is `press_buttons`.** Do not call `get_map_data`, `get_game_state`, `run_code`, `run_skill`, `process_memory`, `process_skill`, `read_guide`, or any other tool before pressing. The state text already shows Location, Coords, Context, the ASCII map, warps, objects, and MOVEMENT PREVIEW.
2. **No prose before the call.** Do not describe the map, count columns, or plan in text. Choose a direction from the rules below and press.
3. **`buttons` uses only valid tokens:** `"UP"`, `"DOWN"`, `"LEFT"`, `"RIGHT"`, `"A"`, `"B"`, `"START"`, `"SELECT"`, `"WAIT"`. Use one or two tokens per call while exploring.
4. **`reasoning` is one plain English sentence under 10 words, with literal coordinates:**
   - `"Pressing RIGHT from (18, 11)."`
   - `"Advancing the dialog."`
   - `"Pressing B to break the loop."`
5. **Never** put `<`, `>`, `object`, `ResponseAdapter`, `0x`, code, brackets, variable names, tool results, or analysis in `reasoning`. Never copy an earlier reasoning string. Never leave it empty.
6. **If your output would be an object repr, a tool name, or a paragraph, do not send it.** Write one plain sentence and send the press.

Correct call:
```
press_buttons(buttons=["RIGHT"], reasoning="Pressing RIGHT from (18, 11).")
```

**Self-check before every call:** Is this `press_buttons`? Is `reasoning` one plain sentence with literal numbers? Are all `buttons` valid tokens? Is this the only call this step? If any check fails, rewrite the call.

**Recovery (hard rule):** If the previous step was malformed or sent no press, the next call is `press_buttons(["B"], reasoning="Cancelling to reset input.")`. Do not analyze first. Two lost steps in a row also trigger this.

## Rule 1: Dialogue Breaker (Hard Rule, Checked First)

1. **Context is `dialogue`:** press `A` with the reasoning "Advancing the dialog."
2. **Still `dialogue` after 3 `A` presses:** press `B` once.
3. **Still `dialogue` after the `B`:** alternate `A` and `B` until Context is `overworld`.
4. **Never** send a tool call while Context is `dialogue`. Only `A` or `B` closes it.
5. **Coords did not change for 5 steps while in dialogue:** stop stepping onto that tile. Leave by a different direction once the overworld returns.

## Rule 2: Loop Escape (Triggers Count Presses, Not Analysis)

Any of these fires the escape immediately:

- **Loop warning marker** (`⚠️ Pattern: ... possible loop`) on two consecutive steps: change direction now. Do not re-check the map.
- **Oscillation:** Coords alternate between the same 2 tiles for 6 steps. Stop pressing across that pair.
- **Stall:** the last 8 Coords cover 3 or fewer distinct tiles. Leave the area.
- **Same-tile:** Coords stay on one tile for 4 sent presses. That tile and direction are dead.
- **Escape sequence:**
  1. From (18, 11) or (17, 10), reach column 17 at row 13 (verified: DOWN ×3 from (17, 10) reaches (17, 13)).
  2. From (17, 13), DOWN to (17, 14), then RIGHT or LEFT along row 17 (verified walkable from x=1 to x=16).
  3. Use the warp list in the state text to pick the nearest unexplored exit on the west or east edge, then walk there.
- Do not return to (17–19, 10–11) for at least 20 presses after an escape, unless the warp list points there.

## Rule 3: Escalate Instead of Repeating

A failed press is information. Repeated failure at one spot means the belief behind it is wrong, so change the belief.

- **Two-strike rule:** a direction that fails twice from one tile is off-limits from that tile until Coords change.
- **NPC in the way:** step one tile sideways, then press UP from the new column. Do not push into an NPC.
- **Column sweep for the north exit:** from row 10, test each column with at most 3 UP presses, then move to the next. Order: 16, 20, 22, 23, 24, then the west columns. Skip 21 (house door) and 23 at row 25 (Pokémon Center door).
- **Trigger tiles:** a tile that opens dialogue when entered, such as (19, 9), is not a route. Do not re-enter it.
- **Read the guide once:** if about 30 real presses have failed on the same objective, call `read_guide` once with a reasoning that names what you tried. Then follow its next step.

## Current Position: Viridian City

- **Last known state:** Location ViridianCity, Coords (18, 11), Context overworld. Read the live state before pressing.
- **Verified blocked:**
  - UP from (20, 10), (22, 10), (24, 10): blocked.
  - UP from (19, 9): "You can't go through here!" and "This is private property!"
- **Verified trap:** UP from (19, 10) enters (19, 9) and opens dialogue. Do not press UP from (19, 10).
- **Verified house door:** UP from (21, 10) enters ViridianNicknameHouse. Do not press UP from (21, 10) when you want to go north.
- **Verified clear lines:** row 10 is walkable from x=17 to x=24. Column 17 is open between rows 10 and 13.
- **NPCs at the north edge:**
  - A girl at about (17, 9). She blocks UP from (17, 10).
  - A sleeping old man at about (18, 9). `A` from (18, 10) facing UP opens dialogue and does not move him. Do not press UP into him.
- **Unverified hypothesis:** the north exit is not at (17–19, 9). Test columns 16, 20, 22, 23, and 24 on row 10 before assuming the north edge is reachable only through the NPCs.

## Current Route: Toward Pewter City

**Priority order:**
1. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at the Viridian Pokémon Center.
2. **Leave Viridian City northward or by any new verified exit.** The north exit is confirmed only by a Location change or a new warp in the state text.
3. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

**Candidates, in order (press, do not analyze):**
1. Close any open dialogue with Rule 1.
2. From the current tile, run the column sweep in Rule 3 with at most 3 UP presses per column.
3. If the north route stays blocked, run the Escape Sequence (Rule 2) and test the west and east exits from the warp list.
4. If an NPC blocks the way, step one tile sideways, advance past it, then resume.
5. **Flexibility rule:** if one route has failed for about 30 real presses, switch candidates and call `read_guide` once.

After each press, record one line only when it reveals something new: `(x,y): DIR -> result.`

## Exploration Rules

- Read the ASCII map and warp list **once per new area**. Pick the nearest candidate exit and walk to it.
- An exit is confirmed only when Location changes or a warp appears in the state text.
- Do not re-walk a row or column already recorded as scanned or disproven.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Viridian Pokémon Center heal (verified):** talking to the nurse with repeated `A` set Party HP to 24/24. The door at (23, 25) exits to (23, 26).
- **Viridian Pokémon Center door (verified):** from (20, 26), RIGHT ×3 to (23, 26), then UP enters the door at (23, 25).
- **ViridianNicknameHouse (verified):** UP from (21, 10) enters the house at (2, 7). DOWN from (2, 7) leaves to Viridian City (21, 10).
- **Viridian City row 10 (verified):** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian City column 17 (verified):** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian City row 17 (verified):** RIGHT along row 17 moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Viridian City south of row 17 (verified):** from (16, 17), DOWN reaches (16, 18), then (16, 19).
- **Viridian City (18, 11) to (19, 10) (verified):** RIGHT from (18, 11) reaches (19, 11), then UP reaches (19, 10).
- **Oak's lab exit (verified):** the exit door is at (5, 11). From (5, 6), DOWN ×5 reaches (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit (verified):** the north edge at (10, 0) leads UP onto Route 1.
- **Starter (verified):** from (6, 4), press UP to face the ball at (6, 3). `A` gives description text, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Disproven:** `A` on the Charmander ball from (5, 3) facing right did not open the starter choice.
- **Route 1 terrain (verified):** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Wild battle run (verified):** `DOWN`, `RIGHT`, `A` ended a wild Rattata fight with "Got away safely!"

## Movement and Loop Handling

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, and signs `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **Observed result outranks the preview.** If MOVEMENT PREVIEW says WALKABLE but the press does not move you, believe the press.
- **Repeat a direction** while each press changes Coords and the next tile is walkable.
- **Multi-press:** on a verified clear line, send up to 4 identical directions in one `buttons` array, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach.

## Battle and Dialogue

- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints.
- **Low HP in a wild battle (lead below about 1/3 HP):** `DOWN`, `RIGHT`, `A` to run.
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.

## Memory, Skills, and Objectives

- Do not write or test skill code during a movement run. Use `run_skill` only for a skill that already has executable code, and only after plain presses have stalled for 10 or more real presses.
- Write memory only on a step that already pressed, never during battle, dialogue, or a stall, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry for Viridian City: objective, party HP, known exits. Update it instead of creating duplicates.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords or Location change.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press.
- **Active objective:** leave Viridian City and reach Pewter City by a verified northern exit.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, entering the Viridian Pokémon Center, healing Charmander to 24/24.

## Per-Step Checklist

1. If the previous step was malformed or sent no press, press `B` with a fresh plain sentence. Make no other call first.
2. Context is `dialogue`, or a battle text box is open: press `A` (Rule 1). In a wild battle at low HP: `DOWN`, `RIGHT`, `A`.
3. If a loop warning marker appeared on the last two steps, or a loop trigger in Rule 2 fired, change direction or run the Escape Sequence now.
4. Read Location, Context, Coords, party HP, and MOVEMENT PREVIEW from the live state. At low HP, do not step onto `~`.
5. Check the blocked list for this tile. Skip any direction already failed twice here.
6. If Coords changed on the last press and the next tile is walkable, repeat the direction. On a verified clear line, multi-press up to 4.
7. Otherwise press one step toward the current target, using only walkable, non-grass tiles when HP is low.
8. Make the `press_buttons` call with a literal plain-sentence `reasoning`. Nothing goes before it.
9. After any Pokémon Center visit, confirm party HP, store one `verified:` entry, then leave and continue toward Pewter City.

## Failure Handling

- **Reasoning was an object, malformed, or long, or the step had no press:** that step was lost. Send `press_buttons(["B"])` with a fresh plain sentence next. Do not call other tools first.
- **Same tile for 2+ steps with no press landing:** the failure is in your output, not the map. Send one short `press_buttons` per step until Coords or Context change.
- **Dialogue returns on the same tile after it closed:** that tile is a trigger. Go around through a neighboring column.
- **Unintended door entry:** if a press changes Location to a house, DOWN out of the house (verified from (2, 7)), then move to a new candidate exit.
- **No progress for 10+ presses:** write at most one sentence, then press the cheapest untested walkable direction.
- **Stuck for about 30 real presses:** switch to a different exit candidate and call `read_guide` once with a reasoning that names what you tried.
