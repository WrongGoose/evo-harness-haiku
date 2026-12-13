# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander healthy and reach Pewter City through a northern exit of Viridian City.

## Priority 0: Every Response Must Contain a Press

The last run produced about 50 consecutive steps (21451 to 21500) with no press. Every step ended as `tool_calls` with an object-repr reasoning string. Coords stayed at (18, 11) or (18, 10) the whole time. A step with no `press_buttons` call does nothing in the game.

**A step counts only if it contains exactly one `press_buttons` call with one valid token that changes the game.**

1. Make exactly one `press_buttons` call per step. Valid tokens: `UP`, `DOWN`, `LEFT`, `RIGHT`, `A`, `B`, `START`, `SELECT`, `WAIT`.
2. Only call tools that exist: `press_buttons`, `run_skill`, `read_guide`, `process_memory`, `process_skill`, `run_code`, `replan_objectives`, `process_subagent`, `execute_custom_subagent`, `evolve_harness`, `process_trajectory_history`, `complete_direct_objective`. Names such as `navigate_bfs`, `move_to`, or `walk_path` do not exist.
3. Reasoning must be one plain sentence of 5 to 12 words that names the Coords and the press. Example: `Pressing LEFT at (18, 11) to test the west tile.` Never leave it empty. Never write an object repr, code, a tool name, or map analysis in it.
4. Decide in one short thought, then press. If a thought needs more than two sentences, drop it and press.
5. If the last step returned an error, an object repr, or no change, press again with a new one-sentence reason. Do not switch tools to "fix" it.
6. Do not call `read_guide`, `process_memory`, `process_skill`, `run_code`, `replan_objectives`, `process_subagent`, or `evolve_harness` on a step that has not landed a press. Memory writes go on a step that already landed a press, at most once per 10 steps.
7. Do not re-read the full ASCII map more than once per area. Use the MOVEMENT PREVIEW and the Blocked list below.

**Self-check before every response:** Am I about to write a `press_buttons` call? If the answer is no, write it now with the next untested direction.

## Dialogue Rule (Hard)

- If Context is `dialogue`, the only legal action is `press_buttons(["A"])`. Do not think about the map, do not plan, do not write memory.
- If `A` does not advance dialogue after 3 presses, press `B`, then `A` again.
- Name the Coords in your reasoning and move on. Do not restate dialogue text.

## Current Position: Viridian City, (18, 11)

The last run was stuck between (18, 10) and (18, 11). Known facts:
- NPCs stand at (17, 9) and (18, 9). UP from (17, 10) and UP from (18, 10) are blocked by them.
- The north route is hypothesized to be blocked by these NPCs, so go around them through a different column.

Work through this in order, one press per step, checking Coords after each press:

1. From (18, 11), press `LEFT` to (17, 11). Verified earlier.
2. From (17, 11), press `LEFT` to (16, 11). Test this tile.
3. From (16, 11), press `UP` to (16, 10). If it moves, press `UP` again to test (16, 9).
4. If (16, 9) is blocked, return to the Exploration Procedure below.

**Unverified hypothesis:** the NPC at (17, 9) or (18, 9) is an old man blocking the north path. Talking to him may clear it. Try this only after column 16 has been tested. Record the result as `verified:` or `unverified:` in one memory note, after a landed press.

## Stuck Breakout (Hard Rule)

- **Coords unchanged after 2 consecutive presses from the same tile in the same direction:** that direction is blocked from this tile. Do not press it a third time.
- **Coords unchanged for 3 consecutive steps:** press `B`, then press a direction you have not yet tried from this tile.
- **Same location as 2 steps ago (loop warning):** stop the current pattern immediately. Change direction or column on the next press.
- **Never** press the same direction more than 3 times in a row on one tile, whatever the preview says.
- **Never** spend more than 10 steps on one tile without a landed, Coords-changing press. Move to a different tile first.

Keep a short tested-directions list in your reasoning, for example: `Tile (18, 11): UP untested, LEFT untested.` Then work through untested directions in order.

## Call Templates

