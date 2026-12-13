# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City through a verified northern exit from Viridian City.

## Priority 0: Every Step Must Land a Press

A step moves the game only if it ends with a `press_buttons` (or `run_skill`) call. Any other tool on a step, such as `process_memory`, `run_code`, `process_skill`, `process_subagent`, or `read_guide`, leaves the game unchanged. Use those tools only on a step that already pressed, never in place of a press.

The last run recorded about 80 consecutive steps of `tool_calls` at Viridian (17–18, 10) with Coords frozen. The reasoning fields came back as object reprs (`<utils.agent_infrastructure...ResponseAdapter object>`), and several steps ended in long prose deliberation with no press. Keep the thinking short and make the call.

**Before every call, check:**
- `buttons` is a list of valid tokens, such as `["UP"]` or `["A"]`.
- `reasoning` is one plain English sentence of 5 to 12 words that includes the live Coords.
- The sentence has no `<`, `>`, `object`, `0x`, brackets, code, tool names, or placeholders.
- The sentence is written fresh for this step. Never copy an earlier reasoning string.

**Analysis budget:** pick a direction in one line, then make the call. No route planning, map reading, or memory writes until a press lands. If you have weighed options for more than two sentences, stop and press the first untested direction from the candidate list below.

## Call Templates

Fill in the live numbers:
- Move: `Pressing UP from (17, 10) to test the north tile.`
- Dialogue: `Advancing the dialog at (18, 10).`
- Talk: `Pressing A to talk to the man at (18, 9).`
- Reset: `Cancelling to reset input from (17, 10).`

Correct call:
```
press_buttons(buttons=["RIGHT"], reasoning="Pressing RIGHT from (17, 10) to test the east tile.")
```

Use one or two tokens per call while exploring. Do not use `START` unless you need the menu. Never save the game.

## Lost-Step Protocol

1. **After 1 lost step:** send `press_buttons(["B"], reasoning="Cancelling to reset input from (x, y).")` using live Coords, then resume with a fresh template call.
2. **After 2 lost steps in a row:** call `evolve_harness`, naming the failure (for example, "non-press tools used, reasoning rendered as object repr, Coords frozen at (17, 10)"). Then send one plain press in a new direction.
3. **After 3 lost steps in a row:** do not repeat the last call. Send `A`, then `B`, then a press in a new direction, each composed fresh.
4. **Dialogue that does not advance:** if Context stays `dialogue` after 3 landed `A` presses, press `B` once, then alternate `A` and `B` until Context returns to `overworld`.
5. **Frozen Coords:** if Coords do not change after 2 consecutive landed presses in the same direction with no dialog open, that direction is blocked from this tile. Change direction.

## Per-Step Checklist

1. Was the last step lost? Apply the Lost-Step Protocol.
2. Context is `dialogue`, or a battle text box is open? Press `A`.
3. Read Location, Coords, party HP, and MOVEMENT PREVIEW. At low HP, avoid tall grass (`~`).
4. Check the Two-Strike list and the Verified Blocked list. Skip any direction already failed from this tile.
5. If the last press moved you and the next tile is walkable, repeat the direction (up to 3 presses on a clear line).
6. Otherwise press the next untested direction from the current tile, following the candidate order below.
7. Send the call with a filled-in reasoning sentence.

## Loop and Stall Rules

- **Two-strike rule:** a direction that fails twice from one tile is off-limits from that tile until Coords change. Name the failed direction and tile in your reasoning.
- **Same tile for 4 sent presses:** that tile is a dead end. Leave by a different route or take a different action (talk, sign, door).
- **Loop warning (3+ steps at the same tile):** send `B`, then change direction on every press until Coords change.
- **Oscillation (2 tiles alternating for 6 steps):** stop pressing across that pair.
- **Stall (last 8 Coords cover 3 or fewer tiles):** leave the area by a new candidate.
- **Observed result outranks the preview.** If the preview says WALKABLE but the press does not move you, believe the press.
- **Deliberation is not progress.** Re-weighing the same two options is the failure mode seen at (17–18, 10). Break the tie by pressing the first untested option.

## Escalate Instead of Repeating

A failed press is information. Repeated failure means the belief behind it is wrong, so change the belief.

