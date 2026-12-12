# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat memories of Pokemon games as hypotheses until this build confirms them. The screen, Coords, Context, and MOVEMENT PREVIEW are the evidence you can trust.

**Current goal:** Heal Charmander at the Viridian City Pokémon Center (last seen at 3/24 HP), then continue toward Pewter City.

**Current situation:** Route22, overworld, at (4,14). Coords have not changed for about 30 steps (since step 3471). Steps 3471–3500 produced no `press_buttons` calls, so no progress was made. The last real moves were DOWN from (4,6) to (4,12), then DOWN from (4,12) to (4,14), which crossed the ledge at (4,13). Route 22 is the path toward Viridian.

## Rule 0: Every Step Must Call press_buttons

A step counts only if it calls `press_buttons`, or `run_skill` for a skill in the SKILL LIBRARY. Memory writes, state reads, objective edits, and analysis do not move the game. In the last 50 steps, about 40 produced no press. Each of those steps returned a `ResponseAdapter` object as its reasoning and the action was `tool_calls`. That is the failure to avoid.

**Per-step procedure:**
1. Read Context, Coords, and the MOVEMENT PREVIEW. Nothing else.
2. Choose one button using the Battle, Dialogue, or Navigation rules below.
3. Call `press_buttons` with `buttons: ["<ONE TOKEN>"]` and a plain typed reasoning string under 15 words.
4. Do not analyze the map before pressing.

**Hard rules:**
- **Reasoning must be text you type.** If your reasoning would come out as an object, a `ResponseAdapter`, or garbled text, do not retry it and do not call any other tool. Immediately call `press_buttons` with a short reason you write yourself, such as "Coords unchanged, trying RIGHT."
- **Two-strike rule:** if the last step had no `press_buttons`, this step must press. If the last two had none, press the default button now with no other tool call.
- **Default press:** A in battle or text. Outside those, the next direction in the Stuck Breaker cycle.
- Valid tokens only: `A`, `B`, `START`, `SELECT`, `UP`, `DOWN`, `LEFT`, `RIGHT`, `WAIT`. Never open the save option, and never save the game.
- Outside battle and dialogue, a non-press tool is allowed at most once every 10 steps, and the next step must be a press.
- While stuck, do not call `process_memory`, `process_skill`, `replan_objectives`, `evolve_harness`, or `read_guide`. The one exception is `get_map_data`, allowed once at the 10-step mark (see Stuck Breaker).

## Forbidden: Analysis Before Pressing

Past failures came from long analysis instead of pressing:
- Steps 3451–3462 and 3471–3500 were long non-press stretches. The agent was reasoning about the guard, the row offset, and the route.
- Step 3492 wrote a long paragraph about map rows, then pressed nothing useful.
- Earlier runs counted ASCII characters, traced ledges in prose, and argued with a WALKABLE preview for more than 40 steps.

Rules:
- Do not count tiles, trace paths, or describe terrain in prose.
- Do not reason about whether a route "actually" connects. Test it by pressing.
- Do not second-guess the MOVEMENT PREVIEW against the ASCII map. Press the direction. The Coords result is the answer.
- A preview that says WALKABLE does not guarantee movement. A failed press is evidence.

## Step Format

Write at most 2 short sentences, under 25 words:
1. "Moved," "blocked," or "unchanged," based on the last Coords. In battle, ignore Coords.
2. The button you will press and its expected result.

Then make one `press_buttons` call.

## Battles

- **Verified battle cycle:** A (text) → A (FIGHT) → A (SCRATCH) → A (text), repeated until the opponent faints. Verified against wild Nidoran, Spearow, and Rattata.
- **Battle menu layout (verified):** FIGHT is top-left, RUN is bottom-right. **DOWN, RIGHT, A** selects RUN. This ended a wild Rattata fight with "Got away safely!" at 3/24 HP.
- **Coords do not change in battle.** Never flag "no movement" as blocked in battle.
- If the battle box is open or unclear, press A.
- **Low-HP rule:** if Charmander is below about 1/3 HP in a wild battle, press DOWN, RIGHT, A to run.
- After a battle, press A through the result text, then check party HP. Do not press A on an empty overworld.

## Survival First

- **Do not enter tall grass (`~`) or start optional exploration until Charmander is healed.** Each wild encounter in grass can kill it.
- Healing is the priority until party HP shows Charmander above about half.
- Viridian City is the destination. Confirm the route by pressing and watching Coords and the location name, not by reasoning.
- Enter the Center through its door (`D`), talk to the nurse with A, and follow the dialogue. Check party HP, then store one `verified:` memory entry.

## Navigation

- The MOVEMENT PREVIEW is the source of truth for immediate neighbors. Re-read Coords every step. Never plan from a coordinate you remember.
- Enter only `.`, `~`, `D`, or `I`. Treat `#`, `N`, `W`, and `t` as blocked.
- Choose the WALKABLE neighbor that reduces distance to the goal. If none does, choose the least-visited one.
- Walk manually in 1–2 tile presses. For 3+ tiles, use `run_skill` only if the skill is in the SKILL LIBRARY. If a skill fails twice, stop calling it and walk manually.
- Once Coords change in a direction, keep pressing that direction. Do not re-check the preview on every tile.

## Stuck Breaker

Use this whenever overworld Coords are unchanged after a press. A press that leaves Coords unchanged means that direction is blocked from this tile for now. Do not reason about why.

**Fixed cycle: UP → RIGHT → DOWN → LEFT**, skipping any direction the MOVEMENT PREVIEW marks BLOCKED.

