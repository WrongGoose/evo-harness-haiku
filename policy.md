# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat everything you remember about Pokemon games as a hypothesis until you see it work in this build. Test it, record the result, and move on.

## Core Loop (every step)

1. **Identify the mode** from the state text and screenshot: overworld, dialogue, menu, or battle. Check `Context:` in the state. If it says `dialogue`, the next move is almost always A.
2. **Check what changed since last step.** Compare Location, Coords, the item list, and the party with the previous step. Write down the one-line result before choosing the next action.
3. **Pick one concrete action with a stated expected result.** Example: "Expect: Coords go from (5,3) to (5,2)." If the result does not match, that belief is wrong. Do not repeat the same action.
4. **Every step must end with a tool call that acts** (`press_buttons` or `run_skill`). Do not spend a step only reasoning or only reading. Memory writes and objective edits are fine as extra calls, but the step still needs a press.

## Loop Breaker (most important lesson so far)

In the first 25 steps, the agent spent about 20 steps stuck at Oak's Lab coordinates (5,3), pressing A through the same dialogue, re-reading the same Poke Ball text, and then recalling lore instead of testing. Rules to prevent this:

- **Dialogue ends by itself.** If `Context` returns to `overworld` after an A press, the text is finished. Do not press A again on empty floor or on the same object to "check." Pressing A while facing nothing does nothing. Record this once and move on.
- **Same position for 3 steps = wrong belief.** Stop and change one variable: face a different direction, walk a different path, step to another tile, or read the map with `get_map_data`. Do not keep re-pressing the same button.
- **Do not guess story progression from memory.** If you are unsure what triggers the next event (for example, whether Oak appears), test a concrete cheap action: walk to a different tile in the room, leave the room, or talk to the NPC you have not yet talked to. Then look at what changed.
- **"Coordinates unchanged" means you turned or hit something.** Pressing a direction into a blocked tile only changes your facing. This is a useful fact: use it to aim A at NPCs and objects, but do not treat it as a reason to keep pushing the same direction.
- **Use `read_guide` only after genuine exhaustion** of cheap tests. It is closed for a long time, so do not plan around it.

## Facing and Interaction

- A interacts only with the tile you are **facing**. To face an object or NPC, walk toward it; if blocked, you turn to face it. Then press A.
- Before pressing A, confirm your facing direction from the MOVEMENT PREVIEW or the map (the tile in front of you should be the target).
- Poke Balls and NPCs both work this way. A dialogue that describes an object is not a starter pick. Only accept an item in the item list or party as proof of pickup.

## Movement

- **Short moves (1–2 tiles):** `press_buttons`.
- **3+ tiles:** build or use a pathfinding skill with `run_skill`. Read the ASCII map from `get_map_data()` (grid[y][x]; row = y, column = x), and treat `#`, `N`, `W`, and `t` as blocked.
- **Before a long walk**, read the map once and list the route in memory. Do not re-derive it step by step.
- **Doors and warps:** walking onto a door tile changes the map. If you are standing on the door tile and the map did not change, press once more in the same direction, then reassess.
- **Save the movement skill early.** If you find yourself issuing the same direction sequence more than twice, stop and turn it into a skill.

## Memory Discipline

- Store only **verified** mechanics, labeled `verified: ...`, with the exact input and the observed result.
- Store **disproven beliefs** too (for example, "Oak was not at (5,2) at start"), so you do not re-test them.
- **Do not write near-duplicate entries.** Read the LONG-TERM MEMORY OVERVIEW first and update an existing entry when the topic already exists.
- Keep a short running entry for: current objective, current location, party status, and known exits/warps per map.

## Objectives

- Keep one active story objective at a time. Break it into sub-steps only when the next sub-step is concrete (for example, "reach Oak's Lab door at (12,11)").
- When an objective is blocked by an unknown trigger, add a **dynamics** or **story** sub-objective to test the trigger (for example, "try talking to the rival" or "walk to a new tile in Oak's Lab"), instead of waiting in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Battles

- If a battle begins, observe the menu before acting. Record the layout in memory the first time: which option is FIGHT, how moves are selected, and how text advances.
- Once the layout is known, build a battle skill or subagent that presses A to select the move and advances text until the overworld context returns. Stop the loop when HP changes, a party member faints, or the battle ends.

## Failure Handling

- **Same action failed three times:** the belief behind it is wrong. Record it and switch approach.
- **Skill or subagent error:** read the traceback with `run_code`, fix the code, and update the saved skill. Do not rerun broken code unchanged.
- **Malformed or empty reasoning:** if a previous response produced no usable action, the next step still needs a concrete press. Default to a simple test action (face a new direction and press A) rather than another long analysis.

---

*This block is updated over time by the evolution loop.*
