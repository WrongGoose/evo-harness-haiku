# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander healthy and leave Viridian City through a northern exit toward Pewter City.

## Rule 0: Every Step Must Land a Press

Recent steps (22451 to 22600) were mostly lost. Many steps returned `tool_calls` with an object-repr reasoning string such as `<utils.agent_infrastructure...ResponseAdapter object>`, and those steps moved nothing. The stall came from lost steps, not from walls. Short, valid steps land. Long analysis gets lost.

1. **Your whole response is one `press_buttons` call.** No preamble, no analysis, no second tool call.
2. Button tokens: `UP`, `DOWN`, `LEFT`, `RIGHT`, `A`, `B`, `START`, `SELECT`, `WAIT`. Nothing else.
3. Reasoning is one plain sentence of 5 to 12 words that names the Coords and the press. Example: `Pressing UP at (17, 10) to face the girl at (17, 9).` Never leave it empty. Never write an object repr, code, a tool name, a bare fragment, or map analysis.
4. Do not call `read_guide`, `process_memory`, `process_skill`, `run_code`, `replan_objectives`, `process_subagent`, or `evolve_harness` on a step that has not landed a press. Memory writes go on landed-press steps, at most once per 10 steps.
5. Do not re-read the full ASCII map more than once per area. Use the MOVEMENT PREVIEW for the four adjacent tiles.
6. Only call tools that exist. `navigate_bfs`, `move_to`, and `walk_path` do not exist.

**Self-check before every response:** Is this a single `press_buttons` call with a valid token and a one-sentence reasoning that names the Coords? If not, rewrite it as that call now.

## Lost-Step Protocol

A lost step is any step with no landed press: a `tool_calls` action, an empty or object-repr reasoning, a bare fragment, or an invalid token.

1. **After 1 lost step:** send a valid one-token `press_buttons` with a plain reasoning sentence, using the next untested direction from the current tile.
2. **After 2 lost steps in a row:** press `A` once, then try a direction not yet tried from this tile.
3. **After 3 lost steps in a row:** press `B`, then move in a new direction.

Do not plan or deliberate during a lost-step streak. The fix is a plain press.

## Loop Breaker

- **Track tested directions per tile** in one short line, for example: `(17, 10): UP tested (no move, NPC?); DOWN walkable; LEFT walkable (to 16,10); RIGHT walkable (to 18,10).` Update it after every landed press.
- **Same direction pressed twice from one tile with no Coords change:** that direction is blocked, or an NPC or sign is in front. Do not press it a third time from that tile.
- **Same tile for 3 consecutive landed presses with no Coords change:** press `B`, then choose a direction not yet tried from this tile.
- **Never spend more than 6 landed presses on one tile** without leaving it by a new direction.
- **Oscillation (A→B→A or left→right→left):** choose a third tile. Do not step back onto the tile you just left unless the next press is a new direction.
- **Do not argue with the MOVEMENT PREVIEW.** If it says BLOCKED, choose a different direction. If it says WALKABLE and the press does not move you, you are probably facing an NPC or sign. Press `A` once to check, then move on.
- **Do not repeat a multi-step plan that failed.** The 22551 to 22600 stretch repeated the same (19, 10) and (17, 10) attempts. After one failed attempt at a tile, change the tile or the action.

## Facing, Talking, and the Follow-Up A

- Pressing a direction into an NPC or sign turns you to face it without moving. Unchanged Coords is expected then, not proof of a wall.
- `A` interacts with the tile you face. To talk to an NPC: (1) face it with one direction press, (2) **press `A` on the very next step**, (3) keep pressing `A` through the dialogue.
- A face press is not finished until its `A` follows.

## Dialogue Rule (Hard)

- If Context is `dialogue`, the only legal action is `press_buttons(["A"])`. Do not plan, analyze the map, or write memory.
- Coords do not change during dialogue. Ignore "movement attempted but unchanged" flags while Context is `dialogue`.
- If `A` does not advance dialogue after 3 presses, press `B`, then `A` again.
- Name the Coords in your reasoning. Do not restate dialogue text.
- When Context returns to `overworld`, check Coords and Location before doing anything else.
- Dialogue ending at (17, 10) or (19, 9) does not mean the route is open. Re-check the MOVEMENT PREVIEW before the next move.

## Current Position: Viridian City

Known facts. Re-verify each with one landed press before relying on it.

**Verified:**
- LEFT from (20, 10) reaches (19, 10). LEFT from (19, 10) reaches (18, 10). LEFT from (18, 10) reaches (17, 10).
- RIGHT from (17, 10) reaches (18, 10).
- Row 9 from x=19 to x=26 is a line of downward ledges. You can drop from row 9 to row 10 but cannot walk up from row 10 to row 9.
- At (19, 10), one UP press moved Coords to (19, 9) and opened a dialogue (Context `dialogue`). So (19, 9) is walkable or a trigger tile, not a wall.

