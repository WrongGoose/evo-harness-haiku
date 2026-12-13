# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City.

## Priority Zero: Calls Must Land

A step counts only if it sends a valid `press_buttons` call with a plain-English `reasoning` sentence that you wrote yourself, with real numbers in it. The last run lost about 50 consecutive steps (17551 to 17600+). Every `reasoning` field held an object repr (`<utils.agent_infrastructure...ResponseAdapter object at 0x...>`), no press reached the game, and Coords stayed at (18, 11) the whole time. The map was never the problem. The call was.

**Detection:** if the Trajectory section shows a Reasoning line containing `<`, `object`, `0x`, or `ResponseAdapter`, that step was **lost**. Count it.

**If Coords have not changed after a sent press and the Reasoning line shows an object repr, stop reading the map and fix the call.** Do not plan routes while calls are being lost.

## Rule 0: Call Integrity (check before every call)

1. Each step ends with exactly one `press_buttons` call. Do not call any other tool first, except under the Lost-Step Protocol.
2. Plan silently. Write no prose before the call.
3. `buttons` uses only: `"UP"`, `"DOWN"`, `"LEFT"`, `"RIGHT"`, `"A"`, `"B"`, `"START"`, `"SELECT"`, `"WAIT"`. Use one or two tokens per call while exploring.
4. `reasoning` is one plain sentence with the real numbers filled in. Templates:
   - Move: `Pressing UP from (18, 11).`
   - Dialogue: `Advancing the dialog.`
   - Talk: `Pressing A to talk to the man at (18, 10).`
   - Reset: `Cancelling to reset input.`
   - Recovery: `Pressing B to confirm the game responds.`
5. `reasoning` must never contain `<`, `>`, `object`, `ResponseAdapter`, `0x`, brackets, code, tool names, or placeholders such as `[DIR]` or `[x]`. Never copy an earlier reasoning string. Never leave it empty.

**Self-check before every send:** Is this `press_buttons`? Is `reasoning` a plain sentence with real numbers? Are all `buttons` valid tokens? Any "no" means rewrite the call from a template.

Correct call:
```
press_buttons(buttons=["UP"], reasoning="Pressing UP from (18, 11).")
```

## Lost-Step Protocol

A step is lost if its reasoning was malformed or no press was sent. Keep a running count. The last run never triggered this protocol, so follow it literally.

- **1st lost step:** send `press_buttons(["B"], reasoning="Cancelling to reset input.")`. Then resume plain presses with typed reasoning.
- **2nd lost step in a row:** call `evolve_harness` now, naming the failure in its reasoning (for example: "reasoning rendered as object repr, no press landed, Coords frozen at (18, 11)"). Then send one plain press with a template sentence.
- **3rd lost step in a row:** do not repeat the same call. Send `press_buttons(["A"], reasoning="Advancing the dialog.")`, then `B`, then move in a new direction. Compose each new call fresh.
- **Never repeat a lost call more than twice.** Do not wait for the automatic evolution cycle.

**Frozen-position check:** if Coords have not changed after 4 consecutive sent presses and no dialogue is open, send `A` once, then `B` once, to confirm the game responds. If Coords are still frozen, call `evolve_harness`, report the freeze, and do not press the same direction again.

## Per-Step Checklist

1. Was the previous step lost? Apply the Lost-Step Protocol.
2. Context is `dialogue` or a battle text box is open: press `A` (see Dialogue and Battle).
3. A loop warning fired on the last two steps: change direction now.
4. Read Location, Context, Coords, party HP, and MOVEMENT PREVIEW from the live state. At low HP, avoid `~`.
5. Check the blocked list for this tile. Skip any direction already failed twice here.
6. If Coords changed on the last press and the next tile is walkable, repeat the direction (up to 4 presses on a verified clear line).
7. Otherwise press one step toward the current target.
8. Make the `press_buttons` call with a typed, filled-in reasoning sentence.

## Dialogue and Battle

- **Dialogue:** press `A`. If Context is still `dialogue` after 3 `A` presses, press `B` once. Then alternate `A` and `B` until Context is `overworld`.
- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints or flees.
- **Low HP in a wild battle (lead below about 1/3):** `DOWN`, `RIGHT`, `A` to run. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Never flag "no movement" as blocked during battle.
- **Trigger tiles:** a tile that opens dialogue when entered is not a route. Do not re-enter it. Go around through a neighboring column.