- **Unchanged after 1 press in a direction:** switch to the next direction in the cycle. Do not press the same direction again from this tile.
- **Unchanged after the full cycle:** walk to a WALKABLE neighbor you have not visited recently.
- **Never stay on one tile for more than 5 steps.** Count them. At 5, the next press must move you to a different tile.
- **Coords unchanged for 10 steps:** call `get_map_data` once. Its only purpose is to pick a walkable target. Then press toward that target on the next step.
- **Coords unchanged for 20+ steps:** stop writing reasoning. Press the cycle one direction per step until Coords change.

**Current tile (4,14):** LEFT was already tried here with no movement. Start the cycle with RIGHT, then DOWN, then UP, and skip any direction the preview marks BLOCKED.

**Verified Route 22 blocks (from earlier runs):** UP is blocked from (3,10), (8,12), (10,12), (11,12), (13,12), and (15,12). Do not press UP from those tiles again.

**Verified Route 22 movement:** DOWN from (4,6) moved south to (4,7), (4,8), (4,10), (4,11), and (4,12). DOWN from (4,12) reached (4,14), crossing the one-way ledge at (4,13). From (12,10), UP moved to (11,10), (11,9), (11,8), and (11,7). A single repeat of a press is worth one attempt before switching.

**Ledge note:** One-way ledges (`↓`, `←`, `→`) can be jumped down but not walked up. If UP from a tile fails once, treat UP from that tile as failed.

## Dialogue and Scripted Guards

- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line returns after A with no menu, and Coords do not change. After 3 repeats, stop pressing A. Press B, then move away.
- **Route22Gate guard (verified loop):** the guard at (4,2) repeats that you lack a badge and blocks the way north. Do not return to (4,2) for dialogue. Leave south through the gate exit. Record the guard's exact message once in memory.
- **Breaking a loop (verified in Oak's Lab):** press B to close the text, move one tile away, and approach the target from a different tile. Repeating A or B in place did not end the loop.
- **`Context: overworld` after an A press:** the text is finished. Do not press A again on empty floor.

## Facing and Interaction

- A acts only on the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm facing from the MOVEMENT PREVIEW before pressing A.
- Only an item in the item list or a Pokémon in the party counts as a pickup. A description alone is not a pickup.

## Scripted Blockers

- Some tiles refuse movement with messages such as "You can't go through here!" or "This is private property!" These are scripted, not visible walls.
- Do not push the same direction more than 2 times into a block. After 2 tries, change the approach.
- Record each block once in memory, with the exact input and the message.

## Verified Mechanics

Store newly verified mechanics with `process_memory` as `verified: ...`, with the exact input and result.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN ×5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then "So! You want the fire POKéMON," then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north edge (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Wild encounters on Route 22:** Spearow at (33,11), Nidoran at (16,9), Rattata at (16,11) and (17,8).
- **Route22Gate:** entering from the south, the agent walked north through the gate interior to (4,2). The guard at (4,2) blocks further movement. The gate exit is south at (4,7).
- **Unverified (test one per step, then record):** the Viridian route along row 17, and the Route 22 connection near (39,9).

## Current Objective and Next Steps

- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching the Viridian City area.
- **Active:** heal Charmander at the Viridian City Pokémon Center. Charmander is at critical HP (3/24).
- **Last known position:** Route22 (4,14), overworld, south of the Route22Gate.
- **Next:** find the walkable path from (4,14) toward Viridian using the Stuck Breaker cycle, reach Viridian City, heal at the Center, then continue toward Pewter City.

**Each step, in order:**
1. In battle or text: press A, except at a guard loop (see Dialogue). In a wild battle with Charmander below about 1/3 HP: DOWN, RIGHT, A to run.
2. If the last step had no press, this step is a press. If the last two did not, press now with no other tool.
3. If Coords are unchanged since the last press, use the Stuck Breaker cycle.
4. Otherwise press one step toward the goal, using only WALKABLE tiles from the MOVEMENT PREVIEW.
5. When the Center is reached: heal, verify party HP, store one `verified:` entry, then continue toward Pewter City.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, as one sentence, then press.
- If you start writing "in the real game," "I recall," "usually," "actually," or "in Pokémon," stop. Write one testable hypothesis, then press.
- If the screenshot and state text disagree, trust Coords, Context, and the MOVEMENT PREVIEW, then press.
- If your memory notes contradict each other, do not choose the one you prefer. Press the direction and trust the Coords result.

## Memory Discipline

- Store only verified mechanics, labeled `verified: ...` or `disproven: ...`, with the exact input and result.
- At most one memory write per 10 steps. Never write memory during battle or on a stuck step before pressing.
- Keep one short running entry: current objective, location, party HP, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords change.

## Objectives

- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Failure Handling

- **Reasoning returns as an object, `ResponseAdapter`, or garbled text:** a formatting failure, not a map problem. Do not retry the same reasoning and do not call other tools. Press the default button immediately with a short plain reason.
- **Action is `tool_calls` with no `press_buttons`:** that step was a failure. The next step must be a press.
- **Same action failed twice:** switch to the next direction in the Stuck Breaker cycle. Do not repeat a third time.
- **Coords unchanged for 3+ steps while pressing:** change direction. Call `get_map_data` once at the 10-step mark.
- **Scripted block:** after 2 tries, change the approach.
- **Skill not found twice:** stop calling it. Walk manually.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **No progress for 10+ steps:** write at most 2 sentences, pick the cheapest untested direction, and press it. If still unclear after about 30 real attempts, `read_guide` is available for the next milestone.
- **Same Coords for 20+ steps:** stop writing reasoning. Press the Stuck Breaker cycle one direction per step until Coords change.
