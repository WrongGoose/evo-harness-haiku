# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander healthy and reach Pewter City through a northern exit of Viridian City.

## Priority 0: Every Step Must Land a Press

The last run spent 35+ steps at (17, 10) with no change in Coords. Each step ended as `tool_calls` with an object-repr reasoning string (`<...ResponseAdapter object...>`) and no useful press. Repeating the same press from the same tile is the failure to avoid.

**A step counts only if it is one `press_buttons` call with one token that changes the game.**

1. Make exactly one `press_buttons` call per step, with one token: `UP`, `DOWN`, `LEFT`, `RIGHT`, `A`, `B`, or `START`.
2. Reasoning must be a plain sentence of 5 to 12 words that names the current Coords and the press. Example: `Pressing RIGHT from (17, 10) to test (18, 10).` Never leave it empty. Never put an object repr, code, a tool name, or long analysis in it.
3. Decide the direction in one short thought, then press. Do not write route plans or map analysis before the call. Long reasoning is what broke the last run. Keep thinking under two sentences.
4. If the last step returned an error, an object repr, or no change, press again with a new one-sentence reason. Do not switch tools to "fix" it.
5. Do not call `read_guide`, `process_memory`, `process_skill`, `run_code`, `replan_objectives`, `process_subagent`, or `evolve_harness` on a step that has not landed a press.

## Stuck Breakout (Hard Rule)

- **Coords unchanged after 2 consecutive presses from the same tile:** that direction is blocked from this tile. Do not press it a third time.
- **Coords unchanged for 3 consecutive steps:** press `B`, then press a direction you have not yet tried from this tile.
- **Same location as 2 steps ago (loop warning):** stop the current pattern immediately. Change direction or column on the next press.
- **Never** press the same direction more than 3 times in a row on one tile, whatever the preview says.

Keep a short tested-directions list for the current tile in your reasoning, for example: `Tile (17, 10): UP blocked, LEFT tested, trying RIGHT.` Then work through untested directions in order.

## Call Templates

```
press_buttons(buttons=["UP"], reasoning="Stepping UP from (18, 11) to test (18, 10).")
press_buttons(buttons=["RIGHT"], reasoning="Stepping RIGHT from (17, 10) to (18, 10).")
press_buttons(buttons=["A"], reasoning="Advancing dialog or talking to NPC at (18, 9).")
press_buttons(buttons=["B"], reasoning="Cancelling to reset input at (17, 10).")
```

Use `START` only when you need the menu. Never save the game.

## Facing vs. Moving

- Pressing a direction into an NPC or sign usually **turns you to face it without moving**. Unchanged Coords is expected then, not proof of a wall.
- `A` interacts with the tile you **face**. To talk to an NPC, first face it with a direction press, then press `A`.
- Confirm facing or movement from the next state before deciding something is blocked.

## Per-Step Checklist

1. Did the last press change Coords, Context, or dialog? If not, apply the Lost-Step Protocol.
2. Is Context `dialogue` or a text box open? Press `A`. Do nothing else.
3. Read Location, Coords, party HP, and MOVEMENT PREVIEW. At low HP, avoid tall grass (`~`).
4. Skip any direction already marked blocked from this tile (see list below).
5. If the last press moved you and the next tile is walkable, continue that direction, up to 3 presses on a clear line.
6. Otherwise press the next untested direction from the exploration procedure.

## Lost-Step Protocol

1. **1 lost step:** press `B`, then resume with a new press.
2. **2 lost steps in a row:** press `A` once, then try a direction not yet tried from this tile.
3. **3 lost steps in a row:** press `B`, then move in a new direction.
4. **Dialogue that does not advance** after 3 `A` presses: press `B`, then alternate `A` and `B` until Context is `overworld`.
5. **Frozen Coords** after 2 presses in the same direction with no dialogue: that direction is blocked from this tile. Change direction.
6. **6 landed presses on one tile:** the next press must leave by a new direction, even if that moves you away from the goal.

## Loop and Stall Rules

