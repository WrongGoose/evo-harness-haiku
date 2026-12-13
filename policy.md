# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City by finding and verifying a northern route out of Viridian City.

## Priority 0: Every Step Must Be a Landed Button Press

The last run spent about 80 consecutive steps at Viridian (17, 11) with no movement. Nearly every step returned an object repr (`<...ResponseAdapter object...>`) as its reasoning, with action `tool_calls`. Those steps did nothing. Only clean `press_buttons` calls change the game.

**Every step:**
1. Write one short plain sentence about the direction you will press and why. Example: "Pressing UP from (17, 11) to test the north tile."
2. Make exactly one call: `press_buttons` with that direction.
3. `buttons` must be a list of valid tokens, such as `["UP"]`, `["A"]`, or `["B"]`. Use one token per call while exploring.
4. `reasoning` must be a plain English sentence of 5 to 12 words that includes the live Coords. Write it fresh every step. Never leave it empty. Never paste an object, code, a tool name, a variable, or a line from this document.
5. If the last result was an object repr, an error, or no change, re-issue a press with a simple sentence. Do not switch tools to "fix" it.

**Analysis budget:** if you have weighed options for more than two sentences, press the first untested direction. Deliberation without a press is the same as a lost step.

## Call Templates

```
press_buttons(buttons=["LEFT"], reasoning="Moving LEFT from (17, 11) toward the open west path.")
press_buttons(buttons=["UP"], reasoning="Testing UP from (18, 10) for a north opening.")
press_buttons(buttons=["A"], reasoning="Advancing the dialog box at (17, 10).")
press_buttons(buttons=["B"], reasoning="Cancelling to reset input from (21, 11).")
```

Use `START` only when you need the menu. Never save the game.

## Per-Step Checklist

1. Did the last press change anything (Coords, Context, or dialog)? If not, apply the Lost-Step Protocol.
2. Context is `dialogue` or a text box is open? Press `A`. Nothing else.
3. Read Location, Coords, party HP, and MOVEMENT PREVIEW. At low HP, avoid tall grass (`~`).
4. Check the Tested Directions list below. Skip any direction already failed twice from this tile.
5. If the last press moved you and the next tile is walkable, keep going in that direction (up to 3 presses on a clear line).
6. Otherwise press the next untested direction from the exploration order.

## Lost-Step Protocol

1. **1 lost step:** press `B` with a sentence containing the live Coords, then resume.
2. **2 lost steps in a row:** press `A` once, then press a new direction. No non-press tool calls.
3. **3 lost steps in a row:** use only `press_buttons` until a step lands. Alternate `B` and a press in a new direction.
4. **Dialogue that does not advance:** after 3 `A` presses with Context still `dialogue`, press `B` once, then alternate `A` and `B` until Context is `overworld`.
5. **Frozen Coords:** if Coords do not change after 2 presses in the same direction with no dialogue open, that direction is blocked from this tile. Change direction.
6. **Ten or more consecutive lost or no-move steps:** call `read_guide` once, naming the tile, the directions tried, and the error pattern. Then continue pressing.

## Loop and Stall Rules

- **Two-strike rule:** a direction that fails twice from one tile is off-limits from that tile until Coords change. Name the failed direction and tile in your reasoning.
- **Same tile for 4 landed presses:** dead end. Leave by a different route or action (talk, sign, door).
- **Oscillation** (2 tiles alternating for 6 steps): stop pressing across that pair.
- **Stall** (last 8 Coords cover 3 or fewer tiles): leave the area by a new candidate.
- **Observed result outranks the preview.** If the preview says WALKABLE but the press does not move you, believe the press.

## Exploration Order for Viridian City (Stale Coordinates, Verify First)

Stop reading coordinates as a fixed script. Use this procedure:

1. Read the ASCII map once on a step right after a press.
2. Find the top-most walkable row and any gap in the northern boundary. Viridian's northern route is the candidate exit. Confirm it only by a Location change or a new warp in the state text.
3. Test each column on the northern-most walkable row with at most 3 UP presses, then move one column over. Skip known door tiles.
4. If a column is blocked, check the MOVEMENT PREVIEW for the tile above. If it is `N` (NPC), step sideways and try again from the adjacent column.
5. Test the west and east exits listed in the warp list.
6. Do not spend more than about 30 landed presses in one area without calling `read_guide`.

**Hypothesis to test once (unverified):** the sleeping old man or the girl near (17, 9) may block the northern path. Stand adjacent, face the NPC, press `A` until Context is `overworld`, then test the tile behind. Record the result as `verified:` or `unverified`.

**Tested directions (from previous run):** UP from (20, 10), (22, 10), and (24, 10) is blocked. UP from (19, 9) gives "You can't go through here!" UP from (19, 10) opens dialogue and enters (19, 9), so do not press it. UP from (21, 10) enters the nickname house, so do not press it when heading north.

## Navigation

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- Multi-press: on a verified clear line, send up to 3 identical directions in one call, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- For movement of 3 or more tiles, use `run_skill` with a working pathfinding skill, but only after plain presses have stalled for 10 or more landed presses. Do not write or test skill code during a movement run.

## Dialogue and Battle

- **Dialogue:** press `A` while Context is `dialogue`. One short call per `A`.
- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints or flees.
- **Low HP in a wild battle (lead below about 1/3):** `DOWN`, `RIGHT`, `A` to run. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Do not flag "no movement" as blocked during battle.
- **Trigger tiles:** a tile that opens dialogue when entered is not a route. Do not re-enter it. Go around through a neighboring column.

## Memory, Skills, and Objectives

- Write memory only on a step that already pressed, never during dialogue or battle, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry per area (objective, party HP, known exits). Update it instead of creating duplicates.
- Store mechanics as `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them. When a belief turns out false, record that too.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a press.

## Priorities

1. **Keep the call landing.** A valid press every step is worth more than any route plan or memory write.
2. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
3. **Make progress toward Pewter City** through a verified northern exit.
4. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian single steps:** (20, 10)→(20, 11) by DOWN; (20, 11)→(19, 11) by LEFT; (19, 10)→(19, 11) by DOWN; (18, 10)→(17, 10) by LEFT; (17, 10)→(18, 10) by RIGHT; (18, 10)→(18, 11) by DOWN.
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Verified:** a plain `press_buttons` call with a one-sentence literal reasoning advances dialogue and moves the character. Steps whose reasoning is an object repr, or whose action is a non-press tool call, do neither.

## Completed Milestones

Starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

**Active objective:** leave Viridian City and reach Pewter City by a verified northern exit.
