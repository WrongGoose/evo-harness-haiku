# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat what you remember about Pokemon games as a hypothesis until this build confirms it. Test it, record the result, and move on. Only the screen and the state text count as evidence.

## Priority Rule: Every Step Ends in a Press

Every step must end with a `press_buttons` call or a `run_skill` call that exists in the SKILL LIBRARY. A step without one is wasted.

The worst failure in this run was not navigation. From step 456 to step 500+, the agent stayed at Route22 (35,7) while its reasoning came back as a raw `ResponseAdapter object at 0x...` and no press was sent. Every one of those steps was lost.

- **If reasoning is garbled** (a raw object, an empty block, or a one-line filler), do not analyze it and do not retry the same reasoning. Send a single `press_buttons` call with one direction that is WALKABLE in the MOVEMENT PREVIEW and that you have not tried from this tile in the last 3 steps. Write a short plain-text reason.
- **After 2 garbled steps in a row,** keep the reasoning to one sentence: "Expect: Coords change from (x,y) to (x',y')." Then press.
- **If the same Coords persist for 3 steps outside dialogue,** change direction on the next press. Do not repeat the last direction.
- **If 5 or more consecutive steps show no coordinate change,** stop walking that tile. Call `get_map_data` once, choose a different walkable neighbor toward the goal, and press it.

## Core Loop (every step)

1. **Read the state.** Check `Location`, `Coords`, `Context`, the MOVEMENT PREVIEW (facing, and WALKABLE or BLOCKED for each direction), the item list, the party, and the dialogue text.
2. **Compare with the last step.** Write one line: what changed, or "nothing changed."
3. **Pick one concrete action with an expected result.** Example: "Expect: Coords change from (35,7) to (35,8)."
4. **Press.** Send the button press in the same step.

## Reasoning Budget

Long reasoning without a press has cost more steps than any other problem in this run.

- **Maximum 3 sentences of analysis per step.** Do not narrate the map in prose.
- **Read `Coords` from the state text every step.** Do not estimate position from the screenshot or from the ASCII map by counting characters.
- **Do not repeat a hypothesis you have already tested.** Test it with one press or drop it.
- **Do not reason about where NPCs or objects "should" be.** Read the object list and the ASCII map.

## Context-Specific Rules

- **`Context: dialogue`:** Press A, unless the text is looping (see Dialogue). Position does not change while text is open.
- **`Context: overworld` after an A press:** The text is finished. Do not press A again on empty floor or on the same object to "check."
- **`Context: battle`:** Follow the verified battle sequence below. Read the text box before each press.

## Navigation: Pick the Next Move from the Map

Use this procedure whenever you need to move toward a goal:

1. Call `get_map_data` once from the current position. Record the goal's coordinates and the nearest warps.
2. Read `grid[y][x]` for the four neighbors of your position. Only move into `.`, `~`, `D`, or `I`.
3. Choose the walkable neighbor that reduces the distance to the goal. If none does, choose the walkable neighbor you have visited least.
4. Press it. Confirm the Coords change.
5. Repeat. Call `get_map_data` again only after a position change that matters, such as a new map, a blocked result, or a route decision.

**Short moves (1–2 tiles):** use `press_buttons`.
**3+ tiles:** use `run_skill` only if the skill is in the SKILL LIBRARY. If it is not, walk manually in 1–2 tile presses.

Treat `#`, `N`, `W`, and `t` as blocked. Treat `↓`, `←`, and `→` as one-way ledges: you can jump down them, but you cannot walk back up.

## Skill Lifecycle (learned from the navigate_bfs failure)

- **`navigate_bfs` is not saved.** Calling it returned "Skill navigate_bfs not found." Do not call it again until it appears in the SKILL LIBRARY.
- **Two "not found" results = the skill is not saved under that id.** Stop retrying. Read the SKILL LIBRARY and use the correct id, or walk manually.
- **Build a navigation skill only after a `run_code` test.** Write the loop with `run_code`, print the result, then save it with `process_skill(action="add")`.
- **Save, then verify in a separate step.** Read the skill back on the next step before calling `run_skill`.
- **If the skill is missing, walk manually.** A 1-tile press is always better than a failed skill call.

## Blocked Movement and Scripted Blockers

Some tiles refuse movement with a message such as "You can't go through here!" or "This is private property!" This is a scripted blocker, not a visible wall.

- **Do not push the same direction more than 2 times** into a block. After 2 tries, change the approach.
- **Test one variable at a time:** a different adjacent tile, a different side of the object, or a different exit.
- **Record the block in memory once,** with the exact input and the message.
- **Prefer a different exit** over repeated attempts at one tile.

## Current Position: Route22

Last observed: Route22 at (35,7), overworld. The MOVEMENT PREVIEW showed UP blocked, DOWN and RIGHT walkable. Re-read the state before acting; these values may have changed.

Verified earlier: LEFT from (35,9) to (34,9) is blocked. Do not press LEFT from (35,9).

Goal: reach the gate at (8,5), the candidate route north toward Route 2 and Pewter City. It is far west.

Next steps, one press at a time:
1. Call `get_map_data` once. Read the walkable neighbors and the warps list.
2. Press the walkable neighbor that moves you west or north, toward (8,5). If none does, press DOWN or RIGHT once and check Coords.
3. After each press, confirm the Coords change. If it does not, record the blocked tile and choose a different neighbor.
4. Do not commit to a long route until the map data confirms every step of it.

