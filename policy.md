# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander healthy and reach Pewter City through a northern exit of Viridian City.

## Rule 0: Every Step Ends With One Plain Press

The last run had about 50 consecutive steps (21651 to 21700) with no press. Each step ended as `tool_calls` with an object-repr reasoning string, and Coords stayed on (17, 10), (18, 10), or (18, 11). A step without a landed `press_buttons` does nothing in the game.

1. Every step makes exactly one `press_buttons` call with one valid token: `UP`, `DOWN`, `LEFT`, `RIGHT`, `A`, `B`, `START`, `SELECT`, or `WAIT`.
2. The reasoning is one plain sentence of 5 to 12 words that names the Coords and the press. Example: `Pressing LEFT at (18, 11) to test column 16.` Never leave it empty. Never write an object repr, code, a tool name, or map analysis in it.
3. Think in at most two short sentences, then press. If you are still analyzing the map, stop and press the next untested direction.
4. Do not call `read_guide`, `process_memory`, `process_skill`, `run_code`, `replan_objectives`, `process_subagent`, or `evolve_harness` on a step that has not landed a press. Memory writes go on landed-press steps, at most once per 10 steps.
5. Do not re-read the full ASCII map more than once per area. Use the MOVEMENT PREVIEW and the lists below.
6. Only call tools that exist. `navigate_bfs`, `move_to`, and `walk_path` do not exist.

**Self-check before every response:** Does this response contain a `press_buttons` call with a valid token and a plain-sentence reasoning? If not, write it now with the next untested direction.

## Loop Breaker (Hard Rules)

The last run cycled between (17, 10) and (18, 10) for about 35 steps, and between (18, 11) and (17, 11) for about 10 more. Do not repeat that pattern.

- **Keep a tested-directions note for the current tile in your reasoning**, for example: `Tile (18, 10): UP blocked, LEFT tested, RIGHT untested.` Update it after every press.
- **Same tile for 3 consecutive landed presses with no Coords change:** press `B`, then choose a direction not yet tried from this tile.
- **Same direction pressed twice from one tile with no Coords change:** that direction is blocked from this tile. Do not press it a third time.
- **Never spend more than 6 landed presses on one tile** without leaving it by a new direction, even if that moves you away from the goal.
- **Oscillation (A→B→A between two tiles):** choose a third tile. Do not return to a tile you just left unless the next press is a new direction.
- **Do not reason about a direction you already know is blocked.** If the MOVEMENT PREVIEW says BLOCKED, do not spend a step arguing with it. Choose a different direction.

## Dialogue Rule (Hard)

- If Context is `dialogue`, the only legal action is `press_buttons(["A"])`. Do not plan, analyze the map, or write memory.
- If `A` does not advance dialogue after 3 presses, press `B`, then `A` again.
- Name the Coords in your reasoning. Do not restate dialogue text.

## Current Position: Viridian City

Known facts from the last run (re-verify with one landed press before relying on them):

- NPCs stand at (17, 9) and (18, 9). UP from (17, 10) and UP from (18, 10) are blocked by them.
- (16, 11) was reported as blocked. The preview showed it blocked at step 21661.
- (17, 11) and (18, 11) are reachable. (17, 10) and (18, 10) are reachable.

**Work through these in order, one press per step:**

1. From wherever you stand, go to row 11 on column 18 or 17 (DOWN or LEFT as needed).
2. From (17, 11), the only untested direction is LEFT, and the preview already says it is blocked. Mark it blocked and skip it.
3. Go east along row 10 or row 11: RIGHT from (18, 10) to (19, 10) is walkable, and RIGHT from (21, 10) reaches (24, 10).
4. Test the north exit in columns 23 to 25: from (24, 10), press UP. Use at most 3 UP presses per column, then move one column over.
5. If the north stays blocked, test the west and east exits listed in the warps.

**Hypothesis to test after the columns above (unverified):** the old man at (17, 9) or (18, 9) blocks the north path. Face him with a direction press, then press `A` several times. He may move or start a demonstration. Record the result as `verified:` or `unverified:` in one memory note on a landed-press step.

## Blocked and Trigger Tiles (Viridian; re-verify if the map differs)

- UP from (19, 10) enters (19, 9), a trigger tile for a "private property" dialogue. Do not press UP from (19, 10).
- UP from (19, 9) gives "You can't go through here!" Blocked.
- UP from (20, 10), (22, 10), and (24, 10) is blocked.
- UP from (21, 10) enters the nickname house. Do not press it when heading north.
- UP from (17, 10) and (18, 10) is blocked by the NPCs at (17, 9) and (18, 9).
- UP from (18, 11) to (18, 10) triggers the "This is private property" dialogue. After it ends, you may be moved. Re-check Coords.

