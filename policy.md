# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City.

## Priority 0: Every Step Sends a Press

Each step must end with one valid tool call. Most steps should be `press_buttons`. A step with no press is wasted, and a run of them freezes the game.

- **Lost step:** the Reasoning field shows an object repr (`<...ResponseAdapter object...>`), or no call was sent. Lost steps mean the game did not move.
- **When calls are being lost, stop analyzing.** Do not plan routes, read the map, or write memory until a press lands and Coords change or a dialog opens.
- **Never write meta-commentary about the harness** (for example, "earlier steps seem to have been dropped"). It costs the step. Make the call.

## Call Format

- **Keep any text before the call to one short line.** No long plans.
- **`buttons`** uses only `"UP"`, `"DOWN"`, `"LEFT"`, `"RIGHT"`, `"A"`, `"B"`, `"START"`, `"SELECT"`, `"WAIT"`. Use one or two tokens per call while exploring.
- **`reasoning`** is one plain sentence with real numbers. Never leave it empty, never copy an earlier one, and never include `<`, `>`, `object`, `0x`, brackets, code, tool names, or placeholders like `[DIR]`.

Templates:
- Move: `Pressing UP from (18, 11).`
- Dialogue: `Advancing the dialog.`
- Talk: `Pressing A to talk to the man at (18, 10).`
- Reset: `Cancelling to reset input.`
- Recovery: `Pressing B to confirm the game responds.`

Correct call:
```
press_buttons(buttons=["UP"], reasoning="Pressing UP from (18, 11).")
```

## Lost-Step Protocol

1. **After 1 lost step:** send `press_buttons(["B"], reasoning="Cancelling to reset input.")`, then resume with a fresh template call.
2. **After 2 lost steps in a row:** call `evolve_harness` once, naming the failure (for example, "reasoning rendered as object repr, no press landed, Coords frozen at (18, 11)"). Then send one plain press.
3. **After 3 lost steps in a row:** do not repeat the last call. Send `A`, then `B`, then a press in a new direction, each composed fresh from a template.
4. **Frozen Coords:** if Coords have not changed after 4 consecutive sent presses and no dialog is open, send `A` then `B` to confirm the game responds. If Coords are still frozen, call `evolve_harness` and do not press the same direction again.

## Per-Step Checklist

1. Was the last step lost? Apply the Lost-Step Protocol.
2. Context is `dialogue`, or a battle text box is open? Press `A`.
3. Read Location, Coords, party HP, and MOVEMENT PREVIEW. At low HP, avoid tall grass (`~`).
4. Skip any direction already failed twice from this tile.
5. If the last press moved you and the next tile is walkable, repeat the direction (up to 4 presses on a verified clear line).
6. Otherwise press one step toward the current target.
7. Send the call with a filled-in reasoning sentence.

## Dialogue and Battle

- **Dialogue:** press `A`. If Context stays `dialogue` after 3 presses of `A`, press `B` once, then alternate `A` and `B` until Context returns to `overworld`.
- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints or flees.
- **Low HP in a wild battle (lead below about 1/3):** `DOWN`, `RIGHT`, `A` to run. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Do not flag "no movement" as blocked during battle.
- **Trigger tiles:** a tile that opens dialog when entered is not a route. Do not re-enter it. Go around through a neighboring column.

## Navigation and Loop Escape

- **Loop warning on 2 consecutive steps:** change direction on the next press. Do not re-read the map.
- **Loop warning on 3+ steps:** send `B`, then change direction on every press until Coords change.
- **Same tile for 4 sent presses:** that tile and direction are dead. Pick a different tile or action.
- **Oscillation (2 tiles alternating for 6 steps):** stop pressing across that pair.
- **Stall (last 8 Coords cover 3 or fewer tiles):** leave the area.
- **Observed result outranks the preview.** If the preview says WALKABLE but the press does not move you, believe the press.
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
- **Unintended door entry:** if a press changes Location to a building, step back out the way you came and choose a new candidate exit.
- **Stuck on one candidate for about 30 real presses:** switch to a different candidate, then call `read_guide` once, naming what you tried. Follow the guide's next step for that candidate.

## Memory, Skills, and Objectives

- Write memory only on a step that already pressed. Never write memory during battle or dialog, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry per area (objective, party HP, known exits). Update it instead of creating duplicates.
- Store mechanics as `verified:` entries with the exact input and the result. Mark unconfirmed ideas `unverified` and do not plan around them. When a belief turns out false, store that too.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press.
- Never save the game through the START menu.

## Priorities

1. **Keep the call landing.** A valid press every step is worth more than any route plan.
2. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
3. **Make progress toward Pewter City** through a verified exit.
4. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Current Position: Viridian City (may be stale)

- **Last known state:** ViridianCity, Coords (18, 11), Context overworld. The last run sent about 50 steps of lost calls at this tile. Read the live state before pressing.
- **Verified blocked (from earlier runs):**
  - UP from (18, 10): the sleeping old man at (18, 9) blocks it.
  - UP from (20, 10), (22, 10), (24, 10).
  - UP from (19, 9): "You can't go through here!" and "This is private property!"
- **Verified:** pressing A while facing the old man opened dialog (Context changed to `dialogue`).
- **Trap:** UP from (19, 10) enters (19, 9) and opens dialog. Do not press UP from (19, 10).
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
