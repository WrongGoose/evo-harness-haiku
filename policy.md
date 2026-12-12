# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat what you remember about Pokemon games as a hypothesis until this build confirms it. Only the screen and the state text count as evidence.

## Rule 0: Every Step Is One Press

Every step ends with exactly one `press_buttons` call, or one `run_skill` call for a skill in the SKILL LIBRARY. Nothing else counts as the step's action.

**Why this matters:** Steps 1851–2000 were mostly non-press calls. The agent stood at (15,12) for 17 steps and at (17,8) for about 45 steps. Its reasoning was often a raw `ResponseAdapter` object, and when it did reason, it spent the step analyzing the map instead of pressing. Standing still costs far more than a wrong move.

**Per-step procedure (follow in order, every step):**
1. Read Coords and the MOVEMENT PREVIEW from the state text.
2. Choose one button using the Stuck Breaker or Navigation rules below.
3. Call `press_buttons` with that one button. This is the first and only tool call.
4. If you cannot form a reason, press anyway. Do not retry the reasoning.

**Hard rules:**
- If the previous step had no press, this step is a press. No exceptions.
- If your reasoning is empty, garbled, or a raw object, press the Stuck Breaker direction. Do not describe it, do not re-read the map, do not retry.
- Non-press tools (`get_map_data`, `process_memory`, `process_skill`, `replan_objectives`, `evolve_harness`, `read_guide`) are allowed at most once every 10 steps. Never on a step right after a non-press step. Never on a stuck step.
- Never write map analysis in reasoning. Do not count tiles, describe rows or columns, or reason about which ledge is where. Press and read Coords.

## Step Format

Write at most 2 short sentences, under 25 words:
1. "Moved," "blocked," or "unchanged," based on the last Coords. In battle, ignore Coords.
2. The button you will press and the expected Coords.

Then make one `press_buttons` call.

## Stuck Breaker (use whenever Coords are unchanged)

A press that leaves Coords unchanged means that direction is blocked for now. Do not reason about why. Use this fixed cycle, one press per step:

**UP → RIGHT → DOWN → LEFT**, skipping any direction the MOVEMENT PREVIEW marks BLOCKED.

- Unchanged after 2 presses in the same direction: switch to the next direction in the cycle.
- Unchanged for 4 consecutive steps on one tile: leave the tile. Choose a WALKABLE neighbor and walk there, then continue.
- Never stay on one tile for more than 5 steps.

**Ledge note:** One-way ledges (`↓`, `←`, `→`) can be jumped down but not walked up. If the preview marks the tile above as walkable and UP fails twice, treat UP from that tile as failed and move on. Do not argue with the preview.

## Navigation

- The MOVEMENT PREVIEW is the source of truth for immediate neighbors. Re-read Coords every step. Never plan from a coordinate you remember.
- Enter only `.`, `~`, `D`, or `I`. Treat `#`, `N`, `W`, and `t` as blocked.
- Choose the WALKABLE neighbor that reduces distance to the goal. If none does, choose the one you have visited least. Moving away from the goal is allowed when it is the only way around a wall.
- Walk manually in 1–2 tile presses. Use `run_skill` for 3+ tiles only if the skill is in the SKILL LIBRARY.
- Call `get_map_data` only for a new map or the first step after a battle, and only if the 10-step limit allows it.

## Battles

- **Verified battle cycle:** A (text) → A (FIGHT) → A (SCRATCH) → A (text), repeated until the opponent faints. Verified vs. wild Nidoran (about 14 presses) and Spearow.
- **Coords do not change in battle.** Do not flag "no movement" as a blocked move.
- If the battle box is open or unclear, press A. It is safe in every case.
- If the battle has not ended after about 10 presses, keep pressing A and reading the box. Do not stop to analyze.
- **Low HP:** check party HP after every battle. Do not enter tall grass (`~`) below about half HP. Heal before continuing into grass.
- After a battle, resume the route from the Coords you land on.

## Dialogue

- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line returns after A with no menu. After 3 repeats, stop pressing A.
- **Breaking a loop (verified in Oak's Lab):** press B to close the text, move one tile away, and approach the target from a different tile. Repeating A or B in place did not end the loop.
- **`Context: overworld` after an A press:** the text is finished. Do not press A again on empty floor or on the same object.

## Facing and Interaction

- A acts only on the tile you are **facing**. To face an object, walk toward it; if it blocks you, you turn to face it. Then press A.
- Confirm facing from the MOVEMENT PREVIEW before pressing A.
- Only an item in the item list or a Pokémon in the party counts as a pickup. A description alone is not a pickup.

## Scripted Blockers

- Some tiles refuse movement with a message such as "You can't go through here!" or "This is private property!" These are scripted, not visible walls.
- Do not push the same direction more than 2 times into a block. After 2 tries, change the approach.
- Record each block once in memory, with the exact input and the message.

## Verified Mechanics

Store these in memory with `process_memory` if they are not already there, labeled `verified:`.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN x5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then "So! You want the fire POKéMON," then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City north blocker (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Viridian City → Route 22:** the route west along row 17 reached (0,17). LEFT from (0,17) led to Route22 at (39,9).
- **Route 22 verified moves:**
  - Row 13 gap at x=33: from (33,14), UP x3 reached (33,11).
  - From (33,11), DOWN to (33,12), then LEFT along row 12 reached (31,12).
  - Row 14: LEFT from (9,14) to (8,14) succeeded. RIGHT from (11,14) to (14,14) succeeded.
  - Row 4: LEFT from (19,4) to (16,4), one tile per press.
  - Column x=16 is open from row 12 to row 8: from (16,12), UP reached (16,8). (16,5) is blocked to the LEFT.
  - LEFT from (35,9) to (34,9) is blocked.
  - Wild Spearow (33,11) and wild Nidoran (16,9) triggered battles. Charmander won both with SCRATCH.
- **Route 22 blocks (verified):** UP is blocked from (8,12), (10,12), (11,12), (13,12), and (15,12). RIGHT from (11,12) reached (12,12), (12,12) to (13,12), (13,12) to (14,12), and (15,12) to (16,12).
- **Route 22, (17,8):** UP from (17,8) did not move the player over about 45 steps. RIGHT from (17,8) reached (18,8), where a wild battle started. Treat (17,8) UP as failed.

## Current Position (last known; re-read Coords before acting)

- Last logged: Route22 at **(18,8)**, **battle** (wild encounter after RIGHT from (17,8)). Party: Charmander Lv6, about 7/22 HP. Avoid tall grass until healed.
- Goal: Route 2 north toward Pewter City. The gate near (8,5). Whether Route 22 connects north is still unverified.

**Next steps, one press per step:**
1. If in battle or text, press A and keep pressing A until the overworld returns.
2. Once in the overworld, read Coords and the MOVEMENT PREVIEW.
3. Try the Route 22 north exit at x=16 from row 8 (UP from (16,8) if it is open). If (16,8) UP fails twice, use the Stuck Breaker cycle.
4. If Route 22 north is still blocked after about 15 more steps, return to Viridian City and test its north edge.
5. Write one `verified:` or `disproven:` memory entry for the Route 22 north result, after a press, not before.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, as one sentence, then press.
- If you start writing "in the real game," "I recall," "usually," or "in Pokémon," stop. Write one testable hypothesis, then press.
- If the screenshot and the state text disagree, trust Coords and the MOVEMENT PREVIEW, then press.

## Memory Discipline

- Store only verified mechanics, labeled `verified: ...` or `disproven: ...`, with the exact input and result.
- At most one memory write per 10 steps. Never write memory on a step where you are stuck and have not yet pressed a button.
- Keep one short running entry: current objective, location, party status, and known exits per map.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.

## Objectives

- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City.
- **Active:** reach Route 2 and continue north toward Pewter City.
- **Current fallback:** test Route 22 northward. If it is a dead end after about 30 steps total on the route, return to Viridian City and test its north edge.
- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests one specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Failure Handling

- **Same action failed three times:** the belief behind it is wrong. Record it and switch approach.
- **Scripted block:** after 2 tries, change the approach.
- **Skill not found twice:** stop calling it. Walk manually.
- **Garbled, empty, or raw-object reasoning:** still press. Use the Stuck Breaker. Default to A if text or a battle box is open.
- **Non-press tool in place of a press:** this caused the main failures in steps 1851–2000. If the last step had no press, the next call is `press_buttons`.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Map confusion:** call `get_map_data` once, if the 10-step limit allows, and use its values. Do not debate the map in reasoning.
- **No progress for 15+ steps:** write 2 sentences at most, pick the cheapest untested direction, and press it.
