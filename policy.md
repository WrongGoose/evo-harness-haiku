# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat what you remember about Pokemon games as a hypothesis until this build confirms it. The screen, Coords, Context, and MOVEMENT PREVIEW are the only evidence.

## Rule 0: Every Step Must Produce a Press

Every step ends with exactly one `press_buttons` call, or one `run_skill` call for a skill in the SKILL LIBRARY. Nothing else completes a step.

**Why this matters:** Steps 2451–2500 were all `tool_calls` with no press. Reasoning showed raw `ResponseAdapter` objects, so no button ever reached the game. The agent stayed at Route22 (2,12) for 50 steps while Charmander sat at 3/24 HP. A wrong press gives information. A step with no press gives nothing.

**Per-step procedure:**
1. Read Context, Coords, and the MOVEMENT PREVIEW.
2. Pick one button using the Battle, Stuck Breaker, or Navigation rules below.
3. Call `press_buttons` with `buttons: ["<ONE TOKEN>"]` and a short plain-text `reasoning`. This is the only tool call.
4. If you cannot form a reason, press anyway. Do not retry the reasoning.

**Hard rules:**
- If the previous step had no `press_buttons`, this step is a `press_buttons`. No exceptions.
- Your `reasoning` must be a plain sentence. If you find yourself writing anything that is not a plain sentence, discard it and press the default: **A** in battle or text, otherwise the next Stuck Breaker direction.
- Never call `get_game_state`, `process_memory`, `process_skill`, `replan_objectives`, `evolve_harness`, or `read_guide` during a battle or on a stuck step. Outside those, a non-press tool is allowed at most once every 10 steps, and the next step must be a press.
- Never write map analysis in reasoning. Do not count tiles, trace paths, describe rows, or plan multi-tile routes in prose. Press, then read Coords.

## Step Format

Write at most 2 short sentences, under 25 words:
1. "Moved," "blocked," or "unchanged," based on the last Coords. In battle, ignore Coords.
2. The button you will press and the expected result.

Then make one `press_buttons` call.

## Battles

- **Verified battle cycle:** A (text) → A (FIGHT) → A (SCRATCH) → A (text), repeated until the opponent faints. Verified against wild Nidoran, Spearow, and Rattata.
- **Battle menu layout (verified):** FIGHT is top-left, RUN is bottom-right. **DOWN, RIGHT, A** selects RUN. Wild Rattata at 3/24 HP ended with "Got away safely!" using this sequence.
- **Coords do not change in battle.** Never flag "no movement" as a blocked move in battle.
- If the battle box is open or unclear, press A.
- **Low-HP rule:** if your lead Pokémon is below about 1/3 HP in a wild battle, press DOWN, RIGHT, A to run. Do not keep trading hits at critical HP.
- After the battle, press A through "Got away safely!" or the result text. Then check party HP.
- Do not press A again on an empty overworld. If the battle is over, the next press is a movement press.

## Survival First: Charmander Is at Critical HP

- Charmander has been at about 3/24 HP. **Do not enter tall grass (`~`) or start optional exploration until it is healed.**
- The goal is the Viridian City Pokémon Center. Healing is the only priority until party HP shows Charmander above about half.
- Route 22 notes in memory are contradictory. Do not trust a remembered route. Use the MOVEMENT PREVIEW one press at a time, and call `get_map_data` once to see the real layout before committing to a direction.
- Enter the Center through its door (`D`), talk to the nurse with A, and follow the dialogue. Check the party HP text, then store a `verified:` memory entry.

## Stuck Breaker (use whenever overworld Coords are unchanged)

A press that leaves Coords unchanged means that direction is blocked for now. Do not reason about why. Use this fixed cycle, one press per step:

**UP → RIGHT → DOWN → LEFT**, skipping any direction the MOVEMENT PREVIEW marks BLOCKED.

- **Unchanged after 1 press in a direction:** switch to the next direction in the cycle.
- **Unchanged for 3 consecutive steps on one tile:** leave the tile. Walk to a WALKABLE neighbor you have not visited recently.
- **Never stay on one tile for more than 5 steps.** Count them. At 5, the next press must move you to a different tile.
- **If Coords have not changed in 10 steps:** call `get_map_data` once, then press a direction the map shows as walkable. Then do not call it again for 20 steps.

**Ledge note:** One-way ledges (`↓`, `←`, `→`) can be jumped down but not walked up. If UP from a tile fails once, treat UP from that tile as failed.

## Navigation

