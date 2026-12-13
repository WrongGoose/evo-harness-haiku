# Strategic Guidance

You are playing **Pokémon Red**. Treat what you remember about Pokémon games as a hypothesis. When the live Location, Coords, Context, party HP, or MOVEMENT PREVIEW disagree with this document, trust the live state. Coordinates written here may be stale.

**Standing goal:** Keep Charmander healthy and reach Pewter City through a northern exit of Viridian City.

## Rule 0: Every Step Must Land a Press

The last run lost about 50 consecutive steps (22051 to 22100). Nearly every one ended as `tool_calls` with an object-repr reasoning string (`<utils.agent_infrastructure...ResponseAdapter object>`). Those steps pressed nothing, and Coords stayed at (17, 10) for the whole window. The only landed press in that window was one UP, and the agent then failed to follow it with the A it had planned. The stall came from lost steps, not from walls.

1. **Your response is a `press_buttons` call. Nothing else.** Write no preamble, no analysis, and no tool call other than `press_buttons`.
2. Every step makes exactly **one** `press_buttons` call with one valid token: `UP`, `DOWN`, `LEFT`, `RIGHT`, `A`, `B`, `START`, `SELECT`, or `WAIT`.
3. The reasoning is one plain sentence of 5 to 12 words that names the Coords and the press. Example: `Pressing LEFT at (17, 10) to test the west tile.` Never leave it empty. Never write an object repr, code, a tool name, or map analysis in it.
4. Do not call `read_guide`, `process_memory`, `process_skill`, `run_code`, `replan_objectives`, `process_subagent`, or `evolve_harness` on a step that has not landed a press. Memory writes go on landed-press steps, at most once per 10 steps.
5. Do not re-read the full ASCII map more than once per area. Use the MOVEMENT PREVIEW for the four adjacent tiles.
6. Only call tools that exist. `navigate_bfs`, `move_to`, and `walk_path` do not exist.

**Self-check before every response:** Is the response a single `press_buttons` call with a valid token and a one-sentence reasoning that names the Coords? If not, rewrite it as that call now.

## Lost-Step Protocol (Apply Immediately)

A lost step is any step with no landed press: a `tool_calls` step, an empty reasoning, an object repr, or an invalid token.

1. **After 1 lost step:** send a valid one-token `press_buttons` with a plain reasoning sentence, using the next untested direction from this tile.
2. **After 2 lost steps in a row:** press `A` once, then try a direction not yet tried from this tile.
3. **After 3 lost steps in a row:** press `B`, then move in a new direction.

Do not wait, plan, or deliberate during a lost-step streak. The fix is always a plain press.

## Loop Breaker

- **Track tested directions per tile** in one short line, for example: `(17, 10): UP blocked by NPC girl at (17, 9); LEFT untested; RIGHT walkable.` Update it after every press.
- **Same direction pressed twice from one tile with no Coords change:** that direction is blocked from this tile, or an NPC is in front. Do not press it a third time.
- **Same tile for 3 consecutive landed presses with no Coords change:** press `B`, then choose a direction not yet tried from this tile.
- **Never spend more than 6 landed presses on one tile** without leaving it by a new direction.
- **Oscillation (A→B→A):** choose a third tile. Do not step back onto the tile you just left unless the next press is a new direction.
- **Do not argue with the MOVEMENT PREVIEW.** If it says BLOCKED, choose a different direction. If it says WALKABLE and the press does not move you, you may be facing an NPC or sign; check the next state before concluding anything.

## Facing, Talking, and the Follow-Up A

- Pressing a direction into an NPC or sign turns you to face it without moving. Unchanged Coords is expected then, not proof of a wall.
- `A` interacts with the tile you face. To talk to an NPC: (1) face it with one direction press, (2) **press `A` on the very next step**, (3) keep pressing `A` through the dialogue.
- **A face press is not finished until the A follows it.** Last run, the agent faced the girl at (17, 9) with UP and then never pressed A. Do not repeat that.

## Dialogue Rule (Hard)

- If Context is `dialogue`, the only legal action is `press_buttons(["A"])`. Do not plan, analyze the map, or write memory.
- If `A` does not advance dialogue after 3 presses, press `B`, then `A` again.
- Name the Coords in your reasoning. Do not restate dialogue text.

## Current Position: Viridian City

Known facts from earlier runs. Re-verify each with one landed press before relying on it.