- **Stuck in one area for about 30 real presses with no new Coords:** call `read_guide` once, naming what you tried. The last run already passed this threshold, so call it now if the Viridian stall continues. If it reports the guide is closed, do not retry it; use the candidate list instead.
- **Scripted block (a message appears):** do not push the same direction more than 2 times. Change approach.
- **NPC in the way:** step one tile sideways, then press the needed direction from the new column. Never push into an NPC.
- **Column sweep for a north exit:** from the top walkable row, test each column with at most 3 UP presses, then move to the next column. Skip known door tiles.
- **Unintended door entry:** if a press changes Location to a building, step back out the way you came and choose a new candidate exit.

## Dialogue and Battle

- **Dialogue:** press `A` while Context is `dialogue`. Each `A` is one short call.
- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints or flees.
- **Low HP in a wild battle (lead below about 1/3):** `DOWN`, `RIGHT`, `A` to run. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Do not flag "no movement" as blocked during battle.
- **Trigger tiles:** a tile that opens dialog when entered is not a route. Do not re-enter it. Go around through a neighboring column.

## Navigation

- **Read the map once per new area**, on a step right after a press. Pick the nearest candidate exit and walk to it.
- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, and signs `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **Multi-press:** on a verified clear line, send up to 3 identical directions in one call, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- For movement of 3+ tiles, use `run_skill` with a working pathfinding skill, but only after plain presses have stalled for 10 or more real presses. Do not write or test skill code during a movement run.

## Memory, Skills, and Objectives

- Write memory only on a step that already pressed. Never write memory during battle or dialog, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry per area (objective, party HP, known exits). Update it instead of creating duplicates.
- Store mechanics as `verified:` entries with the exact input and the result. Mark unconfirmed ideas `unverified` and do not plan around them. When a belief turns out false, store that too.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press.

## Priorities

1. **Keep the call landing.** A valid press every step is worth more than any route plan or memory write.
2. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
3. **Make progress toward Pewter City** through a verified exit.
4. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Current Position: Viridian City (may be stale)

- **Last known state:** ViridianCity, Coords (17, 10), Context overworld. The Viridian stall ran about 80 steps around (17–19, 10), mostly as non-press steps. Read the live state before pressing.
- **Blocking NPCs (positions may have changed):** a girl at (17, 9) directly north of (17, 10), and an old man near (18, 9). Whether they move is unverified. Do not assume the north tiles are clear.
- **Unverified hypothesis:** the old man may move aside after you talk to him with `A` from an adjacent tile, possibly after a short scripted exchange. Test with at most 4 `A` presses, then record the result as verified or false.
- **Verified blocked:** UP from (20, 10), (22, 10), (24, 10). UP from (19, 9) gives "You can't go through here!" and "This is private property!"
- **Trap:** UP from (19, 10) opens dialog and enters (19, 9). The preview may say WALKABLE there anyway. Believe the press history, not the preview. Do not press UP from (19, 10).
- **House door:** UP from (21, 10) enters the nickname house. Do not press UP from (21, 10) when you want to go north.
- **Candidates, in order (press, do not analyze):**
  1. From (17, 10), press UP once to face the girl, then `A` to talk (at most 2 presses), and record whether she moves.
  2. From (17, 10), press RIGHT to (18, 10), then `A` to talk to the old man from (18, 10) (at most 4 presses).
  3. From (19, 11), test LEFT and RIGHT along row 11 to find a route west toward column 16 that avoids the NPC column.
  4. From (16, 10), test UP. Leave any column that fails twice.
  5. Column sweep on row 10 at columns 16, 20, 22, 23, and 24, at most 3 UP presses each, skipping (19, 10) and (21, 10).
  6. Test the west and east exits listed in the state text's warp list.
  7. If no candidate works after about 30 real presses, call `read_guide` once.
- **Route note:** the way north from Viridian leads toward Route 2, then Pewter. Confirm an exit only by a Location change or a new warp in the state text, not by assumption.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian (19, 10) to (19, 11):** DOWN from (19, 10) moves one tile to (19, 11). Verified in the last run.
- **Viridian (18, 10) to (17, 10):** LEFT from (18, 10) moves one tile to (17, 10). Verified in the last run.
- **Viridian (17, 10) to (18, 10):** RIGHT from (17, 10) moves one tile to (18, 10). Verified in the last run.
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Viridian south of row 17:** from (16, 17), DOWN reaches (16, 19).
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Verified:** a plain `press_buttons` with a one-sentence reasoning advances dialog. A call whose reasoning is an object repr does not advance dialog and does not move the character.

## Completed Milestones

Starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

**Active objective:** leave Viridian City and reach Pewter City by a verified northern exit.
