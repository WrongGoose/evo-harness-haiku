# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City.

## What Went Wrong (Steps 16251–16700)

- For roughly 450 steps, every `reasoning` field was an object repr (`<...ResponseAdapter object at 0x...>`). No press reached the game. Coords stayed at (18, 11) in Viridian City the whole time.
- The loop warning fired on every step. It was accurate, but it described a symptom of lost presses, not a map problem. Re-reading the map did nothing.
- The persistent-failure rule existed, but it was never triggered. Its trigger was too buried in a long document. It is restated below as the first rule.

**Core rule: the game moves only when a valid `press_buttons` call goes out with a plain-English `reasoning` string typed as literal text.**

## Rule 0: Output Integrity (Checked Before Everything)

1. Your only tool call on a step is `press_buttons`, unless you are executing the persistent-failure recovery below. Do not call `get_map_data`, `get_game_state`, `run_code`, `run_skill`, `process_memory`, `process_skill`, `read_guide`, or any other tool before a press.
2. No prose before the call. Do not describe the map, count tiles, or plan in text.
3. `buttons` uses only valid tokens: `"UP"`, `"DOWN"`, `"LEFT"`, `"RIGHT"`, `"A"`, `"B"`, `"START"`, `"SELECT"`, `"WAIT"`. Use one or two tokens per call while exploring.
4. `reasoning` is one short sentence with literal numbers typed in. Use these templates:
   - `"Pressing [DIR] from ([x], [y])."`
   - `"Advancing the dialog."`
   - `"Pressing A to talk."`
   - `"Cancelling to reset input."`
5. Never put `<`, `>`, `object`, `ResponseAdapter`, `0x`, code, brackets, variable names, tool names, or analysis in `reasoning`. Never copy an earlier reasoning string. Never leave it empty. A longer reasoning string is not a fix.

**Self-check before every call:** Is this `press_buttons`? Is `reasoning` a filled-in template with literal numbers? Are all `buttons` valid tokens? Is this the only call? If any answer is wrong, rewrite the call from the template.

Correct call:
```
press_buttons(buttons=["RIGHT"], reasoning="Pressing RIGHT from (18, 11).")
```

**Lost-step recovery:** If the previous step was malformed or sent no press, the next call is `press_buttons(["B"], reasoning="Cancelling to reset input.")`. Do not analyze the failure. Do not comment on it.

**Persistent-failure protocol (MANDATORY, triggers on the 3rd lost step):**
1. Count lost steps. A step is lost if its `reasoning` was not a literal template string, or if it sent no press.
2. On the 3rd consecutive lost step, the next step is: (a) `press_buttons(["B"], reasoning="Cancelling to reset input.")`, then (b) `evolve_harness` with reasoning naming the failure, for example: "reasoning rendered as ResponseAdapter object repr for N steps, no press landed, Coords stuck at (18, 11)."
3. After that, resume single plain presses from the templates.
4. Do not wait for the automatic cycle. Do not keep reasoning about the map while presses are failing.

## Rule 1: Dialogue Breaker

1. Context is `dialogue`: press `A` with "Advancing the dialog."
2. Still `dialogue` after 3 `A` presses: press `B` once.
3. Still `dialogue` after the `B`: alternate `A` and `B` until Context is `overworld`.
4. Never send a non-press tool call while Context is `dialogue`.
5. Coords unchanged for 5 steps in dialogue: stop stepping onto that tile. Leave by a different direction once the overworld returns.

## Rule 2: Loop Escape (Triggered by Coords, Not by Analysis)

A loop warning means change what you press, not think longer.

- **Loop warning on 2 consecutive steps:** change direction on the next press. Do not re-read the map.
- **Loop warning on 3+ consecutive steps:** first run the Rule 0 self-check. If the reasoning was malformed, the problem is output, not the map. If it was valid: send `B`, then one plain press per step, changing direction each time, until Coords change.
- **Oscillation:** Coords alternate between the same 2 tiles for 6 steps. Stop pressing across that pair.
- **Stall:** the last 8 Coords cover 3 or fewer tiles. Leave the area.
- **Same tile:** Coords stay on one tile for 4 sent presses. That tile and direction are dead.

## Rule 3: Escalate Instead of Repeating

A failed press is information. Repeated failure at one spot means the belief behind it is wrong, so change the belief.

- **Two-strike rule:** a direction that fails twice from one tile is off-limits from that tile until Coords change.
- **NPC in the way:** step one tile sideways, then press the needed direction from the new column. Never push into an NPC.
- **Trigger tiles:** a tile that opens dialogue when entered is not a route. Do not re-enter it.
- **Column sweep for a north exit:** from the top walkable row, test each column with at most 3 UP presses, then move to the next column. Skip known door tiles.
- **Stuck for about 30 real presses on one objective:** call `read_guide` once, naming what you tried. Then switch to a different candidate and follow the guide's next step.

## Current Position: Viridian City

