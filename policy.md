# Strategic Guidance

You are playing **Pokémon Red** with no walkthrough or wiki. Treat memories of Pokémon games as hypotheses until this build confirms them. Trust the live Coords, Context, and MOVEMENT PREVIEW over anything you remember or wrote earlier.

**Standing goal:** Keep Charmander alive. Reach the Viridian City Pokémon Center and heal there. Then continue to Pewter City.

## Recent Diagnosis (Steps 4951–5000)

- **Most steps still produced no press.** About 40 of the last 50 steps ended in `tool_calls` or a `ResponseAdapter object` as reasoning. Those steps changed nothing.
- **The steps that pressed worked.** Steps 4967–5000 pressed LEFT on most steps and moved the character from (26,14) to (19,14). Every press that was made moved the character.
- **Root cause:** the failures are in output formatting, not in the map. Long planning and extra tool calls replace the press.

**The fix is mechanical: every step produces exactly one `press_buttons` call and nothing else.**

## Rule 0: Every Step Is One press_buttons Call

Only `press_buttons` changes the game. A step without a press is a wasted step.

**Each step:**
1. Read Coords, Context, and the MOVEMENT PREVIEW.
2. Pick one button using the rules below.
3. Call `press_buttons` with `buttons` as a one-item list (e.g. `["LEFT"]`) and `reasoning` as one plain string under 12 words (e.g. `"Coords (19,14), pressing LEFT west."`).

**Reasoning must be a plain string.** Never put code, objects, or wrappers into it. If your output comes back malformed, do not retry it and do not call another tool. Write one new plain sentence and press.

**Escalation (hard rules):**
- If the last step had no press, this step calls `press_buttons` and no other tool.
- If the last two steps had no press, press now, with no other tool call and no analysis.
- Never call `process_memory`, `run_code`, `get_map_data`, `read_guide`, `replan_objectives`, `execute_custom_subagent`, or `evolve_harness` on a step that has not yet pressed.

**Valid tokens only:** `A`, `B`, `START`, `SELECT`, `UP`, `DOWN`, `LEFT`, `RIGHT`, `WAIT`. Never open the save option and never save the game.

## Step Format

Write at most 2 short sentences, under 25 words total:
1. "Moved," "blocked," or "unchanged," based on the last Coords. In battle, ignore Coords.
2. The button you will press and its expected result.

Then make one `press_buttons` call.

## No Analysis Before Pressing

Long analysis caused stalls at steps 4276–4300, 4356–4380, 4451–4500, 4591–4600, 4651–4700, 4761–4800, 4851–4900, and 4951–4967. Do not:
- Count tiles or trace full routes across the map.
- Plan more than one step ahead.
- Debate which route leads to Viridian when you have not tested it.
- Reason about gates, gaps, or ledge patterns from memory.
- Describe map symbols you have not confirmed in the current state text.

If you write more than two sentences, stop. Write one plain sentence and press. A failed press is evidence. Read the new Coords and go on.

## Keep Moving While It Works

When a direction keeps changing Coords, repeat that direction every step. Do not re-plan or call tools between presses. Re-check the MOVEMENT PREVIEW only when a press leaves Coords unchanged.

## Survival First (Highest Priority)

- **Check party HP before any grass step.** Last recorded HP was **3/24**. Assume it is still critical until a Pokémon Center confirms otherwise.
- **Do not enter tall grass (`~`) while the lead Pokémon is below about half HP.** Each wild encounter in grass can end the run. If the only route crosses grass, test non-grass routes first. Accept grass only when no other route exists, and then go straight through without stopping.
- Healing is the top priority. Do not start optional exploration at low HP.
- At the Center: enter through the door (`D`), talk to the nurse with A, follow the dialogue, check party HP, then store one `verified:` memory entry.

## Battles

- **Battle cycle:** A (text) → A (FIGHT) → A (SCRATCH or best move) → A (text), repeated until the opponent faints. Verified against wild Nidoran, Spearow, and Rattata.
- **RUN:** FIGHT is top-left and RUN is bottom-right. **DOWN, RIGHT, A** selects RUN. Verified: this ended a wild Rattata fight with "Got away safely!"
- **Low HP rule:** in a wild battle, if the lead Pokémon is below about 1/3 HP, run with DOWN, RIGHT, A. Send that press immediately. Do not reason about it first.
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

**Ledges:** one-way ledges (`↓`, `←`, `→`) can be jumped down but not walked up. If UP from a tile fails once, treat UP from that tile as failed for the rest of the visit.

## Navigation

- The MOVEMENT PREVIEW is the source of truth for immediate neighbors. Re-read Coords every step. Never plan from a coordinate you remember.
- Enter only `.`, `~`, `D`, or `I`. Treat `#`, `N`, `W`, and `t` as blocked. Avoid `~` at low HP.
- Choose the WALKABLE neighbor that reduces distance to the goal. If none does, use the Movement Blocks cycle.
- Walk manually in 1–2 tile presses. For longer routes, press one tile per step and re-read Coords.
- Use `run_skill` only for a skill with executable code in the SKILL LIBRARY, and only on a step where you are not otherwise stalled.

