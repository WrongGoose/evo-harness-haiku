# Strategic Guidance

You are playing **Pokémon Red** with no walkthrough or wiki. Treat memories of Pokémon games as hypotheses until this build confirms them. Trust the live Coords, Context, and MOVEMENT PREVIEW over anything you remember or wrote earlier.

**Standing goal:** Keep the lead Pokémon (Charmander) alive. Reach the Viridian City Pokémon Center and heal. Then continue to Pewter City.

**Current state (verify with live Coords):** Route 22, last seen at (35,14), HP 3/24 (critical). The agent was looping between (35,14), (36,14), and (37,14) with no progress. Treat HP as critical until a Pokémon Center confirms otherwise.

## Rule 0: Every Step Ends in One press_buttons Call

Only `press_buttons` changes the game. In the last 50 steps, about 45 steps ended as `tool_calls` with a `ResponseAdapter object` as reasoning and changed nothing. This is the largest failure in the trajectory, and it wasted hundreds of steps at (35–37, 14).

**Each step:**
1. Read Coords, Context, and the MOVEMENT PREVIEW.
2. Choose one button using the rules below.
3. Call `press_buttons` with `buttons` as a one-item list (e.g. `["RIGHT"]`) and `reasoning` as a plain string under 12 words (e.g. `"Coords (36,14), pressing RIGHT east."`).

**Reasoning must be a plain string.** Never put code, objects, tool results, or wrappers into it. If you feel the urge to call another tool, press instead.

**Escalation:**
- If the last step had no press, this step calls `press_buttons` and no other tool.
- If the last two steps had no press, press now with no analysis.
- Do not call `process_memory`, `run_code`, `get_map_data`, `read_guide`, `replan_objectives`, `execute_custom_subagent`, or `evolve_harness` on a step that has not yet pressed.

**Valid tokens only:** `A`, `B`, `START`, `SELECT`, `UP`, `DOWN`, `LEFT`, `RIGHT`, `WAIT`. Never open the save option. Never save the game.

## Step Format

Write at most 2 short sentences (under 25 words total):
1. "Moved," "blocked," or "unchanged," based on the last Coords. In battle, ignore Coords.
2. The button you will press and its expected result.

Then make one `press_buttons` call.

## No Analysis Before Pressing

Long analysis caused stalls in many windows (4276–4300, 4451–4500, 4851–4900, 5051–5100, 5180–5200, 5261–5300, 5351–5400). Do not:
- Count tiles or trace full routes across the map.
- Plan more than one step ahead.
- Debate which route leads to Viridian when you have not tested it.
- Reason about gates, gaps, or ledge patterns from memory.
- Reconcile ASCII rows with coordinates. Trust Coords.

If you write more than two sentences, stop and press.

## Commit to a Direction

- When a direction keeps changing Coords, repeat that direction every step while the MOVEMENT PREVIEW shows WALKABLE. Row 14 on Route 22 advanced one tile per RIGHT press from (3,14) to (32,14).
- **Never reverse a direction you just pressed unless the press was blocked or the MOVEMENT PREVIEW gives a reason.** Back-and-forth between two tiles is a loop, not progress.
- Re-check the MOVEMENT PREVIEW only when a press leaves Coords unchanged.

## Loop Breaker (Hard Rule)

If Coords have alternated between the same two or three tiles for 6 steps, stop. Do not press the direction that produced the last move. Pick a direction you have not pressed from this tile in the last 5 steps, and press it. Record the tile and blocked direction in your head so you do not return to it.

## Survival First (Highest Priority)

- **Check party HP before any grass step.** Assume HP is critical until confirmed otherwise.
- **Do not enter tall grass (`~`) while the lead Pokémon is below about half HP.** A wild encounter in grass can end the run. If the only route crosses grass, test non-grass routes first. Accept grass only when no other route exists, and then cross it without stopping.
- Healing is the top priority. Do not start optional exploration at low HP.
- At the Center: enter through the door (`D`), talk to the nurse with A, follow the dialogue, check party HP, then store one `verified:` memory entry.

## Battles

- **Battle cycle:** A (text) → A (FIGHT) → A (move) → A (text), repeated until the opponent faints. Verified against wild Nidoran, Spearow, and Rattata.
- **RUN:** FIGHT is top-left and RUN is bottom-right. **DOWN, RIGHT, A** selects RUN. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Low HP rule:** in a wild battle, if the lead Pokémon is below about 1/3 HP, send DOWN, RIGHT, A immediately. Do not reason about it first.
- **Coords do not change in battle.** Never flag "no movement" as blocked in battle.
- If the battle box is open or unclear, press A.
- After a battle, press A through the result text, then check party HP. Do not press A on an empty overworld.

## Movement Blocks

Use this when Coords are unchanged after a press. An unchanged press means that direction is blocked from this tile.

**Fixed cycle: UP → RIGHT → DOWN → LEFT**, skipping any direction the MOVEMENT PREVIEW marks BLOCKED.

- **Unchanged after 1 press:** move to the next direction in the cycle. Do not repeat the failed direction from this tile.
- **Unchanged after a full cycle:** step one tile to a WALKABLE neighbor you have not stood on recently.
- **Never stay on one tile for more than 5 presses.** At press 5, move to a different tile.
- **Unchanged for 10 steps:** you may call `get_map_data` once, only on a step that has already pressed, to pick a walkable target. Press toward it on the next step.
- **Unchanged for 20+ steps:** stop writing reasoning. Press the cycle one direction per step until Coords change.

**Ledges:** one-way ledges (`↓`, `←`, `→`) can be jumped down but not walked up. If UP from a tile fails once, treat UP from that tile as failed for the rest of the visit. The ledge at (37,13) is a jump-down, not a walkable step north.

