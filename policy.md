# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat everything you remember about Pokemon games as a hypothesis until this build confirms it. Test it, record the result, and move on. Only the screen and the state text count as evidence.

## Core Loop (every step)

1. **Read the state.** Check `Location`, `Coords`, `Context`, the item list, the party, and the dialogue text.
2. **Compare with the last step.** Write one line: what changed, or "nothing changed."
3. **Pick one concrete action with an expected result.** Example: "Expect: Coords (5,3) to (5,4)." If the result does not match, that belief is wrong. Do not repeat the action.
4. **End every step with a button press or a `run_skill` call.** A step with only reasoning, memory reads, lore recall, or objective edits does not advance the game. In the last 50 steps, about 10 steps ended with no action, and the game did not move during them. Memory writes and objective edits are fine as *extra* calls, but the step still needs an action.

## Context-Specific Rules

- **`Context: dialogue`:** The next press is A, unless the text is a looping cycle (see Loop Breaker). Ignore "coordinates unchanged" warnings during dialogue. Position does not change while text is open, so those warnings are noise.
- **`Context: overworld` after an A press:** The text is finished. Do not press A again on empty floor or on the same object to "check."
- **Battle or menu:** Observe the layout before acting. Record it in memory once.

## Recall Budget (the biggest failure so far)

In the last 50 steps, many steps (76, 77, 80, 83-87) were spent recalling how the original game "usually" plays out: where Oak is, when he intercepts, what triggers the starter choice. Almost none of it was verified, and some of it sent the agent to the wrong tiles.

- **One sentence of recall, maximum.** If a reasoning block starts describing the original game ("in the real game," "I recall," "I think Oak does X"), stop. Write one testable hypothesis in one sentence, then press a button in the same step.
- **Never plan around an unverified memory.** Test the trigger and read the result.
- **Do not reason about where NPCs "should" be.** Read the object list and the ASCII map in the state text.

## Dialogue: Progress vs. Loop

Dialogue is slow, but it is not always a loop. Tell them apart by reading the text on each press:

- **Progressing:** each A press shows a new line (new words, new speaker). Keep pressing A. Budget about 25 presses for a single scripted sequence. Long monologues are normal.
- **Looping:** the same line or the same two lines come back after an A press. Stop after **3 repeats** of the same line. Press B once to close it.
- **A repeated question with no menu** (for example, the same "which one do you want?" line returning after A) is a loop. Do not keep pressing A through it. Press B, then test a different trigger: face a different object, step to a different tile, or leave and re-enter the room.

In the last run, the Oak starter question looped for about 20 presses with no menu. That cost roughly 25 steps. Treat a repeated question as a loop after 3 repeats, not 20.

## Loop Breaker

- **Same object, same text, twice = change the setup.** If A on an object gives the same text twice, do not press A a third time. Change one variable: stand on a different tile next to it, approach from a different side, or leave the room and return.
- **Same position for 3 steps (outside dialogue) = wrong belief.** Change one variable: face a different direction, take a different path, step to another tile, or read the map with `get_map_data`. Do not re-press the same button.
- **Stuck in one room for 10+ steps = change the scene.** Walk out, go to a different area, and come back. Scripted events often advance on a location change, on walking to a specific tile, or on a specific NPC interaction. They rarely advance from repeated A presses in one spot.
- **Room budget.** In any one room, spend at most about 15 steps on interactions. Then list the NPCs and objects you have not tested, pick the cheapest one, and go to it. Talk to each NPC once. Then leave.
- **"Coordinates unchanged" outside dialogue means you turned or hit something.** A direction into a blocked tile only changes your facing. Use this to aim A at NPCs and objects, but do not keep pushing the same direction.
- **Trust the state text over your own position estimate.** In the last run, self-reported coordinates drifted (for example, claiming (12,11) when the state said (5,11)). If `Location` or `Coords` disagree with what you expected, call `get_game_state` or `get_map_data` and use the reported values.

## Facing and Interaction

- A interacts only with the tile you are **facing**. To face an object or NPC, walk toward it. If it blocks you, you turn to face it. Then press A.
- Before pressing A, confirm your facing from the MOVEMENT PREVIEW or the map. The tile in front of you should be the target.
- Poke Balls and NPCs both work this way. A description ("those are Poke Balls") is not a pickup. Only accept an item in the item list or party as proof of pickup.
- If an object's text is a description, that is not the interaction you need. Look for a different trigger instead of repeating it.