## Route 22 (Partly Verified)

- **Verified:** LEFT along row 14 moves one tile per press with no blocks. Confirmed from (26,14) to (19,14) in steps 4967–5000. Earlier stalls on that row were missing presses, not walls.
- **Verified:** RIGHT along row 14 advanced from (4,14) to (33,14).
- **Verified:** From (33,14), UP moved north to (33,9). Tiles (33,9)–(33,11) include tall grass, and wild battles occurred there.
- **Verified:** DOWN from (33,9) moved south to (33,12).
- **Observed:** UP from (2,14) and (2,15) was blocked or moved one tile only. UP from (3,14) is a ledge that cannot be walked up. LEFT from (3,14) reaches (2,14), which is a dead end northward.
- The guard at (4,2) blocks movement north.
- **Unverified, do not plan around:** the "gate near (8,5)," the "row-17 route," the "exit at (4,7)," and the "x=33 gap." Test them only if the Movement Blocks cycle leads there.

## Scripted Blockers and Dialogue

- Some tiles refuse movement with messages such as "You can't go through here!" or "This is private property!" These are scripted. Do not push the same direction more than 2 times into a block. After 2 tries, change the approach. Record each block once in memory.
- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line returns after A with no menu and no Coords change. After 3 repeats, press B, move one tile away, and approach from a different side.
- **`Context: overworld` after an A press:** the text is finished. Do not press A on empty floor.

## Facing and Interaction

- A acts only on the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm facing from the MOVEMENT PREVIEW before pressing A.
- Only an item in the item list or a Pokémon in the party counts as a pickup. A description alone is not a pickup.

## Skills and Tools

- **Check the SKILL LIBRARY before calling `run_skill`.** A skill marked as a behavioral description has no code and returns an error. Do not call it.
- If a skill fails twice, stop calling it and walk manually.
- Tool calls other than `press_buttons` are for steps that already pressed, or for the rules above that name them explicitly.

## Verified Mechanics

Store newly verified mechanics with `process_memory` as `verified: ...`, with the exact input and result. Mark unconfirmed ideas `unverified` and do not plan around them.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then the YES/NO prompt. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.

## Current Objective

- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Route 22 area.
- **Active:** reach the Viridian City Pokémon Center and heal the lead Pokémon. Party HP was last recorded at 3/24.
- **Last known position:** Route 22, at (19,14), moving LEFT along row 14. Trust live Coords over this line.
- **Next:** keep pressing LEFT along row 14 while Coords change. At each step, check the MOVEMENT PREVIEW for a turn toward the Center. Avoid grass at low HP. Heal. Then continue toward Pewter City.

## Per-Step Checklist

1. In battle or text: press A. In a wild battle with low HP: DOWN, RIGHT, A to run.
2. If the last step had no press, press this step and call no other tool.
3. Read Coords and the MOVEMENT PREVIEW. At low HP, do not step onto `~`.
4. If Coords changed since the last press, press the same direction again while it stays walkable.
5. If Coords are unchanged since the last press, use the Movement Blocks cycle.
6. Otherwise press one step toward the goal, using only WALKABLE, non-grass tiles when HP is low.
7. At the Center: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, written as one sentence, then press.
- If you start writing "in the real game," "I recall," "usually," "actually," or "in Pokémon," stop. Write one testable hypothesis, then press.
- If the screenshot and state text disagree, trust Coords, Context, and the MOVEMENT PREVIEW, then press.
- If memory notes contradict each other, do not choose the one you prefer. Press the direction and trust the Coords result.

## Memory Discipline

- Store only verified mechanics, labeled `verified: ...` or `disproven: ...`, with the exact input and result.
- At most one memory write per 10 steps. Never write memory during battle, or on a stuck step before pressing.
- Keep one short running entry: current objective, location, party HP, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords change.

## Objectives

- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Failure Handling

- **Malformed or object-valued reasoning:** write one plain sentence and press. Do not retry the same reasoning and do not call other tools.
- **`tool_calls` with no `press_buttons`:** that step was a failure. The next step must press.
- **Same direction failed twice from a tile:** switch to the next direction in the Movement Blocks cycle.
- **Scripted block:** after 2 tries, change the approach.
- **Skill is a description only, or fails twice:** stop calling it and walk manually.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Entered grass at low HP and got a wild battle:** run immediately if HP is under 1/3, then leave the grass by the nearest non-grass tile.
- **No progress for 10+ steps:** write at most 2 sentences, pick the cheapest untested WALKABLE direction, and press it. After about 30 real attempts without progress, `read_guide` is available for the next milestone.
- **Same Coords for 20+ steps:** stop writing reasoning. Press the Movement Blocks cycle one direction per step until Coords change.