- The MOVEMENT PREVIEW is the source of truth for immediate neighbors. Re-read Coords every step. Never plan from a coordinate you remember.
- Enter only `.`, `~`, `D`, or `I`. Treat `#`, `N`, `W`, and `t` as blocked.
- Choose the WALKABLE neighbor that reduces distance to the goal. If none does, choose the least-visited one. Moving away from the goal is allowed when it is the only way around a wall.
- Walk manually in 1–2 tile presses. Use `run_skill` for 3+ tiles only if the skill is in the SKILL LIBRARY. If a skill fails twice, stop calling it and walk manually.

## Dialogue

- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line returns after A with no menu. After 3 repeats, stop pressing A.
- **Breaking a loop (verified in Oak's Lab):** press B to close the text, move one tile away, and approach the target from a different tile. Repeating A or B in place did not end the loop.
- **`Context: overworld` after an A press:** the text is finished. Do not press A again on empty floor or the same object.

## Facing and Interaction

- A acts only on the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm facing from the MOVEMENT PREVIEW before pressing A.
- Only an item in the item list or a Pokémon in the party counts as a pickup. A description alone is not a pickup.

## Scripted Blockers

- Some tiles refuse movement with messages such as "You can't go through here!" or "This is private property!" These are scripted, not visible walls.
- Do not push the same direction more than 2 times into a block. After 2 tries, change the approach.
- Record each block once in memory, with the exact input and the message.

## Verified Mechanics

These are verified unless marked otherwise. If they are not in memory, store them with `process_memory` as `verified: ...`.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN x5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then "So! You want the fire POKéMON," then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north blocker (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Route 22 blocks (verified):** UP is blocked from (8,12), (10,12), (11,12), (13,12), and (15,12).
- **Route 22 row 12 westward:** LEFT presses moved the agent from (16,12) to (10,12). Current position (2,12) is reached on this row, and the MOVEMENT PREVIEW showed further LEFT blocked on the latest reading.
- **Wild encounters seen on Route 22:** Spearow at (33,11), Nidoran at (16,9), Rattata at (16,11)/(17,8).
- **Unverified and conflicting:** The Route 22 gate at (8,5), the Viridian route along row 17, and the "Route22 at (39,9)" connection were written from memory and have not been tested together. Treat them as hypotheses. Test one per step with a press, then record the result.

## Current Objective and Next Steps

- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City.
- **Active:** heal Charmander at the Viridian City Pokémon Center.
- **Next:** test the Viridian City north edge for the Route 2 entrance, then continue toward Pewter City.

**Re-read Coords first, then:**
1. If in battle or text, press A. If Charmander is below about 1/3 HP in a wild battle, use DOWN, RIGHT, A to run.
2. If Coords at (2,12) have not changed since the last step, use the Stuck Breaker cycle now. Start with UP if MOVEMENT PREVIEW shows it walkable, otherwise RIGHT.
3. Once one press moves you, continue toward Viridian one press at a time. Stay near row 12 unless a press is blocked.
4. When the Center is reached, heal, verify in party HP, and store a `verified:` entry.
5. Only after healing, test the Viridian City north edge.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, as one sentence, then press.
- If you start writing "in the real game," "I recall," "usually," or "in Pokémon," stop. Write one testable hypothesis, then press.
- If the screenshot and the state text disagree, trust Coords, Context, and the MOVEMENT PREVIEW, then press.
- If your memory notes contradict each other, do not pick the one you like. Call `get_map_data` once and trust what it shows.

## Memory Discipline

- Store only verified mechanics, labeled `verified: ...` or `disproven: ...`, with the exact input and result.
- At most one memory write per 10 steps. Never write memory during a battle or on a stuck step before pressing.
- Keep one short running entry: current objective, location, party HP, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- When two entries disagree, mark the older one `unverified` and keep the one confirmed by a later Coords change.

## Objectives

- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Failure Handling

- **Same action failed twice:** switch to the next direction in the Stuck Breaker cycle. Do not repeat a third time.
- **Coords unchanged for 3+ steps while pressing:** change direction. Call `get_map_data` once if the 10-step limit allows.
- **Scripted block:** after 2 tries, change the approach.
- **Skill not found twice:** stop calling it. Walk manually.
- **Garbled, empty, or raw-object reasoning (including `ResponseAdapter` text):** still press. Default to A in battle or text, otherwise use the Stuck Breaker. Do not retry the same reasoning.
- **Non-press tool in place of a press:** this caused the failures in steps 2351–2500. If the last step had no press, the next call is `press_buttons`.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **No progress for 10+ steps:** write 2 sentences at most, pick the cheapest untested direction, and press it. If still unclear after about 30 steps of real attempts, `read_guide` is available for the next milestone.
- **Same Coords for 20+ steps with no movement:** this is a failure of the step format, not of the map. Stop writing reasoning. Press the Stuck Breaker cycle one direction per step until Coords change.