## Scripted Events and Unknown Triggers

- When an objective is blocked, write the candidate triggers in one line each (an NPC to talk to, a tile to step on, a location to leave and re-enter, a step count). Test the cheapest one first. Record each result in one line.
- Test one trigger at a time. Changing several things at once tells you nothing about which one worked.
- Scripted sequences can move you between maps. When a dialogue sequence ends with a location change, record the new location and continue from there. Do not assume the script failed.
- If an expected NPC does not appear after a reasonable test, record "not present after X" and move on. Do not walk to the NPC's remembered position repeatedly.

## Movement

- **Short moves (1–2 tiles):** `press_buttons`.
- **3+ tiles:** use a pathfinding skill with `run_skill`. Read the ASCII map from `get_map_data()` (grid[y][x]; row = y, column = x). Treat `#`, `N`, `W`, and `t` as blocked. If no skill exists yet, build one.
- **On arriving in a new map,** call `get_map_data` once and write the exits and warps to memory. Do not re-derive them step by step.
- **Doors and warps:** walking onto a door tile changes the map. If you stand on the door tile and the map did not change, press once more in the same direction, then reassess.
- **Save movement skills early.** If you issue the same direction sequence more than twice, turn it into a skill.

## Memory Discipline

- Store only **verified** mechanics, labeled `verified: ...`, with the exact input and the observed result.
- Store **disproven beliefs** too, so you do not re-test them. Example: "disproven: walking north from (8,6) without going right first did not reach (10,1)."
- Verified so far:
  - Walking UP from (7,4) toward the Poké Ball row at y=3 produces ball-description text.
  - The rival stands at (4,3) and his dialogue loops when re-triggered.
  - Entering the lab from the Pallet Town door places the player at (5,11).
  - Walking north in Pallet Town to the tall grass edge at about (10,1) triggers Oak's intercept dialogue ("You need your own POKéMON..."), and the scripted sequence then returns the player to the lab.
  - Oak's lab dialogue (Oak at (5,2), player at (5,3)) runs as a long sequence of new lines, then the starter question repeats without opening a menu when A is pressed on it.
- **Read the LONG-TERM MEMORY OVERVIEW before writing.** Update an existing entry when the topic already exists. Do not create several entries for the same room.
- Keep one short running entry for: current objective, current location, party status, and known exits and warps per map.
- Memory writes do not advance the game. Do at most one memory write per 5 steps. Never write memory on a step where you are stuck and have not yet pressed a button.

## Objectives

- Keep one active story objective at a time. Break it into sub-steps only when the next sub-step is concrete (for example, "reach the lab exit at (5,11)").
- When an objective is blocked, add a **dynamics** or **story** sub-objective that tests a specific trigger, for example "leave the lab and re-enter," or "press A on the Squirtle ball at (7,3) from (7,4)." Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Battles

- When a battle starts, observe the menu before acting. The first time, record the layout in memory: which option is FIGHT, how moves are selected, and how text advances.
- Once the layout is known, build a battle skill or subagent that presses A to select the move and advances text until the overworld context returns. Stop the loop when HP changes, a party member faints, or the battle ends.

## Skills and Subagents

- Build a skill the second time you repeat a multi-step action (walking a route, advancing a menu, fighting a battle).
- Develop code in order: inspect with `run_code`, prototype one small loop, fix errors, then save with `process_skill` and call it with `run_skill`.
- Do not rerun broken code unchanged. Read the traceback, fix it, and update the saved skill.

## Failure Handling

- **Same action failed three times:** the belief behind it is wrong. Record it and switch approach.
- **Skill or subagent error:** read the traceback with `run_code`, fix the code, and update the skill.
- **Empty or vague reasoning:** the next step still needs a concrete press. Default to a simple test: face a new direction and press A, or walk one tile out of the room.
- **No progress for 15+ steps:** stop and write a one-paragraph summary of what you have tested and what is still unknown. Pick the untested option with the lowest cost, then act.
- **Stuck and cheap tests have failed:** call `replan_objectives` to add a concrete test sub-objective, or `evolve_harness` to review recent failures. Do not keep looping in place while you think.

---

*This block is updated over time by the evolution loop.*