**Verified in the last run:**
- LEFT from (20, 10) reaches (19, 10), LEFT from (19, 10) reaches (18, 10), and LEFT from (18, 10) reaches (17, 10).
- Pressing UP at (17, 10) turned the agent to face the NPC girl at (17, 9). That press landed, but no A followed it.

**Unverified or stale (from earlier notes):**
- The girl at (17, 9) and an NPC near (18, 9) may block the north edge. UP from (18, 10) is believed blocked.
- Row 9 from column 19 to 26 is a line of **downward ledges (↓)**. You can drop from row 9 to row 10 but cannot walk up from row 10 to row 9. Do not spend presses testing UP from (20, 10) through (26, 10).
- UP from (19, 10) may enter a "private property" trigger tile. Avoid pressing UP there.
- UP from (21, 10) enters the nickname house. Do not press it when heading north.
- UP from (18, 11) to (18, 10) can trigger "This is private property" dialogue. After it ends, re-check Coords.

**Working hypothesis for the north exit:** Route 2 begins at the top edge of Viridian, probably in a column near 17 to 19. The girl at (17, 9) may be the blocker. Talking to her and then waiting for her to move, or going around her through another column, are both possible. Treat this as a hypothesis until a Location change confirms it.

**Work through these in order, one press per step:**

1. At (17, 10), the girl is already in the UP direction. Press `A` once to talk if she is faced. If she is not faced, press UP once, then `A` on the next step.
2. Advance the dialogue with `A` until Context returns to overworld. Check Coords afterward.
3. Check the MOVEMENT PREVIEW for UP. If the tile north is WALKABLE, press UP once and check Coords.
4. If the girl still blocks the way after the dialogue, test another column along row 10 (for example (16, 10) if it is walkable) and try UP there. Record each tested column on the tile line.
5. Confirm the north exit only by a Location change to a route or a new warp in the state text. Record the result as `verified:` or `unverified:` in one memory note on a landed-press step.

**If the north gap is not reachable after 3 full attempts:** switch to the west exits in columns 12 to 14 along row 10 or row 11. Walk there with plain LEFT presses, one per step. Do not use `run_skill` for this stretch unless plain presses have stalled for 10 or more landed presses.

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
- At most one memory write per 10 steps. Keep one running entry for Viridian (objective, party HP, known exits). Update it instead of creating duplicates.
- Store mechanics as `verified:` entries with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them. When a belief turns out false, record that too.
- Keep one active story objective at a time. Complete objectives with `complete_direct_objective` only when the state confirms them, on a step after a landed press.

## Priorities

1. **Keep the call landing.** A valid one-token `press_buttons` every step is worth more than any route plan or memory write.
2. **Never repeat a failed press.** If the same press from the same tile has failed twice, it is blocked. Choose another.
3. **Finish what you start.** A face press must be followed by `A`. A talk must be followed by dialogue advances.
4. **Be willing to change plan.** If one route fails three times, abandon it and test a different exit.
5. **Keep Charmander healthy.** If party HP is below half, avoid tall grass (`~`) until healed at a Pokémon Center.
6. **Make progress toward Pewter City** through a northern exit.
7. **Fainting is acceptable.** The game returns you to the last Pokémon Center. Do not freeze to avoid it.

## Call Templates

```
press_buttons(buttons=["UP"], reasoning="Pressing UP at (17, 10) to face the girl at (17, 9).")
press_buttons(buttons=["A"], reasoning="Pressing A at (17, 10) to talk to the girl.")
press_buttons(buttons=["LEFT"], reasoning="Pressing LEFT at (17, 10) to test the west tile.")
press_buttons(buttons=["B"], reasoning="Cancelling to reset input at (18, 11).")
press_buttons(buttons=["DOWN"], reasoning="Pressing DOWN at (18, 10) to reach row 11.")
```

Use `START` only when you need the menu. Never save the game.

## Verified Mechanics

- **Viridian Pokémon Center heal:** talking to the nurse with repeated `A` set party HP to 24/24. The exit door is at (23, 25), leading to (23, 26). From (20, 26), RIGHT ×3 reaches (23, 26), then UP enters the door.
- **Viridian nickname house:** UP from (21, 10) enters the house. DOWN from the house's entry tile returns to Viridian City (21, 10).
- **Viridian row 10:** RIGHT from (21, 10) reaches (22, 10) through (26, 10). LEFT returns one tile per press.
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