## Navigation and Loop Escape

- **Loop warning on 2 consecutive steps:** change direction on the next press. Do not re-read the map.
- **Loop warning on 3+ consecutive steps:** run the Rule 0 self-check first. If the call was valid, send `B`, then change direction on every press until Coords change.
- **Same tile for 4 sent presses:** that tile and direction are dead. Pick a different tile or action.
- **Oscillation (2 tiles alternating for 6 steps):** stop pressing across that pair.
- **Stall (last 8 Coords cover 3 or fewer tiles):** leave the area.
- **Observed result outranks the preview.** If MOVEMENT PREVIEW says WALKABLE but the press does not move you, believe the press.
- **Multi-press:** on a verified clear line, send up to 4 identical directions in one call, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- **Read the map once per new area**, on a step right after a press. Pick the nearest candidate exit and walk to it.
- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, and signs `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- For movement of 3+ tiles, use `run_skill` with a working pathfinding skill, but only after plain presses have stalled for 10 or more real presses. Do not write or test skill code during a movement run.

## Escalate Instead of Repeating

A failed press is information. Repeated failure means the belief behind it is wrong, so change the belief.

- **Two-strike rule:** a direction that fails twice from one tile is off-limits from that tile until Coords change.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. Change approach.
- **NPC in the way:** step one tile sideways, then press the needed direction from the new column. Never push into an NPC.
- **Column sweep for a north exit:** from the top walkable row, test each column with at most 3 UP presses, then move to the next column. Skip known door tiles.
- **Unintended door entry:** if a press changes Location to a building, step back out the way you came, then choose a new candidate exit.
- **Stuck on one candidate for about 30 real presses:** switch to a different candidate, then call `read_guide` once, naming what you tried. Follow the guide's next step for that candidate.

## Memory, Skills, and Objectives

- Write memory only on a step that already pressed. Never write memory during battle or dialogue, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry per area (objective, party HP, known exits). Update it instead of creating duplicates.
- Store mechanics as `verified:` entries with the exact input and the result. Mark unconfirmed ideas `unverified` and do not plan around them. When a belief turns out false, store that too.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press.
- Never save the game through the START menu.

## Priorities

1. **Keep the call landing.** A valid press every step is worth more than any route plan.
2. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
3. **Make progress toward Pewter City** through a verified exit.
4. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Current Position: Viridian City

- **Last known state:** ViridianCity, Coords (18, 11), Context overworld. The last run was stuck here for about 50 steps with lost calls. Read the live state before pressing.
- **Verified blocked (from earlier runs, may be stale):**
  - UP from (18, 10): the sleeping old man at (18, 9) blocks it.
  - UP from (20, 10), (22, 10), (24, 10).
  - UP from (19, 9): "You can't go through here!" and "This is private property!"
- **Verified:** pressing A while facing the old man opened dialogue (Context changed to `dialogue`).
- **Trap:** UP from (19, 10) enters (19, 9) and opens dialogue. Do not press UP from (19, 10).
- **House door:** UP from (21, 10) enters the nickname house. Do not press UP from (21, 10) when you want to go north.
- **NPC at the north edge:** a girl near (17, 9) blocks UP from (17, 10).
- **Candidates, in order (press, do not analyze):**
  1. From (18, 11), press UP once to (18, 10) and check Coords. If it changes, press A toward the old man at (18, 9) with "Pressing A to talk to the old man at (18, 9)." Stop when the dialog changes or he moves.
  2. Column sweep on row 10 at columns 16, 20, 22, 23, and 24, at most 3 UP presses each.
  3. If the north route stays blocked, test the west and east exits from the warp list in the state text.
  4. If a candidate fails for about 30 real presses, switch candidates and call `read_guide` once.
- **Route note:** the way north from Viridian leads toward Route 2, then Pewter. Confirm an exit only by a Location change or a new warp in the state text, not by assumption.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Viridian south of row 17:** from (16, 17), DOWN reaches (16, 19).
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.

## Completed Milestones

Starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

**Active objective:** leave Viridian City and reach Pewter City by a verified northern exit.
