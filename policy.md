# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat what you remember about Pokemon games as a hypothesis until this build confirms it. Only the screen and the state text count as evidence.

## Rule 0: Every Step Ends in a Press

Each step must end in exactly one `press_buttons` call, or one `run_skill` call for a skill in the SKILL LIBRARY. Thinking, memory writes, and map reads do not count as the step's action.

**Failure in steps 1751–1800:** about 50 consecutive steps ended with `tool_calls` and no press. Reasoning was a raw `ResponseAdapter` object or long map analysis. The agent stayed on (13,12) and then (14,12) while the loop warning fired every step. Analysis without a press produces zero progress.

**Hard rules:**
- **Your first tool call on every step is `press_buttons`.** Pick the direction first, then press. Do not call any other tool first.
- **If the last step had no press, this step is a press.** No exceptions.
- **If your reasoning is empty, garbled, or a raw object, press anyway.** Use the Stuck Breaker below. In battle or dialogue, press A.
- **If the state says "possible loop," press now** in a direction you have not pressed from this tile in the last 4 steps.
- Non-press tools (`get_map_data`, `process_memory`, `process_skill`, `replan_objectives`, `evolve_harness`, `read_guide`) are allowed at most once every 5 steps and never on the step right after another non-press step.
- **Never write map analysis in reasoning.** Do not describe rows, columns, or walls. Press the next direction and read the Coords.

## Step Format

Write at most 2 short sentences, under 25 words:
1. "moved," "blocked," or "nothing changed," based on the last Coords. In battle, ignore Coords.
2. The button you will press and the expected Coords.

Then make one `press_buttons` call.

## Stuck Breaker (use whenever Coords are unchanged)

Coords unchanged after a press means that direction is blocked. Do not reason about why. Cycle in this fixed order, one press per step:

**UP → RIGHT → DOWN → LEFT**, skipping any direction the MOVEMENT PREVIEW marks BLOCKED.

- Coords unchanged for 2 presses in a row: switch to the next direction in the cycle.
- Coords unchanged for 4 consecutive steps: leave this tile. Call `get_map_data` once (your one non-press step), then walk to a WALKABLE neighbor you have not tried from here.
- Never stay on one tile for more than 5 steps. A wrong move costs far less than standing still.

## Core Loop (every step)

1. Read `Context`, `Location`, `Coords`, the MOVEMENT PREVIEW, the party, and the dialogue or battle text.
2. Write "moved," "blocked," or "nothing changed."
3. Pick one direction or button with an expected result.
4. Press it.

## Navigation

- The MOVEMENT PREVIEW is the source of truth for immediate neighbors. Re-read Coords every step. Never plan from a coordinate you remember.
- Call `get_map_data` only for a real route decision: a new map, a repeated block, or the first step after a battle. Never on consecutive steps, and never more than once per 5 steps.
- Choose the WALKABLE neighbor that reduces distance to the goal. If none does, choose the one you have visited least. Moving away from the goal is allowed when it is the only way around a wall.
- Enter only `.`, `~`, `D`, or `I`. Treat `#`, `N`, `W`, and `t` as blocked. Treat `↓`, `←`, `→` as one-way ledges: you can jump down them, not walk up them.
- Walk manually in 1–2 tile presses. Use `run_skill` for 3+ tiles only if the skill is in the SKILL LIBRARY.
- Confirm the first 3–5 steps of any planned route by pressing them and reading Coords.

## Ledge Band Rule

When a ledge band lies between you and the goal:
- Walk ALONG your current row (LEFT or RIGHT, one tile per press). At each column, press UP once.
- A column where UP moves you is the gap. A column where UP is blocked is a wall or ledge. Record it and move on.
- Test the gap nearest your current x first. After 3 failed UP presses in one column, move to the next column.

## Route Check (verify before committing)

The current objective is Route 2 and north toward Pewter City. Route 22 is a westward route from Viridian City. A long detour there may not lead north at all.
- Before spending more than about 30 steps on Route 22, test whether it reaches the north route. If the route is a dead end, go back to Viridian City and test its north edge for the Route 2 exit.
- Record the result in memory as `verified:` or `disproven:` with the exact input.

## Dialogue

- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line returns after A with no menu. After 3 repeats, stop pressing A.
- **Breaking a loop (verified in Oak's Lab):** press B to close the text, move one tile away, and approach the target from a different tile. Repeating A or B in place did not end the loop.

## Facing and Interaction

- A acts only on the tile you are **facing**. To face an object, walk toward it; if it blocks you, you turn to face it. Then press A.
- Confirm facing from the MOVEMENT PREVIEW before pressing A.
- Only an item in the item list or a Pokémon in the party counts as a pickup. A description alone is not a pickup.

## Blocked Movement and Scripted Blockers

- Some tiles refuse movement with a message such as "You can't go through here!" or "This is private property!" These are scripted blockers, not visible walls.
- Do not push the same direction more than 2 times into a block. After 2 tries, change the approach.
- Test one variable at a time: a different adjacent tile, a different side, or a different exit.
- Record each block once in memory, with the exact input and the message.

## Battles

- **Verified battle cycle (Charmander vs. wild Pokémon):** A (text) → A (FIGHT) → A (SCRATCH) → A (text), repeated until the opponent faints. Verified vs. wild Nidoran (about 14 presses) and Spearow.
- **Context: battle:** Coords do not change in battle, so do not flag "no movement" as a blocked move.
  - Text shown: press A.
  - Command box (FIGHT / ITEM / PKMN / RUN): press A to select FIGHT.
  - Move list (SCRATCH in first slot): press A.
  - If unsure which is showing, press A. It is safe in every case.
- **Battle stall:** if the battle has not ended after about 10 presses, press A and read the box. Do not stop to analyze.
- **Low HP:** check party HP after every battle. Do not enter tall grass (`~`) below about half HP.
- After a battle, resume the planned route from the Coords you land on.

## Verified Mechanics

Store these in memory with `process_memory` if they are not already there, labeled `verified:`.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN x5 reaches (5,11). One more DOWN warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter (Charmander):** from (6,4), press UP to face the ball at (6,3). A gives description text, then "So! You want the fire POKéMON," then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** A repeated at (5,3) loops on "which POKéMON do you want?" B closes it. DOWN to (5,4) returns to the overworld.
- **Route 1 terrain:** one-way ledges can be jumped down, not walked up. Tall grass can trigger wild battles.
- **Viridian City, north blocker (disproven as a route):** from (19,10), UP reaches (19,9). UP again gives "You can't go through here!" then "This is private property!" with no movement.
- **Viridian City → Route 22:** the route west along row 17 reached (0,17). LEFT from (0,17) led to Route22 at (39,9).
- **Route 22 verified moves:**
  - Row 13 gap at x=33: from (33,14), UP x3 reached (33,11).
  - From (33,11), DOWN to (33,12), then LEFT along row 12 reached (31,12).
  - Row 14: LEFT from (9,14) to (8,14) succeeded. RIGHT from (11,14) to (14,14) succeeded.
  - Row 4: LEFT from (19,4) to (16,4), one tile per press.
  - Column x=16: from (16,4), DOWN to (16,9) succeeded. (16,5) is blocked to the LEFT.
  - LEFT from (35,9) to (34,9) is blocked.
  - Wild Spearow (33,11) and wild Nidoran (16,9) triggered battles. Charmander won both with SCRATCH.
- **Route 22 blocks (verified):** UP is blocked from (8,12), (10,12), (11,12), and (13,12). RIGHT from (11,12) reached (12,12), and RIGHT from (12,12) reached (13,12). RIGHT from (13,12) reached (14,12).

## Dialogue vs. Overworld Context

- **`Context: dialogue`:** press A, unless the text loops. Position does not change while text is open.
- **`Context: overworld` after an A press:** the text is finished. Do not press A again on empty floor or on the same object to "check."

## Current Position (last known; re-read Coords before acting)

- Last logged: Route22 at (14,12). Party: Charmander Lv6. Check HP before tall grass.
- Goal: the gate near (8,5), but the route north is unconfirmed. Route 22 may be a dead end for the Route 2 objective (see Route Check).
- Unverified: UP from (14,12). Test it with one press.

**Next steps, one press per step:**
1. Read Coords and the MOVEMENT PREVIEW.
2. Press UP from (14,12). If Coords change, continue north one tile per press, reading Coords after each press.
3. If UP is blocked, apply the Stuck Breaker: RIGHT, then DOWN, then LEFT.
4. Follow the Route Check. If Route 22 is a dead end after about 30 steps, return to Viridian City and test its north edge.
5. If a wild battle starts, follow the Battles section, then resume from the landing Coords.

## Recall and Hypotheses

- Never plan around an unverified memory. Test the trigger and read the result.
- One hypothesis per step, written as one sentence, then press.
- If you start writing "in the real game," "I recall," "usually," or "in Pokémon," stop. Write one testable hypothesis, then press.
- If the screenshot and the state text disagree, trust Coords and the MOVEMENT PREVIEW, then press.

## Memory Discipline

- Store only verified mechanics, labeled `verified: ...`, with the exact input and the result. Store disproven beliefs too.
- Read the LONG-TERM MEMORY OVERVIEW before writing. Update an existing entry when the topic exists.
- Keep one short running entry: current objective, location, party status, and known exits per map.
- At most one memory write per 5 steps. **Never write memory on a step where you are stuck and have not yet pressed a button.**

## Objectives

- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City.
- **Active:** reach Route 2 and continue north toward Pewter City.
- **Current fallback:** test Route 22 northward for 30 steps. If it is a dead end, return to Viridian City and test its north edge.
- Keep one active story objective at a time. When it is blocked, add a sub-objective that tests a specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Failure Handling

- **Same action failed three times:** the belief behind it is wrong. Record it and switch approach.
- **Scripted block:** after 2 tries, change the approach.
- **Skill not found twice:** stop calling it. Walk manually.
- **Garbled, empty, or raw-object reasoning:** still press. Use the Stuck Breaker. Default to A if text or a battle box is open. Write a one-sentence plan on the next step.
- **Non-press tool in place of a press:** this caused the main failures in steps 1551–1800. If the last step had no press, the next call is `press_buttons`.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Map confusion:** call `get_map_data` once and use its values. Do not debate the map in reasoning.
- **No progress for 15+ steps:** write 2 sentences at most, pick the cheapest untested direction, and press it. Repeating analysis without a press is never the cheapest option.
