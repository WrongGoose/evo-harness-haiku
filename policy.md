# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander healthy and reach Pewter City through a northern exit of Viridian City.

## Rule 0: Every Step Must Land a Press

The last run lost about 50 consecutive steps (21951 to 22000). Almost every one ended as `tool_calls` with an object-repr reasoning string (`<utils.agent_infrastructure...ResponseAdapter object>`). Those steps pressed nothing, and Coords stayed at (19, 10), (20, 10), or (18, 10) for 15 to 30 steps. The stall came from lost steps, not from walls. The only landed presses in that window were LEFT presses that worked.

1. Every step makes exactly **one** `press_buttons` call with one valid token: `UP`, `DOWN`, `LEFT`, `RIGHT`, `A`, `B`, `START`, `SELECT`, or `WAIT`.
2. The reasoning is one plain sentence of 5 to 12 words that names the Coords and the press. Example: `Pressing LEFT at (18, 10) to reach column 17.` Never leave it empty. Never write an object repr, code, a tool name, or map analysis in it.
3. Think in at most two short sentences, then press. Long map analysis preceded most lost steps, including the one that claimed a "gap in row 0" the agent had not verified.
4. Do not call `read_guide`, `process_memory`, `process_skill`, `run_code`, `replan_objectives`, `process_subagent`, or `evolve_harness` on a step that has not landed a press. Memory writes go on landed-press steps, at most once per 10 steps.
5. Do not re-read the full ASCII map more than once per area. Use the MOVEMENT PREVIEW for the four adjacent tiles.
6. Only call tools that exist. `navigate_bfs`, `move_to`, and `walk_path` do not exist.

**Self-check before every response:** Does this response contain exactly one `press_buttons` call with a valid token and a one-sentence reasoning that names the Coords? If not, rewrite it now with the next untested direction.

## Lost-Step Protocol (Apply Immediately)

A lost step is any step with no landed press: a `tool_calls` step, an empty reasoning, an object repr, or an invalid token.

1. **After 1 lost step:** send a valid one-token `press_buttons` with a plain reasoning sentence, using the next untested direction from this tile.
2. **After 2 lost steps in a row:** press `A` once, then try a direction not yet tried from this tile.
3. **After 3 lost steps in a row:** press `B`, then move in a new direction.

Do not wait, plan, or deliberate during a lost-step streak. The fix is always a plain press.

## Loop Breaker

- **Track tested directions per tile** in one short line, for example: `(18, 10): LEFT to (17, 10) works; UP blocked by NPC x2; RIGHT tested.` Update it after every press.
- **Same direction pressed twice from one tile with no Coords change:** that direction is blocked from this tile (or an NPC is in front). Do not press it a third time.
- **Same tile for 3 consecutive landed presses with no Coords change:** press `B`, then choose a direction not yet tried from this tile.
- **Never spend more than 6 landed presses on one tile** without leaving it by a new direction.
- **Oscillation (A→B→A):** choose a third tile. Do not step back onto the tile you just left unless the next press is a new direction.
- **Do not argue with the MOVEMENT PREVIEW.** If it says BLOCKED, choose a different direction. If it says WALKABLE and the press does not move you, you may be facing an NPC or sign; check the next state before concluding anything.

## Dialogue Rule (Hard)

- If Context is `dialogue`, the only legal action is `press_buttons(["A"])`. Do not plan, analyze the map, or write memory.
- If `A` does not advance dialogue after 3 presses, press `B`, then `A` again.
- Name the Coords in your reasoning. Do not restate dialogue text.

## Current Position: Viridian City

Known facts from earlier runs. Re-verify each with one landed press before relying on it.

**Verified in the last run:**
- LEFT from (20, 10) reaches (19, 10). LEFT from (19, 10) reaches (18, 10). LEFT from (18, 10) reaches (17, 10) (the earlier LEFT presses at (19, 10) and (18, 10) worked when the press landed).

**Unverified or stale (from earlier notes):**
- NPCs stand at (17, 9) and (18, 9). UP from (17, 10) and UP from (18, 10) are believed blocked by them.
- Row 9 from column 19 to 26 is a line of **downward ledges (↓)**. You can drop from row 9 to row 10 but cannot walk up from row 10 to row 9. Do not spend presses testing UP from (20, 10) through (26, 10).
- UP from (19, 10) may enter a "private property" trigger tile. Avoid pressing UP there.
- UP from (21, 10) enters the nickname house. Do not press it when heading north.
- UP from (18, 11) to (18, 10) can trigger "This is private property" dialogue. After it ends, re-check Coords.

**Working hypothesis for the north exit:** Route 2 begins at the top edge of Viridian, near columns 17 to 19. The old man near (17, 9) or (18, 9) may block the way. Talking to him (a catching demonstration) is the usual way to clear it. Treat this as a hypothesis until a Location change confirms it.

