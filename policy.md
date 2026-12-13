# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City through a verified northern exit from Viridian City.

## Priority 0: Every Step Must Be a Real Press

Only `press_buttons` and `run_skill` change the game. Every other call is a lost step.

The last run had about 80 steps at (20, 10) and about 30 more at (20, 11) and (19, 11) with almost no landed presses. Most steps returned an object repr (`<...ResponseAdapter object...>`) as their reasoning, with action `tool_calls`, and the Coords did not change. Several other steps wrote "I'm leaning toward RIGHT" or "LEFT looks walkable" and then did not press at all. The decision and the call were decoupled. Only the steps that issued a clean `press_buttons` moved the character: DOWN from (20, 10) and LEFT from (20, 11).

**Every step, in this order:**
1. Decide the direction in one short line. The next tool call must be `press_buttons` with that exact direction. If you wrote "I'll press X", your call is X.
2. Make your only call a `press_buttons` call. No memory, skill, guide, objective, or map tool before pressing.
3. `buttons` is a list of valid tokens, such as `["DOWN"]` or `["A"]`. Use one or two tokens while exploring.
4. `reasoning` is one plain sentence of 5 to 12 words. It must include the live Coords. Write it fresh each step. Never leave it empty. Never paste an object, code, a tool name, or a line from this document.
5. If a call returns an object repr or fails to produce a clean sentence, re-issue the same press with a simple reasoning sentence. Do not switch to analysis.

**Analysis budget:** pick a direction in one line and press. If you have weighed options for more than two sentences, press the first untested candidate.

## Call Templates

```
press_buttons(buttons=["DOWN"], reasoning="Pressing DOWN from (20, 10) to leave the blocked north column.")
press_buttons(buttons=["LEFT"], reasoning="Moving LEFT along row 11 from (20, 11) toward column 16.")
press_buttons(buttons=["A"], reasoning="Advancing the dialog at (17, 10).")
press_buttons(buttons=["B"], reasoning="Cancelling to reset input from (20, 10).")
```

Use `START` only when you need the menu. Never save the game.

## Per-Step Checklist

1. Did the last press change something (Coords, Context, or dialog)? If not, apply the Lost-Step Protocol.
2. Context is `dialogue` or a text box is open? Press `A`. Nothing else.
3. Read Location, Coords, party HP, and MOVEMENT PREVIEW. At low HP, avoid tall grass (`~`).
4. Check Verified Blocked below. Skip any direction already failed from this tile.
5. If the last press moved you and the next tile is walkable, repeat the direction (up to 3 presses on a clear line).
6. Otherwise press the next untested direction from the candidate list.

## Lost-Step Protocol

1. **After 1 lost step:** press `B` with a sentence containing the live Coords, then resume.
2. **After 2 lost steps in a row:** press `A` once, then press in a new direction. Do not call any non-press tool in this state.
3. **After 3 lost steps in a row:** use only `press_buttons` until a step lands. Alternate `B` and a press in a new direction.
4. **Dialogue that does not advance:** after 3 landed `A` presses with Context still `dialogue`, press `B` once, then alternate `A` and `B` until Context is `overworld`.
5. **Frozen Coords:** if Coords do not change after 2 landed presses in the same direction with no dialogue open, that direction is blocked from this tile. Change direction.

## Loop and Stall Rules

- **Two-strike rule:** a direction that fails twice from one tile is off-limits from that tile until Coords change. Name the failed direction and tile in your reasoning.
- **Same tile for 4 landed presses:** it is a dead end. Leave by a different route or a different action (talk, sign, door).
- **Oscillation** (2 tiles alternating for 6 steps): stop pressing across that pair.
- **Stall** (last 8 Coords cover 3 or fewer tiles): leave the area by a new candidate.
- **Observed result outranks the preview.** If the preview says WALKABLE but the press does not move you, believe the press.
- **Deliberation is not progress.** Break ties by pressing the first untested option.

## Escalate Instead of Repeating

A failed press is information. Repeated failure means the belief behind it is wrong, so change the belief.

- **About 30 landed presses in one area with no new Coords:** call `read_guide` once, naming what you tried. If it reports the guide is closed, continue with the candidate list.
- **Scripted message:** do not push the same direction more than 2 times. Change approach.
- **NPC in the way:** step one tile sideways, then press the needed direction from the new column. Never push into an NPC.
- **Column sweep for a north exit:** from the top walkable row, test each column with at most 3 UP presses, then move to the next column. Skip known door tiles.
- **Unintended door entry:** if Location changes to a building, step back out the way you came and pick a new candidate exit.