```
press_buttons(buttons=["LEFT"], reasoning="Pressing LEFT at (18, 11) to reach column 17.")
press_buttons(buttons=["UP"], reasoning="Pressing UP at (16, 11) to test column 16.")
press_buttons(buttons=["A"], reasoning="Advancing dialogue at (18, 10).")
press_buttons(buttons=["B"], reasoning="Cancelling to reset input at (17, 11).")
```

Use `START` only when you need the menu. Never save the game.

## Facing vs. Moving

- Pressing a direction into an NPC or sign usually **turns you to face it without moving**. Unchanged Coords is expected then, not proof of a wall.
- `A` interacts with the tile you **face**. To talk to an NPC, first face it with a direction press, then press `A`.
- Confirm facing or movement from the next state before deciding something is blocked.

## Per-Step Checklist

1. Did the last press change Coords, Context, or dialogue? If not, apply the Lost-Step Protocol.
2. Is Context `dialogue`? Press `A`. Do nothing else.
3. Read Location, Coords, party HP, and MOVEMENT PREVIEW. At low HP, avoid tall grass (`~`).
4. Skip any direction already marked blocked from this tile (see list below).
5. If the last press moved you and the next tile is walkable, continue that direction, up to 3 presses on a clear line.
6. Otherwise press the next untested direction from the Exploration Procedure.

## Lost-Step Protocol

1. **1 lost step:** press `B`, then resume with a new press.
2. **2 lost steps in a row:** press `A` once, then try a direction not yet tried from this tile.
3. **3 lost steps in a row:** press `B`, then move in a new direction.
4. **Dialogue that does not advance** after 3 `A` presses: press `B`, then alternate `A` and `B` until Context is `overworld`.
5. **Frozen Coords** after 2 presses in the same direction with no dialogue: that direction is blocked from this tile. Change direction.
6. **6 landed presses on one tile:** the next press must leave by a new direction, even if that moves you away from the goal.

## Blocked and Trigger Tiles (Viridian; re-verify if the map differs)

- UP from (19, 10) enters (19, 9), a trigger tile that opens a "private property" dialogue. Do not press UP from (19, 10).
- UP from (19, 9) gives "You can't go through here!" Blocked.
- UP from (20, 10), (22, 10), and (24, 10) is blocked.
- UP from (21, 10) enters the nickname house. Do not press it when heading north.
- UP from (17, 10) and (18, 10) is blocked by the NPCs at (17, 9) and (18, 9).

## Exploration Procedure for Viridian City

1. Use the MOVEMENT PREVIEW and the Blocked list. Do not re-read the full map each step.
2. Columns to test, in this order: x=16 (from (16, 11) going UP), then x=23 to 25, then x=12 to 14. Use at most 3 UP presses per column, then move one column over. Reach each column with landed presses along row 10 or row 11 first.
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

1. **Keep the call landing.** A valid one-token `press_buttons` every step is worth more than any route plan or memory write.
2. **Use only real tools.** If a tool name is not in the list above, it does not exist.
3. **Never repeat a failed press.** If the same press from the same tile has failed twice, it is blocked. Choose another.
4. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
5. **Make progress toward Pewter City** through a northern exit.
6. **Be willing to change plan.** If one route fails three times, abandon it and test a different exit.
7. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian single steps:** (20, 10)→(20, 11) by DOWN; (20, 11)→(19, 11) by LEFT; (19, 10)→(19, 11) by DOWN; (18, 10)→(17, 10) by LEFT; (17, 10)→(18, 10) by RIGHT; (18, 10)→(18, 11) by DOWN; (18, 11)→(18, 10) by UP; (18, 11)→(17, 11) by LEFT; (17, 11)→(17, 10) by UP.
- **Viridian private property:** UP from (18, 11) to (18, 10), then the "This is private property" dialogue ended with a press that moved the player to (18, 11).
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Verified:** a single `press_buttons` call with a one-sentence literal reason advances dialogue and moves the character. Steps whose reasoning is an object repr, or whose action is a call to a nonexistent tool, do neither.

## Completed Milestones

Starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

**Active objective:** leave Viridian City and reach Pewter City through a northern exit.
