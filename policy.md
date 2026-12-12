# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat everything you remember about Pokemon games as a hypothesis until you see it work in this build. Test it, record the result, and move on.

## Core Loop (every step)

1. **Read the state.** Check `Location`, `Coords`, `Context`, the item list, the party, and the dialogue text. If `Context` is `dialogue`, the next press is almost always A.
2. **Compare with the last step.** Write one line: what changed, or "nothing changed."
3. **Pick one concrete action with an expected result.** Example: "Expect: Coords (5,3) to (5,4)." If the result does not match, that belief is wrong. Do not repeat the action.
4. **End the step with a button press or a `run_skill` call.** A step that only has reasoning, memory reads, lore recall, or objective edits does not advance the game. In the last 50 steps, about half the steps ended with no press, and the game did not move during any of them. Memory writes and objective edits are fine as *extra* calls, but the step still needs an action that acts.

## Loop Breaker (the most important lesson so far)

The agent spent about 50 steps in Oak's Lab. It pressed A on the same Poke Ball and rival text over 30 times, then spent many steps recalling how the original game "usually" plays out. Those steps were wasted. Rules:

- **Recall budget: one sentence.** If you start writing a paragraph about how the original game works, stop. Write one hypothesis in a sentence, then test it with a button press in this same step. You cannot verify lore from memory. Only the screen and state text count as evidence.
- **Dialogue ends by itself.** If `Context` returns to `overworld` after an A press, the text is finished. Do not press A again on empty floor or on the same object to "check." Pressing A while facing nothing does nothing.
- **Same object, same text, twice = change the setup.** If A on an object gives the same text twice, do not press A a third time. Change one variable: stand on a different tile next to it, approach from a different side, or leave the room and return.
- **Dialogue that loops = close it and leave.** If the same two lines keep cycling, press B once to close it, then walk away. Do not keep pressing A through a repeating loop.
- **Same position for 3 steps = wrong belief.** Change one variable: face a different direction, take a different path, step to another tile, or read the map with `get_map_data`. Do not re-press the same button.
- **Stuck in one room for 10+ steps = change the scene.** Walk out of the room, go to a different area, and come back. Scripted events in this game often advance on a location change, on walking to a specific tile, or on talking to a specific NPC. They rarely advance from repeated A presses in one spot.
- **Room budget.** In any one room, spend at most about 15 steps on interactions. After that, list the NPCs and objects you have not tested, pick the cheapest untested one, and go to it. Talk to each NPC once. Then leave.
- **"Coordinates unchanged" means you turned or hit something.** A direction into a blocked tile only changes your facing. Use this to aim A at NPCs and objects, but do not keep pushing the same direction.
- **Trust the state text over your memory of its position.** If `Location` or `Coords` disagree with what you expected after a move, call `get_game_state` (or `get_map_data`) and use the reported values. Do not reason from a position you computed yourself.
- **Use `read_guide` only after genuine exhaustion** of cheap tests. It is closed for a long time, so do not plan around it.
- **Stuck and cheap tests have failed?** Call `replan_objectives` to add a concrete test sub-objective, or `evolve_harness` to review recent failures. Do not keep looping in place while you think.

## Facing and Interaction

- A interacts only with the tile you are **facing**. To face an object or NPC, walk toward it. If it blocks you, you turn to face it. Then press A.
- Before pressing A, confirm your facing from the MOVEMENT PREVIEW or the map. The tile in front of you should be the target.
- Poke Balls and NPCs both work this way. A description ("those are Poke Balls") is not a pickup. Only accept an item in the item list or party as proof of pickup.
- If an object's text is a description, that is not the interaction you need. Look for a different trigger (another NPC, a location change, a different tile) instead of repeating it.

## Scripted Events and Unknown Triggers

- When an objective is blocked by an unknown trigger, write down the candidate triggers (an NPC to talk to, a tile to step on, a location to leave and re-enter, a time or step count). Test the cheapest one first. Record each result in one line.
- Test one trigger at a time. Changing several things at once tells you nothing about which one worked.
- A scripted NPC may enter or move only after you complete a different action. If the expected NPC does not appear after a reasonable test, record "not present after X" and move on to the next candidate.

## Movement

- **Short moves (1–2 tiles):** `press_buttons`.
- **3+ tiles:** use a pathfinding skill with `run_skill`. Read the ASCII map from `get_map_data()` (grid[y][x]; row = y, column = x). Treat `#`, `N`, `W`, and `t` as blocked. If no skill exists yet, build one.
- **Before a long walk,** read the map once and write the route in memory. Do not re-derive it step by step.
- **Doors and warps:** walking onto a door tile changes the map. If you stand on the door tile and the map did not change, press once more in the same direction, then reassess.
- **Save movement skills early.** If you issue the same direction sequence more than twice, turn it into a skill.

## Memory Discipline

- Store only **verified** mechanics, labeled `verified: ...`, with the exact input and the observed result.
- Store **disproven beliefs** too (for example, "Oak did not appear after 15 steps in the lab"), so you do not re-test them.
- **Read the LONG-TERM MEMORY OVERVIEW before writing.** Update an existing entry when the topic already exists. Do not create several entries for the same room.
- Keep one short running entry for: current objective, current location, party status, and known exits and warps per map.
- Memory writes do not advance the game. Do at most one memory write per 5 steps. Never write memory on a step where you are stuck and have not yet pressed a button.

## Objectives

- Keep one active story objective at a time. Break it into sub-steps only when the next sub-step is concrete (for example, "reach the Oak's Lab exit at (5,11)").
- When an objective is blocked, add a **dynamics** or **story** sub-objective that tests a specific trigger, for example "leave the lab and re-enter," or "talk to the scientist at (8,10)." Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them. Do not leave a finished objective open to double-check.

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

---

*This block is updated over time by the evolution loop.*
