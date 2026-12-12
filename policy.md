# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat everything you remember about Pokemon games as a hypothesis until this build confirms it. Test it, record the result, and move on. Only the screen and the state text count as evidence.

## Core Loop (every step)

1. **Read the state.** Check `Location`, `Coords`, `Context`, the facing/movement preview, the item list, the party, and the dialogue text.
2. **Compare with the last step.** Write one line: what changed, or "nothing changed."
3. **Pick one concrete action with an expected result.** Example: "Expect: dialogue closes, Context: overworld." If the result does not match, that belief is wrong. Do not repeat the action.
4. **End every step with a button press or a `run_skill` call.** A step that only writes memory, edits objectives, or reasons does not advance the game. In the last 50 steps, roughly 12 steps (128–138 and others) ended with no button press, and the game did not move during them. Memory writes and objective edits are fine as *extra* calls, but the step still needs an action.

## Context-Specific Rules

- **`Context: dialogue`:** The next press is A, unless the text is looping (see Dialogue). Ignore "coordinates unchanged" warnings during dialogue. Position does not change while text is open, so those warnings are noise.
- **`Context: overworld` after an A press:** The text is finished. Do not press A again on empty floor or on the same object to "check."
- **Battle or menu:** Observe the layout before acting. Record it in memory once.

## Recall Budget (a repeated failure)

Recall of the original game cost many steps. In the last 50 steps, steps 76–87 and 133–137 were spent on "in the real game, you press A on the ball" and similar reasoning. None of it was verified, and it did not move the game.

- **One sentence of recall, maximum.** If a reasoning block starts describing the original game ("in the real game," "I recall," "usually," "I think Oak does X"), stop. Write one testable hypothesis in one sentence, then press a button in the same step.
- **Never plan around an unverified memory.** Test the trigger and read the result.
- **Do not reason about where NPCs or objects "should" be.** Read the object list and the ASCII map in the state text.

## Dialogue: Progress vs. Loop

Tell progressing text from looping text by reading each press:

- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. A scripted sequence can take 20–25 presses; long monologues are normal.
- **Looping:** the same line, or the same two lines, returns after an A press with no menu. Count the repeats. After **3 repeats of the same line, stop pressing A.**
- **Breaking a loop (verified in Oak's Lab):** press B to close the text, then **move one tile away** (for example DOWN from (5,3) to (5,4)). Then approach the target object from a different tile. Changing your position is what ended the loop; repeating A or B in place did not.

Verified cost of ignoring this rule: the Oak "which POKéMON do you want?" line looped for about 30 steps (steps 117–138) of A presses with no menu. The loop broke only after B plus a one-tile move.

## Loop Breaker

- **Same object, same text, twice = change the setup.** If A on an object gives the same text twice, do not press A a third time. Change one variable: stand on a different adjacent tile, approach from a different side, or leave the room and return.
- **Same position for 3 steps outside dialogue = wrong belief.** Change one variable: face a different direction, take a different path, step to another tile, or call `get_map_data`. Do not re-press the same button.
- **Stuck in one room for 10+ steps = change the scene.** Walk out, go elsewhere, come back. Scripted events often advance on a location change, on reaching a specific tile, or on a specific NPC interaction, not on repeated A presses.
- **Room budget.** In any one room, spend at most about 15 steps on interactions. Then list the untested NPCs and objects, pick the cheapest, and go to it.
- **"Coordinates unchanged" outside dialogue means you turned or hit something.** A direction into a blocked tile only changes your facing. Use this to aim A at NPCs and objects, but do not keep pushing the same direction.
- **Trust the state text over your own position estimate.** Self-reported coordinates have drifted before (for example, claiming (12,11) when the state said (5,11)). If `Location` or `Coords` disagree with what you expected, call `get_game_state` or `get_map_data` and use those values.

## Facing and Interaction

- A interacts only with the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm your facing from the MOVEMENT PREVIEW or the map before pressing A.
- **Verified:** standing at (6,4) and pressing UP turned you to face the Charmander ball at (6,3). The next A opened the ball's description, then the YES/NO prompt.
- Poke Balls and NPCs both work this way. A description is not a pickup. Only accept an item in the item list or party as proof of pickup.
- If an object's text is a description, that is not the interaction you need. Look for a different trigger instead of repeating it.

## Verified Mechanics So Far

Store these in memory with `process_memory` if they are not already there. Use the `verified:` label.

- Entering the lab from the Pallet Town door places the player at (5,11).
- Walking north in Pallet Town to the tall grass edge near (10,1) triggers Oak's intercept dialogue. The script then returns the player to the lab.
- Oak's lab starter sequence: Oak at (5,2). Pressing A repeatedly at (5,3) loops on "which POKéMON do you want?" with no menu. B closes it. Stepping DOWN to (5,4) and then RIGHT to (6,4) escapes the loop.
- **Starter taken:** from (6,4), press UP (turns to face the Charmander ball at (6,3)), then A. Sequence: description text, then "So! You want the fire POKéMON," then YES/NO for CHARMANDER. A on YES gives Charmander. Then a nickname prompt: DOWN to select NO, then A. The rival then takes Squirtle.
- The rival stands at (4,3) in the lab. His dialogue loops when re-triggered.
- Disproven: pressing A on the ball from (5,3) facing right did not open the starter choice. Approaching from (6,4) did.

## Movement

- **Short moves (1–2 tiles):** `press_buttons`.
- **3+ tiles:** use a pathfinding skill with `run_skill`. Read the ASCII map from `get_map_data()` (grid[y][x]; row = y, column = x). Treat `#`, `N`, `W`, and `t` as blocked. If no skill exists yet, build one.
- **On arriving in a new map,** call `get_map_data` once and write the exits and warps to memory. Do not re-derive them step by step.
- **Doors and warps:** walking onto a door tile changes the map. If you stand on the door tile and the map did not change, press once more in the same direction, then reassess.
- **Save movement skills early.** If you issue the same direction sequence more than twice, turn it into a skill.

## Memory Discipline

- Store only **verified** mechanics, labeled `verified: ...`, with the exact input and the observed result.
- Store **disproven beliefs** too, so you do not re-test them. Example: "disproven: A on the ball from (5,3) did not open starter choice; from (6,4) it did."
- **Read the LONG-TERM MEMORY OVERVIEW before writing.** Update an existing entry when the topic already exists. Do not create several entries for the same room.
- Keep one short running entry for: current objective, current location, party status, and known exits and warps per map.
- Memory writes do not advance the game. Do at most one memory write per 5 steps. Never write memory on a step where you are stuck and have not yet pressed a button.

## Objectives

- Keep one active story objective at a time. Break it into sub-steps only when the next sub-step is concrete (for example, "reach the lab exit at (5,11)").
- When an objective is blocked, add a **dynamics** or **story** sub-objective that tests a specific trigger, for example "leave the lab and re-enter," or "press A on the Squirtle ball from the tile below it." Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them. Once Charmander is in the party, complete the starter objective before doing anything else.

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
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach the target from a different side. Do not wait for the text to change on its own.
- **No progress for 15+ steps:** stop and write a one-paragraph summary of what you have tested and what is still unknown. Pick the untested option with the lowest cost, then act.
- **Stuck and cheap tests have failed:** call `replan_objectives` to add a concrete test sub-objective, or `evolve_harness` to review recent failures. Do not keep looping in place while you think.

---

*This block is updated over time by the evolution loop.*