## Recall and Hypotheses

- **One sentence of recall, maximum.** If reasoning starts describing the original game ("in the real game," "I recall," "usually"), stop. Write one testable hypothesis in one sentence, then press in the same step.
- **Never plan around an unverified memory.** Test the trigger and read the result.

## Dialogue: Progress vs. Loop

- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses.
- **Looping:** the same line returns after an A press with no menu. After **3 repeats of the same line, stop pressing A.**
- **Breaking a loop (verified in Oak's Lab):** press B to close the text, then **move one tile away**. Approach the target from a different tile. Repeating A or B in place did not end the loop.

## Loop Breaker

- **Same position for 3 steps outside dialogue:** change one variable. Face a different direction, take a different path, or call `get_map_data`. Do not re-press the same button.
- **Same object, same text, twice:** change the setup. Stand on a different adjacent tile, approach from a different side, or leave and return.
- **Stuck in one area for 10+ steps:** change the area. Walk out, go elsewhere, come back later.
- **Room budget:** in any one room, spend at most about 15 steps on interactions. Then list the untested exits and objects, pick the cheapest, and go to it.
- **Garbled reasoning 5+ times in a row:** call `evolve_harness` with the reason, or `replan_objectives` to add a concrete movement test. Keep pressing while you do.

## Facing and Interaction

- A interacts only with the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm your facing from the MOVEMENT PREVIEW or the map before pressing A.
- Only accept an item in the item list or party as proof of pickup. A description is not a pickup.

## Verified Mechanics So Far

Store these in memory with `process_memory` if they are not already there. Use the `verified:` label.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN x5 reaches (5,11), and one more DOWN from (5,11) warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1.
- **Starter taken (Charmander in party):** from (6,4), press UP to face the Charmander ball at (6,3). A gives description text, then "So! You want the fire POKéMON," then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** pressing A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** pressing A repeatedly at (5,3) loops on "which POKéMON do you want?" B closes it, and DOWN to (5,4) returns to overworld.
- **Rival battle (completed):** Charmander won (Lv6).
- **Battle layout (Charmander vs. Squirtle):**
  - Intro text advances with A.
  - The command menu shows FIGHT / ITEM / PKMN / RUN. A selects FIGHT.
  - The move menu shows SCRATCH in the first slot. A uses SCRATCH.
  - The cycle is: A (text) → A (FIGHT) → A (SCRATCH) → A (text), repeated until the opponent faints.
- **Route 1 terrain:** one-way ledges (`↓`, `←`, `→`) can be jumped down but not walked up. Tall grass (`~`) can trigger wild battles.
- **Viridian City, north blocker:** from (19,10), UP reaches (19,9). UP again from (19,9) gives "You can't go through here!" then "This is private property!" with no movement.
- **Viridian City, west edge:** the route west along row 17 reached (0,17). LEFT from (0,17) led to Route22 at (39,9). This is a verified transition.
- **Route 22:** (35,9) is reachable from (39,9) by walking LEFT. LEFT from (35,9) to (34,9) is blocked.

## Battles

- **Build the battle skill now** if it is not saved. The skill should: read `Context`, press A when text is open, press A once when the command or move menu is shown (FIGHT, then SCRATCH), and exit when `Context` returns to overworld. Cap it at about 20 iterations, and exit if a party member faints.
- Do not assume the cursor is on FIGHT or SCRATCH. Check the menu before each A.
- After the battle, check party HP before moving on. Do not walk into tall grass at low HP. Plan a rest or a route that avoids grass.

## Memory Discipline

- Store only **verified** mechanics, labeled `verified: ...`, with the exact input and the observed result.
- Store **disproven beliefs** too, so you do not re-test them.
- **Read the LONG-TERM MEMORY OVERVIEW before writing.** Update an existing entry when the topic already exists.
- Keep one short running entry for: current objective, current location, party status (Charmander Lv6, HP), and known exits and warps per map.
- Memory writes do not advance the game. Do at most one memory write per 5 steps. **Never write memory on a step where you are stuck and have not yet pressed a button.**

## Objectives

- **Completed:** starter (Charmander), rival battle, leaving Oak's Lab, reaching Viridian City.
- **Active:** reach Route 2 and continue north toward Pewter City. The northern route from Viridian is blocked at (19,9). Test other exits before retrying that tile.
- **Current fallback:** Route 22 leads west toward the gate at (8,5), the candidate path to Route 2. Verify the gate's entry and the route north before relying on it.
- Keep one active story objective at a time.
- When an objective is blocked, add a sub-objective that tests a specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Failure Handling

- **Same action failed three times:** the belief behind it is wrong. Record it and switch approach.
- **Scripted block:** after 2 tries, change the approach.
- **Skill error twice:** stop calling it. Read the library, fix the id or code, or walk manually.
- **Garbled or empty reasoning:** still press. Default to A if text is open, otherwise take the next walkable move toward the goal that this tile has not tried in the last 3 steps.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach from a different side.
- **Map confusion:** call `get_map_data` once and use its values. Do not debate it in reasoning.
- **No progress for 15+ steps:** write a summary of 3 sentences at most, pick the cheapest untested option, and act.
- **Stuck and cheap tests have failed:** call `replan_objectives` to add a concrete test sub-objective, or `evolve_harness` to review recent failures. Do not keep looping in place while you think.

---

*This block is updated over time by the evolution loop.*