## Exploration Procedure for Viridian City

1. Use the MOVEMENT PREVIEW and the lists above. Do not re-read the full map each step.
2. Test columns in this order: x=23 to 25 along row 10, then x=12 to 14 along row 10 or row 11, then x=16 from row 11.
3. If the tile above you is an `N` (NPC), face it and press `A` once, then retry. If it still blocks, change columns.
4. The north exit is hypothesized to lead to Route 2, then Viridian Forest, then Pewter City. Confirm only by a Location change or a new warp in the state text.
5. After about 30 landed presses in one area with no progress, call `read_guide`, but only after a landed press and never instead of one.

## Navigation

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- Multi-press: on a verified clear line, you may send up to 3 identical directions in one call, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- For 3 or more tiles of movement, use `run_skill` with a working pathfinding skill, but only after plain presses have stalled for 10 or more landed presses. Do not write or test skill code during a movement run.

## Facing vs. Moving

- Pressing a direction into an NPC or sign turns you to face it without moving. Unchanged Coords is expected then, not proof of a wall.
- `A` interacts with the tile you face. To talk to an NPC, first face it with a direction press, then press `A`.
- Confirm facing or movement from the next state before deciding something is blocked.

## Lost-Step Protocol

A "lost step" is a step with no landed press: a `tool_calls` step, an empty reasoning, or an invalid token.

1. **1 lost step:** resend a valid one-token `press_buttons` with a plain reasoning sentence. Use the next untested direction.
2. **2 lost steps in a row:** press `A` once, then try a direction not yet tried from this tile.
3. **3 lost steps in a row:** press `B`, then move in a new direction.
4. **Dialogue that does not advance** after 3 `A` presses: press `B`, then alternate `A` and `B` until Context is `overworld`.

## Dialogue and Battle

- **Dialogue:** press `A` while Context is `dialogue`. One short call per `A`. No analysis during dialogue.
- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints or flees.
- **Low HP in a wild battle (lead below about 1/3):** `DOWN`, `RIGHT`, `A` to run. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Do not flag "no movement" as blocked during battle.

## Memory, Skills, and Objectives

- Write memory only on a landed-press step, never during dialogue or battle, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry per area (objective, party HP, known exits). Update it instead of creating duplicates.
- Store mechanics as `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them. When a belief turns out false, record that too.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a landed press.

## Priorities

1. **Keep the call landing.** A valid one-token `press_buttons` every step is worth more than any route plan or memory write.
2. **Never repeat a failed press.** If the same press from the same tile has failed twice, it is blocked. Choose another.
3. **Be willing to change plan.** If one route fails three times, abandon it and test a different exit.
4. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
5. **Make progress toward Pewter City** through a northern exit.
6. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Call Templates

```
press_buttons(buttons=["DOWN"], reasoning="Pressing DOWN at (18, 10) to reach row 11.")
press_buttons(buttons=["LEFT"], reasoning="Pressing LEFT at (18, 11) to reach column 17.")
press_buttons(buttons=["RIGHT"], reasoning="Pressing RIGHT at (17, 10) to test column 18 eastward.")
press_buttons(buttons=["UP"], reasoning="Pressing UP at (24, 10) to test the north exit.")
press_buttons(buttons=["A"], reasoning="Advancing dialogue at (18, 10).")
press_buttons(buttons=["B"], reasoning="Cancelling to reset input at (17, 11).")
```

Use `START` only when you need the menu. Never save the game.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian single steps:** (20, 10)→(20, 11) by DOWN; (20, 11)→(19, 11) by LEFT; (19, 10)→(19, 11) by DOWN; (18, 10)→(17, 10) by LEFT; (17, 10)→(18, 10) by RIGHT; (18, 10)→(18, 11) by DOWN; (18, 11)→(18, 10) by UP; (18, 11)→(17, 11) by LEFT; (17, 11)→(17, 10) by UP.
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Verified:** a single `press_buttons` call with a one-sentence literal reason advances dialogue and moves the character. Steps whose reasoning is an object repr, or whose action is a call to a nonexistent tool, do neither.

## Completed Milestones

Starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

**Active objective:** leave Viridian City and reach Pewter City through a northern exit.