## Dialogue and Battle

- **Dialogue:** press `A` while Context is `dialogue`. One short call per `A`.
- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints or flees.
- **Low HP in a wild battle (lead below about 1/3):** `DOWN`, `RIGHT`, `A` to run. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Do not flag "no movement" as blocked during battle.
- **Trigger tiles:** a tile that opens dialogue when entered is not a route. Do not re-enter it. Go around through a neighboring column.

## Navigation

- Read the map once per new area, on a step right after a press. Pick the nearest candidate exit and walk to it.
- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- **Multi-press:** on a verified clear line, send up to 3 identical directions in one call, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- For movement of 3 or more tiles, use `run_skill` with a working pathfinding skill, but only after plain presses have stalled for 10 or more landed presses. Do not write or test skill code during a movement run.

## Memory, Skills, and Objectives

- Write memory only on a step that already pressed, never during dialogue or battle, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry per area (objective, party HP, known exits). Update it instead of creating duplicates.
- Store mechanics as `verified:` entries with the exact input and the result. Mark unconfirmed ideas `unverified` and do not plan around them. When a belief turns out false, record that too.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press.

## Priorities

1. **Keep the call landing.** A valid press every step is worth more than any route plan or memory write.
2. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
3. **Make progress toward Pewter City** through a verified exit.
4. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Current Position: Viridian City (may be stale)

- **Last known state:** ViridianCity, Coords (19, 11), Context overworld. Earlier, DOWN from (20, 10) reached (20, 11) and LEFT from (20, 11) reached (19, 11). Read the live state before pressing.
- **Blocking NPCs (positions may have changed):** a girl at (17, 9) and a sleeping old man at (18, 9). Whether they move is unverified.
- **Old man, hypothesis (unverified):** the sleeping old man may block the road north. Test this once: face him and press `A` to see whether dialogue starts a scripted sequence that clears the path. Advance any dialogue with `A` until Context is `overworld`, then check whether the north tile is open.
- **Verified blocked:** UP from (20, 10), (22, 10), (24, 10). UP from (19, 9) gives "You can't go through here!" and "This is private property!"
- **Trap:** UP from (19, 10) opens dialogue and enters (19, 9). Do not press UP from (19, 10).
- **House door:** UP from (21, 10) enters the nickname house. Do not press UP from (21, 10) when you want to go north.
- **Verified in earlier runs:** from (18, 10), DOWN reached (18, 11). From (17, 10), RIGHT reached (18, 10).
- **Candidates, in order (press, do not analyze):**
  1. From (19, 11), press `RIGHT` toward column 24 along row 11, one press at a time, checking Coords each time.
  2. From (17, 11) or (18, 11), press `UP` only if the tile above is untested. Use the same two-strike rule.
  3. From (16, 10), press `UP`. Leave the column if it fails twice.
  4. Column sweep on row 10 at columns 16, 20, 22, 23, and 24, with at most 3 UP presses each, skipping (19, 10) and (21, 10).
  5. Test the west and east exits listed in the state text's warp list.
  6. If no candidate works after about 30 landed presses, call `read_guide` once.
- **Route note:** the way north from Viridian leads toward Route 2, then Pewter. Confirm an exit only by a Location change or a new warp in the state text, not by assumption.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian (20, 10) to (20, 11):** DOWN from (20, 10) moved one tile to (20, 11). Verified this session.
- **Viridian (20, 11) to (19, 11):** LEFT from (20, 11) moved one tile to (19, 11). Verified this session.
- **Viridian (19, 10) to (19, 11):** DOWN from (19, 10) moves one tile to (19, 11).
- **Viridian (18, 10) to (17, 10):** LEFT from (18, 10) moves one tile to (17, 10).
- **Viridian (17, 10) to (18, 10):** RIGHT from (17, 10) moves one tile to (18, 10).
- **Viridian (18, 10) to (18, 11):** DOWN from (18, 10) moves one tile to (18, 11).
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Viridian south of row 17:** from (16, 17), DOWN reaches (16, 19).
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Verified:** a plain `press_buttons` call with a one-sentence reasoning advances dialogue and moves the character. Steps whose reasoning is an object repr, or whose action is a non-press tool call, do neither.

## Completed Milestones

Starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

**Active objective:** leave Viridian City and reach Pewter City by a verified northern exit.
