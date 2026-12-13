# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander (lead) healthy and reach Pewter City through a verified northern exit of Viridian City.

## Priority 0: Every Step Must Land a Press

The last run lost about 50 steps at (18, 11) and about 15 more on other tiles. Each of those steps was a `tool_calls` step whose reasoning was an object repr (`<...ResponseAdapter object...>`). Coords did not change on any of them. The plan written in those steps was correct ("press UP to step to (18,10)"), but the press never landed.

**A step counts only if it is one `press_buttons` call that changes the game.**

1. Make exactly one `press_buttons` call per step. Use one token: `["UP"]`, `["DOWN"]`, `["LEFT"]`, `["RIGHT"]`, `["A"]`, `["B"]`, or `["START"]`.
2. Put the reasoning **inside the `press_buttons` call** as a plain string of 5 to 12 words that includes the current Coords. Never leave it empty. Never write analysis, code, or a tool name in it.
3. Do not write a plan, route, or map analysis in your message before the call. Decide the direction in one short thought, then press.
4. If the last step returned an object repr, an error, or no change, issue `press_buttons` again with a new one-sentence reason. Do not switch tools to "fix" it. Do not write longer reasoning to explain it.
5. Do not call `read_guide`, `process_memory`, `process_skill`, `run_code`, `replan_objectives`, `process_subagent`, or `evolve_harness` on any step that has not landed a press. Those calls produced no progress when they replaced a press.
6. **Stuck-state breakout:** if Coords have not changed for 3 consecutive steps, the next press is `B`. Then press a direction you have not tried from this tile. Never press the same direction a fourth time from the same tile.

## Call Templates

```
press_buttons(buttons=["UP"], reasoning="Stepping UP from (18, 11) to (18, 10).")
press_buttons(buttons=["RIGHT"], reasoning="Stepping RIGHT from (17, 10) to (18, 10).")
press_buttons(buttons=["DOWN"], reasoning="Moving DOWN from (18, 10) to (18, 11).")
press_buttons(buttons=["A"], reasoning="Advancing the dialog at (18, 9).")
press_buttons(buttons=["B"], reasoning="Cancelling to reset input at (17, 10).")
```

Use `START` only when you need the menu. Never save the game.

## Immediate Next Action (from the last run)

The agent is at **(18, 11), Context overworld**, with the goal of getting north.
- Press `UP` once to reach (18, 10). This step is a single press; it is not a route plan.
- From (18, 10), check whether the sleeping NPC at (17, 9) or (18, 9) blocks the next UP. If UP does nothing and the preview says BLOCKED, believe it.
- Do not press `UP` from (18, 10) more than 3 times. Then move to another column.

## Per-Step Checklist

1. Did the last press change Coords, Context, or dialog text? If not, apply the Lost-Step Protocol.
2. Is Context `dialogue`, or is a text box open? Press `A`. Do nothing else.
3. Read Location, Coords, party HP, and MOVEMENT PREVIEW. At low HP, avoid tall grass (`~`).
4. Check the Blocked list below. Skip any direction already blocked from this tile.
5. If the last press moved you and the next tile is walkable, continue that direction (up to 3 presses on a clear line).
6. Otherwise press the next untested direction from the exploration procedure.

## Lost-Step Protocol

1. **1 lost step:** press `B`, then resume with a new press.
2. **2 lost steps in a row:** press `A` once, then press a direction you have not tried from this tile.
3. **3 lost steps in a row:** press `B`, then move in a new direction. Repeat until a step lands.
4. **Dialogue that does not advance:** after 3 `A` presses with Context still `dialogue`, press `B`, then alternate `A` and `B` until Context is `overworld`.
5. **Frozen Coords:** if Coords do not change after 2 presses in the same direction with no dialogue open, that direction is blocked from this tile. Change direction.
6. **On one tile for 4 or more landed presses:** leave by a direction you have not tried, even if it moves you away from the goal.

## Loop and Stall Rules

- **Two-strike rule:** a direction that fails twice from one tile is off-limits from that tile until Coords change. Name the failed direction and tile in your reasoning.
- **Trigger tiles are one-way.** A tile that opens dialogue when entered (for example (19, 9)) must not be re-entered by repeating the same press. Go around through a neighboring column.
- **Oscillation** (2 tiles alternating for 6 steps): stop pressing across that pair and choose a new column or row.
- **Observed result outranks the preview.** If the preview says WALKABLE but the press does not move you, believe the press.
- **Same-tile cap:** if you have landed 6 presses on one tile without leaving it, your next press must leave by a new direction.

## Blocked and Trigger Tiles (Viridian, from earlier runs; re-verify if the map differs)

- UP from (19, 10) enters (19, 9) and opens a "private property" dialogue. (19, 9) is a trigger tile. Do not press UP from (19, 10).
- UP from (19, 9) gives "You can't go through here!" Blocked.
- UP from (20, 10), (22, 10), and (24, 10) is blocked.
- UP from (21, 10) enters the nickname house. Do not press it when heading north.
- **UP from (17, 10) is blocked by an NPC at (17, 9).** The sleeping old man near (17, 9) and (18, 9) is the likely northern obstacle.
  - Last run: from (18, 10), UP turned the character toward the sleeping NPC, and the next `A` opened a dialogue with no movement. Result: unresolved. Record the exact dialogue text if it changes.
  - Do not spend more than 3 presses on the sleeping NPC from any single tile. Move to another column after that.

## Exploration Procedure for Viridian City

1. Read the ASCII map once, on a step right after a landed press. Note the northern-most walkable row. Do not re-read the map every step.
2. The north side of Viridian leads to Route 2, which leads toward Pewter City (hypothesis). Confirm only by a Location change or a new warp in the state text.
3. Test columns away from the known blocked tiles, in this order: x=16, then x=23 to x=25, then x=12 to x=14. Use at most 3 UP presses per column, then move one column over.
4. If the tile above you is an `N` (NPC), talk to it with `A` once from the adjacent tile, then retry. If it still blocks, move to another column.
5. Test the west and east exits listed in the warp list.
6. After about 30 landed presses in one area with no progress, call `read_guide`. Call it only after a landed press, never instead of one.

## Navigation

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- Multi-press: on a verified clear line, send up to 3 identical directions in one call, then check Coords. Do not multi-press on unverified tiles, in grass at low HP, or next to NPCs or signs.
- For movement of 3 or more tiles, use `run_skill` with a working pathfinding skill, but only after plain presses have stalled for 10 or more landed presses. Do not write or test skill code during a movement run.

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

1. **Keep the call landing.** A valid press every step is worth more than any route plan or memory write.
2. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
3. **Make progress toward Pewter City** through a verified northern exit.
4. **Be willing to change plan.** If one route fails three times, abandon it and test a different exit or action. Do not repeat a failed belief.
5. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (24, 10). LEFT returns one tile per press.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian single steps:** (20, 10)→(20, 11) by DOWN; (20, 11)→(19, 11) by LEFT; (19, 10)→(19, 11) by DOWN; (18, 10)→(17, 10) by LEFT; (17, 10)→(18, 10) by RIGHT; (18, 10)→(18, 11) by DOWN; (18, 11)→(18, 10) by UP (expected, re-verify).
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Verified:** a plain single `press_buttons` call with a one-sentence literal reasoning advances dialogue and moves the character. Steps whose reasoning is an object repr, or whose action is a non-press tool call, do neither.

## Completed Milestones

Starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

**Active objective:** leave Viridian City and reach Pewter City by a verified northern exit.