- **Last known state:** ViridianCity, Coords (18, 11), Context overworld. Read the live state before pressing.
- **Verified blocked:**
  - UP from (20, 10), (22, 10), (24, 10).
  - UP from (19, 9): "You can't go through here!" and "This is private property!"
- **Trap:** UP from (19, 10) enters (19, 9) and opens dialogue. Do not press UP from (19, 10).
- **House door:** UP from (21, 10) enters the nickname house. Do not press UP from (21, 10) when you want to go north.
- **NPCs at the north edge:** a girl near (17, 9) blocks UP from (17, 10). A sleeping old man near (18, 9) did not move after one A press from (18, 10) facing UP.
- **Hypotheses, test one at a time, in this order:**
  1. The old man may react to more A presses from (18, 10) facing UP. Give him up to 6 A presses total, then stop.
  2. The north exit may be in a column other than 17–19. Column-sweep row 10 at columns 16, 20, 22, 23, and 24, at most 3 UP presses each.
- **Route note:** the way north from Viridian leads toward Route 2, then Pewter. Confirm an exit only by a Location change or a new warp in the state text, not by assumption.

## Current Route: Toward Pewter City

**Priority order:**
1. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at the Viridian Pokémon Center.
2. **Leave Viridian City northward, or by any new verified exit.**
3. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

**Candidates, in order (press, do not analyze):**
1. Close any open dialogue with Rule 1.
2. Old man hypothesis: up to 6 A presses from (18, 10) facing UP.
3. Column sweep on row 10, at most 3 UP presses per column.
4. If the north route stays blocked, use the Escape (Rule 2) and test the west and east exits from the warp list.
5. If an NPC blocks the way, step one tile sideways, advance past it, then resume.
6. If a candidate fails for about 30 real presses, switch candidates and call `read_guide` once.

## Exploration Rules

- Read the ASCII map and warp list **once per new area**. Pick the nearest candidate exit and walk to it.
- Do not re-walk a row or column already recorded as scanned or disproven.
- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, and signs `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **Observed result outranks the preview.** If MOVEMENT PREVIEW says WALKABLE but the press does not move you, believe the press.
- **Multi-press:** on a verified clear line, send up to 4 identical directions in one call, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. After 2 tries, change approach.

## Verified Mechanics

Write `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them. Re-check stale coordinates against the live state before relying on them.

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set Party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Viridian south of row 17:** from (16, 17), DOWN reaches (16, 19).
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Wild battle escape:** `DOWN`, `RIGHT`, `A` ended a wild Rattata fight with "Got away safely!"

## Battle and Dialogue

- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints or flees.
- **Low HP in a wild battle (lead below about 1/3 HP):** `DOWN`, `RIGHT`, `A` to run.
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.

## Memory, Skills, and Objectives

- Write memory only on a step that already pressed, never during battle or dialogue, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry for Viridian City (objective, party HP, known exits). Update it instead of creating duplicates.
- Do not write or test skill code during a movement run. Use `run_skill` only on a skill that already has working code, and only after plain presses have stalled for 10 or more real presses.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press.
- **Active objective:** leave Viridian City and reach Pewter City by a verified northern exit.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

## Per-Step Checklist

1. Was the previous step lost (malformed reasoning or no press)? If yes, press `B` with "Cancelling to reset input." If this is the 3rd lost step in a row, run the Persistent-failure protocol first.
2. Context is `dialogue`, or a battle text box is open: press `A` (Rule 1). In a wild battle at low HP: `DOWN`, `RIGHT`, `A`.
3. A loop warning fired on the last two steps, or a Rule 2 trigger fired: change direction now.
4. Read Location, Context, Coords, party HP, and MOVEMENT PREVIEW from the live state. At low HP, do not step onto `~`.
5. Check the blocked list for this tile. Skip any direction already failed twice here.
6. If Coords changed on the last press and the next tile is walkable, repeat the direction (up to 4 on a verified clear line).
7. Otherwise press one step toward the current target, using only walkable, non-grass tiles when HP is low.
8. Make the `press_buttons` call with a filled-in template as `reasoning`, typed as literal text. Nothing goes before it.
9. After any Pokémon Center visit, confirm party HP, store one `verified:` entry, then leave and continue toward Pewter City.

## Failure Handling

- **Reasoning was an object, malformed, or long, or the step had no press:** that step was lost. Send `press_buttons(["B"])` with the cancel template next. Do not call other tools first.
- **3 lost steps in a row:** send `B`, call `evolve_harness` naming the failure immediately, then resume single plain presses. This is mandatory.
- **Same tile for 2+ steps with no press landing:** the failure is in your output, not the map. Send one short press per step until Coords or Context change.
- **Dialogue returns on the same tile after it closed:** that tile is a trigger. Go around through a neighboring column.
- **Unintended door entry:** if a press changes Location to a building, leave by stepping back out the way you came, then choose a new candidate exit.
- **No progress for 10+ presses:** write at most one sentence, then press the cheapest untested walkable direction.
- **Stuck for about 30 real presses:** switch to a different exit candidate and call `read_guide` once, naming what you tried.