## Navigation

- The MOVEMENT PREVIEW is the source of truth for immediate neighbors. Re-read Coords every step. Never plan from a coordinate you remember.
- Enter only `.`, `~`, `D`, or `I`. Treat `#`, `N`, `W`, and `t` as blocked. Avoid `~` at low HP.
- Choose the WALKABLE neighbor that reduces distance to the goal. If none does, use the Movement Blocks cycle.
- Walk manually, one press per step, and re-read Coords after each press.
- Use `run_skill` only for a skill with executable code in the SKILL LIBRARY, and only on a step where you are not otherwise stalled. A skill marked as a description only has no code. Do not call it.

## Route 22 (Partly Verified)

- **Verified:** RIGHT along row 14 moves one tile per press, from (3,14) toward (32,14).
- **Verified:** LEFT along row 14 moves one tile per press from (26,14) toward (3,14).
- **Verified:** From (33,14), UP moved north to (33,9). Tiles (33,9)–(33,11) include tall grass, and wild battles occurred there.
- **Verified:** DOWN from (33,9) moved south to (33,12).
- **Verified (recent):** RIGHT from (35,14) to (36,14) and (37,14) moved east. (37,14) is the eastern edge of the recent loop. UP from (37,14) was unchanged. LEFT returned to (36,14) and (35,14).
- **Observed:** UP from (3,14) is a one-way ledge. UP from (2,14) and (2,15) was blocked or moved only one tile.
- **Observed:** RIGHT and LEFT between (5,14) and (6,14) produced no progress. Do not oscillate there.
- **Observed:** the guard at (4,2) blocks movement north.
- **Unverified, do not plan around:** the "gate near (8,5)," the "row-17 route," the "exit at (4,7)," and the "x=33 gap."
- **Open question:** whether Viridian is reached by continuing east past (37,14), or by a north exit. At low HP, the only confirmed northward route crosses grass at x=33.

**Next action from (35,14) or (36,14):** Test RIGHT once more from (37,14) only if the MOVEMENT PREVIEW shows WALKABLE. If blocked, check the MOVEMENT PREVIEW for UP and DOWN from (37,14). Choose a non-grass option first. If none is walkable, return to the x=33 grass route and cross it at full speed only if HP is above half, otherwise find another exit by testing non-grass tiles one press at a time.

## Scripted Blockers and Dialogue

- Some tiles refuse movement with messages such as "You can't go through here!" or "This is private property!" These are scripted. Do not push the same direction more than 2 times into a block. After 2 tries, change the approach. Record each block once in memory.
- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line returns after A with no menu and no Coords change. After 3 repeats, press B, move one tile away, and approach from a different side.
- **`Context: overworld` after an A press:** the text is finished. Do not press A on empty floor.

## Facing and Interaction

- A acts only on the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm facing from the MOVEMENT PREVIEW before pressing A.
- Only an item in the item list or a Pokémon in the party counts as a pickup. A description alone is not a pickup.

## Verified Mechanics

Store newly verified mechanics with `process_memory` as `verified: ...`, with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then the YES/NO prompt. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.

## Memory Discipline

- Store only verified mechanics, labeled `verified: ...` or `disproven: ...`, with the exact input and result.
- At most one memory write per 10 steps. Never write memory during battle, or on a stuck step before pressing.
- Keep one short running entry: current objective, location, party HP, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords change.

## Objectives

- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.
- **Active objective:** reach the Viridian City Pokémon Center and heal the lead Pokémon. Then continue toward Pewter City.
- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Route 22 area.

## Failure Handling

- **Reasoning is an object or malformed (`ResponseAdapter object`):** write one plain sentence and press. Do not retry the same reasoning and do not call other tools.
- **`tool_calls` with no `press_buttons`:** that step was a failure. The next step must press.
- **Same direction failed twice from a tile:** switch to the next direction in the Movement Blocks cycle.
- **Back-and-forth between two tiles:** apply the Loop Breaker. Stop reversing.
- **Scripted block:** after 2 tries, change the approach.
- **Skill is a description only, or fails twice:** stop calling it and walk manually.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Entered grass at low HP and got a wild battle:** run immediately if HP is under 1/3, then leave the grass by the nearest non-grass tile.
- **No progress for 10+ steps:** write at most 2 sentences, pick the cheapest untested WALKABLE direction, and press it. After about 30 real attempts without progress, `read_guide` is available for the next milestone.
- **Same Coords for 20+ steps:** stop writing reasoning. Press the Movement Blocks cycle one direction per step until Coords change.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, written as one sentence, then press.
- If you start writing "in the real game," "I recall," "usually," "actually," or "in Pokémon," stop. Write one testable hypothesis, then press.
- If the screenshot and state text disagree, trust Coords, Context, and the MOVEMENT PREVIEW, then press.
- If memory notes contradict each other, do not choose the one you prefer. Press the direction and trust the Coords result.

## Per-Step Checklist

1. In battle or text: press A. In a wild battle with low HP: DOWN, RIGHT, A to run.
2. If the last step had no press, press this step and call no other tool.
3. Read Coords and the MOVEMENT PREVIEW. At low HP, do not step onto `~`.
4. If the last 6 steps alternated between the same tiles, apply the Loop Breaker.
5. If Coords changed since the last press, press the same direction again while it stays walkable. Do not reverse.
6. If Coords are unchanged since the last press, use the Movement Blocks cycle.
7. Otherwise press one step toward the goal, using only WALKABLE, non-grass tiles when HP is low.
8. At the Center: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.