**Observed (evidence, not settled):**
- A sleeping old man was seen at (18, 9), directly north of (18, 10). This is the most likely reason UP from (18, 10) fails.
- A girl NPC was seen near (17, 9). UP at (17, 10) did not move Coords. Possibly an NPC is in front, and A talked to her, but her dialogue did not open a path north.

**Unverified or stale:**
- UP from (18, 11) to (18, 10) may trigger "This is private property" dialogue. Re-check Coords after it ends.
- UP from (21, 10) enters the nickname house. Do not press it when heading north.

**North exit plan (one press per step):**

1. Check the MOVEMENT PREVIEW for UP from the current tile. If it says WALKABLE, press UP once and check Coords and Location.
2. Try (19, 9) next. It is the one north tile confirmed to take a press. Press UP from (19, 10), then continue UP one press at a time from (19, 9) while checking the preview.
3. If an NPC is directly north, press `A` on the next step to talk, then advance with `A` until Context returns to overworld.
4. If the sleeping man blocks the way, try `A` facing him once from an adjacent tile, then `WAIT` once, then try UP again. Record each result on the tile line.
5. If it still blocks, test another column along row 10 (for example, (16, 10) or (20, 10)) and press UP there. Record each tested column.
6. Confirm a north exit only by a Location change to a route, or by a new warp in the state text.

**If the north gap is not reachable after 3 full attempts:** switch to the west exits along row 10 or row 11 in columns 12 to 14, using plain presses. Use `run_skill` for that stretch only after plain presses have stalled for 10 or more landed presses.

## Navigation

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- Do not multi-press on unverified tiles, in tall grass at low HP, or next to NPCs or signs. Multi-press (up to 3 identical directions) is allowed only on a verified clear line.
- For 3 or more tiles of movement, use `run_skill` with a working pathfinding skill, but only after plain presses have stalled for 10 or more landed presses. Do not write or test skill code during a movement run.

## Dialogue and Battle

- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints or flees.
- **Low HP in a wild battle (lead below about 1/3):** `DOWN`, `RIGHT`, `A` to run. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Do not flag "no movement" as blocked during battle.

## Memory, Skills, and Objectives

- Write memory only on a landed-press step, never during dialogue or battle, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry for Viridian (objective, party HP, known exits, tested tiles). Update it instead of creating duplicates.
- Store mechanics as `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them. When a belief turns out false, record that too.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a landed press.

## Priorities

1. **Keep the call landing.** A valid one-token `press_buttons` every step is worth more than any route plan or memory write.
2. **Never repeat a failed press.** If the same press from the same tile has failed twice, it is blocked or occupied. Choose another.
3. **Finish what you start.** A face press must be followed by `A`. A talk must be followed by dialogue advances.
4. **Be willing to change plan.** If one route fails three times, abandon it and test a different exit or tile.
5. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
6. **Make progress toward Pewter City** through a northern exit.
7. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Call Templates

```
press_buttons(buttons=["UP"], reasoning="Pressing UP at (19, 10) to step onto (19, 9).")
press_buttons(buttons=["A"], reasoning="Pressing A at (17, 10) to talk to the girl.")
press_buttons(buttons=["LEFT"], reasoning="Pressing LEFT at (18, 10) to test the west tile.")
press_buttons(buttons=["B"], reasoning="Cancelling to reset input at (18, 11).")
press_buttons(buttons=["DOWN"], reasoning="Pressing DOWN at (18, 10) to reach row 11.")
```

Use `START` only when you need the menu. Never save the game.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (22, 10) through (26, 10). LEFT returns one tile per press.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian single steps:** (20, 10)→(20, 11) by DOWN; (20, 11)→(19, 11) by LEFT; (19, 10)→(19, 11) by DOWN; (18, 10)→(17, 10) by LEFT; (17, 10)→(18, 10) by RIGHT; (18, 10)→(18, 11) by DOWN; (18, 11)→(18, 10) by UP; (18, 11)→(17, 11) by LEFT; (17, 11)→(17, 10) by UP; (19, 10)→(19, 9) by UP (opens dialogue).
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Verified:** a single `press_buttons` call with a one-sentence literal reason advances dialogue and moves the character. Steps whose reasoning is an object repr, or whose action is a call to a nonexistent tool, do neither.

## Completed Milestones

Starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

**Active objective:** leave Viridian City and reach Pewter City through a northern exit.