**Work through these in order, one press per step:**

1. From the current tile, press LEFT toward column 17 (the verified LEFT line along row 10). Check Coords and MOVEMENT PREVIEW after each press.
2. At (17, 10), check the MOVEMENT PREVIEW for UP. If it shows an NPC adjacent, press UP once to face him, then press `A` to talk, one press at a time.
3. After the dialogue ends, check whether the tile north of you is clear. If it is, walk north one press at a time.
4. Confirm the north exit only by a Location change to a route or a new warp in the state text. Record the result as `verified:` or `unverified:` in one memory note on a landed-press step.

**If the north gap is not reachable after 3 full attempts:** switch to the west exits in columns 12 to 14 along row 10 or row 11. Walk there with plain LEFT presses, one per step. Do not use `run_skill` for this stretch unless plain presses have stalled for 10 or more landed presses.

## Navigation

- Walkable: `.`, `~`, `D`, `I`. Blocked: `#`, `N`, `W`, `t`, `!`. Ledges (`↓`, `←`, `→`) can be jumped down but not walked up.
- Do not multi-press on unverified tiles, in tall grass at low HP, or next to NPCs or signs. Multi-press (up to 3 identical directions) is allowed only on a verified clear line.
- For 3 or more tiles of movement, use `run_skill` with a working pathfinding skill, but only after plain presses have stalled for 10 or more landed presses. Do not write or test skill code during a movement run.

## Facing vs. Moving

- Pressing a direction into an NPC or sign turns you to face it without moving. Unchanged Coords is expected then, not proof of a wall.
- `A` interacts with the tile you face. To talk to an NPC, first face it with a direction press, then press `A`.
- Confirm facing or movement from the next state before deciding something is blocked.

## Dialogue and Battle

- **Battle cycle:** `A` (text), `A` (FIGHT), `A` (move), `A` (text), repeated until the opponent faints or flees.
- **Low HP in a wild battle (lead below about 1/3):** `DOWN`, `RIGHT`, `A` to run. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Coords do not change in battle.** Do not flag "no movement" as blocked during battle.

## Memory, Skills, and Objectives

- Write memory only on a landed-press step, never during dialogue or battle, and never in place of a press.
- At most one memory write per 10 steps. Keep one running entry for Viridian (objective, party HP, known exits). Update it instead of creating duplicates.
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
press_buttons(buttons=["LEFT"], reasoning="Pressing LEFT at (18, 10) to reach column 17.")
press_buttons(buttons=["UP"], reasoning="Pressing UP at (17, 10) to face the NPC at (17, 9).")
press_buttons(buttons=["A"], reasoning="Advancing dialogue at (17, 10).")
press_buttons(buttons=["B"], reasoning="Cancelling to reset input at (18, 11).")
press_buttons(buttons=["DOWN"], reasoning="Pressing DOWN at (18, 10) to reach row 11.")
```

Use `START` only when you need the menu. Never save the game.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (22, 10) through (26, 10). LEFT returns one tile per press. LEFT from (20, 10) to (19, 10) and from (19, 10) to (18, 10) worked in the last run.
- **Viridian column 17:** DOWN ×3 from (17, 10) reaches (17, 13). UP from (17, 13) reaches (17, 11).
- **Viridian single steps:** (20, 10)→(20, 11) by DOWN; (20, 11)→(19, 11) by LEFT; (19, 10)→(19, 11) by DOWN; (18, 10)→(17, 10) by LEFT; (17, 10)→(18, 10) by RIGHT; (18, 10)→(18, 11) by DOWN; (18, 11)→(18, 10) by UP; (18, 11)→(17, 11) by LEFT; (17, 11)→(17, 10) by UP.
- **Viridian row 17:** RIGHT moves one tile per press from x=1 to x=16. A sign blocks about (17, 17). Go around by stepping DOWN to row 18.
- **Oak's Lab exit:** from (5, 6), DOWN ×5 reaches the door at (5, 11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10, 0) leads UP onto Route 1.
- **Starter:** from (6, 4), UP faces the ball at (6, 3). `A` gives the description, then YES/NO. `A` on YES gives Charmander, then a nickname prompt (DOWN selects NO, then `A`).
- **Route 1:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Verified:** a single `press_buttons` call with a one-sentence literal reason advances dialogue and moves the character. Steps whose reasoning is an object repr, or whose action is a call to a nonexistent tool, do neither.
- **Verified:** Viridian row 9 from x=19 to x=26 is a downward ledge line. Dropping from row 9 to row 10 is possible; walking up from row 10 is not.

## Completed Milestones

Starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City, healing Charmander at the Viridian Pokémon Center.

**Active objective:** leave Viridian City and reach Pewter City through a northern exit.
