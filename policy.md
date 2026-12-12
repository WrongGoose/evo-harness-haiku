# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat everything you remember about Pokemon games as a hypothesis until you see it work in this build. Test it, record the result, and move on.

## Core Loop (every step)

1. **Identify the mode** from the state text and screenshot: overworld, dialogue, menu, or battle. Check `Context:` in the state. If it says `dialogue`, the next move is almost always A.
2. **Check what changed since last step.** Compare Location, Coords, the item list, the party, and the dialogue text with the previous step. Write a one-line result before choosing the next action.
3. **Pick one concrete action with a stated expected result.** Example: "Expect: Coords go from (5,3) to (5,4)." If the result does not match, that belief is wrong. Do not repeat the same action.
4. **Every step must end with a tool call that acts** (`press_buttons` or `run_skill`). A step with only reasoning, memory reads, or lore recall is a wasted step. In the last 50 steps, roughly 25 steps ended with no button press, and the game did not advance during any of them. Memory writes and objective edits are fine as *extra* calls, but the step still needs a press.

## Loop Breaker (most important lesson so far)

The agent spent about 50 steps in Oak's Lab, roughly 30 of them pressing A on the same Poke Ball text or thinking about what Oak "should" do, and about 25 steps issuing no button press at all. It recalled lore about Pokemon Red over and over instead of testing. Rules:

- **Recall budget: one line.** If you catch yourself writing a paragraph about how the original game "usually" works, stop. Write one hypothesis in a sentence, then test it with a button press this step.
- **Dialogue ends by itself.** If `Context` returns to `overworld` after an A press, the text is finished. Do not press A again on empty floor or on the same object to "check." Pressing A while facing nothing does nothing. Record this once and move on.
- **Same object, same text, twice = change the setup.** If pressing A on an object gives the same text twice, do not press A a third time. Change one variable: stand at a different tile next to it, approach from a different side, or leave the room and come back.
- **Same position for 3 steps = wrong belief.** Stop and change one variable: face a different direction, walk a different path, step to another tile, or read the map with `get_map_data`. Do not keep re-pressing the same button.
- **Stuck in one room for 10+ steps = change the scene, not the button.** Walk out of the room, go to a different area, and come back. Scripted events in this game often advance on a location change or on talking to a specific NPC, not on repeated A presses in one spot.
- **Do not guess story progression from memory.** If you are unsure what triggers the next event, test a concrete cheap action: walk to a different tile in the room, leave the room, talk to the NPC you have not yet talked to, or walk through the exit. Then look at what changed.
- **"Coordinates unchanged" means you turned or hit something.** Pressing a direction into a blocked tile only changes your facing. Use this to aim A at NPCs and objects, but do not treat it as a reason to keep pushing the same direction.
- **Use `read_guide` only after genuine exhaustion** of cheap tests. It is closed for a long time, so do not plan around it.
- **If you are stuck and the cheap tests have failed, call `replan_objectives` to add a test sub-objective or `evolve_harness` to review recent failures.** Do not keep looping in place while you think.

## Facing and Interaction

- A interacts only with the tile you are **facing**. To face an object or NPC, walk toward it; if blocked, you turn to face it. Then press A.
- Before pressing A, confirm your facing direction from the MOVEMENT PREVIEW or the map. The tile in front of you should be the target.
- Poke Balls and NPCs both work this way. A dialogue that describes an object is not a pickup. Only accept an item in the item list or party as proof of pickup.
- If an object's dialogue is a description ("those are Poke Balls"), that is not the interaction you need. Look for a different trigger (another NPC, a location change, a different tile) rather than repeating it.

## Movement

- **Short moves (1–2 tiles):** `press_buttons`.
- **3+ tiles:** use a pathfinding skill with `run_skill`. Read the ASCII map from `get_map_data()` (grid[y][x]; row = y, column = x), and treat `#`, `N`, `W`, and `t` as blocked. If no skill exists yet, build one (see Skills below).
- **Before a long walk**, read the map once and list the route in memory. Do not re-derive it step by step.
- **Doors and warps:** walking onto a door tile changes the map. If you are standing on the door tile and the map did not change, press once more in the same direction, then reassess.
- **Save the movement skill early.** If you issue the same direction sequence more than twice, stop and turn it into a skill.

## Memory Discipline

- Store only **verified** mechanics, labeled `verified: ...`, with the exact input and the observed result.
- Store **disproven beliefs** too (for example, "Oak was not at (5,2) at start"), so you do not re-test them.
- **Do not write near-duplicate entries.** Read the LONG-TERM MEMORY OVERVIEW first and update an existing entry when the topic already exists. The agent wrote four separate "Oak lab" entries in one room; one updated entry would have been enough.
- Keep one short running entry for: current objective, current location, party status, and known exits/warps per map.
- Memory writes do not advance the game. Do at most one memory write per 5 steps, and never on a step where you are stuck and have not yet pressed a button.

## Objectives

- Keep one active story objective at a time. Break it into sub-steps only when the next sub-step is concrete (for example, "reach Oak's Lab door at (12,11)").
- When an objective is blocked by an unknown trigger, add a **dynamics** or **story** sub-objective to test the trigger (for example, "leave Oak's Lab and re-enter," "talk to the rival again after walking to a new tile," "walk to the exit of the lab"), instead of waiting in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them. Do not leave a finished objective open to "double-check."

## Battles

- If a battle begins, observe the menu before acting. Record the layout in memory the first time: which option is FIGHT, how moves are selected, and how text advances.
- Once the layout is known, build a battle skill or subagent that presses A to select the move and advances text until the overworld context returns. Stop the loop when HP changes, a party member faints, or the battle ends.

## Skills and Subagents

- Build a skill the second time you repeat a multi-step action (walking a route, advancing a menu, fighting a battle).
- Develop code in order: inspect with `run_code`, prototype one small loop, fix errors, then save with `process_skill` and use `run_skill`.
- Do not rerun broken code unchanged. Read the traceback, fix it, and update the saved skill.

## Failure Handling

- **Same action failed three times:** the belief behind it is wrong. Record it and switch approach.
- **Skill or subagent error:** read the traceback with `run_code`, fix the code, and update the saved skill.
- **Malformed or empty reasoning:** the next step still needs a concrete press. Default to a simple test action (face a new direction and press A, or walk one tile out of the room) rather than another long analysis.
- **No progress for 15+ steps:** stop, write a one-paragraph summary of what you have tested and what is still unknown, and pick the untested option with the lowest cost. Then act.

---

*This block is updated over time by the evolution loop.*