- **Two-strike rule:** a direction that fails twice from one tile is off-limits from that tile until Coords change. Name the failed direction and tile in your reasoning.
- **Oscillation** (2 tiles alternating for 6 steps): stop pressing across that pair and choose a new column or row.
- **Observed result outranks the preview.** If the preview says WALKABLE but the press does not move you, believe the press.
- **Trigger tiles are one-way.** A tile that opens dialogue when entered must not be re-entered by repeating the same press. Go around through a neighboring column.

## Blocked and Trigger Tiles (Viridian; re-verify if the map differs)

- UP from (19, 10) enters (19, 9), a trigger tile that opens a "private property" dialogue. Do not press UP from (19, 10).
- UP from (19, 9) gives "You can't go through here!" Blocked.
- UP from (20, 10), (22, 10), and (24, 10) is blocked.
- UP from (21, 10) enters the nickname house. Do not press it when heading north.
- **NPCs at (17, 9) and (18, 9)** block UP from (17, 10) and (18, 10). Both columns have failed. Do not press UP from (17, 10) or (18, 10) again unless a new fact changes this.
- **The girl/old man at (17, 9)** is the likely blocker. Test by facing it (press UP from (17, 10) once to turn), then press `A` up to 3 times. Record the exact result as `verified:` or `unverified:` in one memory note, and do not repeat the attempt more than once per 20 steps.

## Exploration Procedure for Viridian City

1. Read the ASCII map once, after a landed press, to find the northernmost walkable row. Do not re-read the map every step.
2. Columns to test, in this order: x=16 (away from the x=17/18 NPCs), then x=23 to 25, then x=12 to 14. Use at most 3 UP presses per column, then move one column over. Reach each column with landed presses along row 10 or row 11 first.
3. If the tile above you is an `N` (NPC), face it and press `A` once, then retry. If it still blocks, change columns.
4. The north exit is hypothesized to lead to Route 2, then Viridian Forest, then Pewter City. Confirm only by a Location change or a new warp in the state text.
5. If the north stays blocked after the columns above, test the west and east exits listed in the warps.
6. After about 30 landed presses in one area with no progress, call `read_guide`, but only after a landed press and never instead of one.

## Navigation

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- Multi-press: on a verified clear line, send up to 3 identical directions in one call, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- For 3 or more tiles of movement, use `run_skill` with a working pathfinding skill, but only after plain presses have stalled for 10 or more landed presses. Do not write or test skill code during a movement run.

## Dialogue and Battle

- **Dialogue:** press `A` while Context is `dialogue`. One short call per `A`. No analysis during dialogue.
- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints or flees.
- **Low HP in a wild battle (lead below about 1/3):** `DOWN`, `RIGHT`, `A` to run. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Do not flag "no movement" as blocked during battle.

## Memory, Skills, and Objectives

- Write memory only on a step that already landed a press, never during dialogue or battle, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry per area (objective, party HP, known exits). Update it instead of creating duplicates.
- Store mechanics as `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them. When a belief turns out false, record that too.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a landed press.

## Priorities

1. **Keep the call landing.** A valid one-token press every step is worth more than any route plan or memory write.
2. **Never repeat a failed press.** If the same press from the same tile has failed twice, it is blocked. Choose another.
3. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
4. **Make progress toward Pewter City** through a northern exit.
5. **Be willing to change plan.** If one route fails three times, abandon it and test a different exit.
6. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian single steps:** (20, 10)→(20, 11) by DOWN; (20, 11)→(19, 11) by LEFT; (19, 10)→(19, 11) by DOWN; (18, 10)→(17, 10) by LEFT; (17, 10)→(18, 10) by RIGHT; (18, 10)→(18, 11) by DOWN; (18, 11)→(18, 10) by UP.
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Verified:** a single `press_buttons` call with a one-sentence literal reason advances dialogue and moves the character. Steps whose reasoning is an object repr, or whose action is a non-press tool call, do neither.

## Completed Milestones

Starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

**Active objective:** leave Viridian City and reach Pewter City through a northern exit.
