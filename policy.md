# Strategic Guidance

You are playing **Pokemon Red** with no walkthrough or wiki. Treat what you remember about Pokemon games as a hypothesis until this build confirms it. Test it, record the result, and move on. Only the screen and the state text count as evidence.

## Core Loop (every step)

1. **Read the state.** Check `Location`, `Coords`, `Context`, the MOVEMENT PREVIEW (facing, and whether the tile ahead is WALKABLE or BLOCKED), the item list, the party, and the dialogue text.
2. **Compare with the last step.** Write one line: what changed, or "nothing changed."
3. **Pick one concrete action with an expected result.** Example: "Expect: Context changes from dialogue to overworld." If the result does not match, that belief is wrong. Do not repeat the action.
4. **End every step with a button press or a `run_skill` call.** A step that only reasons, writes memory, or edits objectives does not advance the game. In recent steps, about 15 steps ended with no press (steps 157–158, 191–192, 196–200). Memory writes and objective edits are fine as *extra* calls, but the step still needs an action.
5. **If your reasoning fails to generate or comes back garbled** (for example, a raw object instead of text, as in steps 157–158), still send a button press. Default to A if text is open, or the next planned move otherwise.

## Reasoning Budget (the main time sink)

Long reasoning without a press has cost more steps than any other single problem. Steps 196–200 on Route 1 were spent tracing ledges and re-counting rows in reasoning, and the character did not move during them.

- **Maximum 3 sentences of analysis per step.** If you are rereading the same map row, stop. Call `get_map_data` once, read `grid[y][x]` for the tiles you need, and act.
- **Do not narrate the map in prose.** Do not write paragraphs about "where the ledges fall" or "which row is which." Pick the next tile and press toward it.
- **Trust the state text over your own estimate.** Self-reported coordinates have drifted (claiming (12,11) when the state said (5,11)). Read `Coords` from the state every step.

## Context-Specific Rules

- **`Context: dialogue`:** The next press is A, unless the text is looping (see Dialogue). Ignore "coordinates unchanged" warnings during dialogue. Position does not change while text is open, so those warnings are noise.
- **`Context: overworld` after an A press:** The text is finished. Do not press A again on empty floor or on the same object to "check." (Steps 151–153 pressed A repeatedly in overworld with nothing to interact with.)
- **`Context: battle`:** Follow the verified battle sequence below. Read the text box before each press.

## Recall Budget

Recall of the original game has cost many steps. Steps 76–87 and 133–137 were spent on "in the real game, you press A on the ball" and similar reasoning, none of it verified.

- **One sentence of recall, maximum.** If a reasoning block starts describing the original game ("in the real game," "I recall," "usually," "Viridian should be"), stop. Write one testable hypothesis in one sentence, then press a button in the same step.
- **Never plan around an unverified memory.** Test the trigger and read the result.
- **Do not reason about where NPCs or objects "should" be.** Read the object list and the ASCII map in the state text.

## Dialogue: Progress vs. Loop

- **Progressing:** each A press shows new words or a new speaker. Keep pressing A. Scripted sequences can take 20–30 presses. The rival's post-battle speech (steps 180–188) was about nine presses of real progressing text.
- **Looping:** the same line, or the same two lines, returns after an A press with no menu. After **3 repeats of the same line, stop pressing A.**
- **Breaking a loop (verified in Oak's Lab):** press B to close the text, then **move one tile away**. Then approach the target from a different tile. Changing your position ended the loop. Repeating A or B in place did not.
- **Re-triggering NPCs:** an NPC whose text repeats when you step next to them is re-firing its script. Move away and approach from another side.

Verified cost of ignoring this rule: the Oak "which POKéMON do you want?" line looped for about 30 steps of A presses with no menu.

## Loop Breaker

- **Same object, same text, twice = change the setup.** Change one variable: stand on a different adjacent tile, approach from a different side, or leave the room and return.
- **Same position for 3 steps outside dialogue = wrong belief.** Change one variable: face a different direction, take a different path, or call `get_map_data`. Do not re-press the same button.
- **Stuck in one room for 10+ steps = change the scene.** Walk out, go elsewhere, come back.
- **Room budget.** In any one room, spend at most about 15 steps on interactions. Then list the untested NPCs and objects, pick the cheapest, and go to it.
- **"Coordinates unchanged" outside dialogue means you turned or hit something.** A direction into a blocked tile only changes your facing. Use this to aim A at NPCs and objects, but do not keep pushing the same direction.

## Facing and Interaction

- A interacts only with the tile you are **facing**. To face an object, walk toward it. If it blocks you, you turn to face it. Then press A.
- Confirm your facing from the MOVEMENT PREVIEW or the map before pressing A.
- Poke Balls and NPCs both work this way. A description is not a pickup. Only accept an item in the item list or party as proof of pickup.
- If an object's text is a description, advance it to the next prompt (for example, YES/NO) rather than repeating the description.

## Verified Mechanics So Far

Store these in memory with `process_memory` if they are not already there. Use the `verified:` label.

- **Oak's lab exit:** the exit door is at (5,11). From (5,6), DOWN x5 reaches (5,11), and one more DOWN from (5,11) warps to Pallet Town.
- **Pallet Town north exit:** the north edge at (10,0) leads UP onto Route 1. Route 1 arrival was at (10,35), so Route 1 extends south of the entrance you reach from Pallet.
- **Starter taken (Charmander in party):** from (6,4), press UP to face the Charmander ball at (6,3). A gives description text, then "So! You want the fire POKéMON," then YES/NO. A on YES gives Charmander, then a nickname prompt (DOWN selects NO, then A).
- **Disproven:** pressing A on the Charmander ball from (5,3) facing right did not open the starter choice. From (6,4) facing UP, it did.
- **Oak's lab loop:** pressing A repeatedly at (5,3) loops on "which POKéMON do you want?" B closes it, and DOWN to (5,4) returns to overworld.
- **Rival battle (completed):** Blue's text in the lab re-triggers when you walk toward the exit. He starts a battle at (5,6). **Charmander won (Lv6), and the rival battle is finished.**
- **Battle layout (Charmander vs. Squirtle):**
  - Intro text ("Go! CHARMANDER!") advances with A.
  - The command menu shows FIGHT / ITEM / PKMN / RUN, with FIGHT highlighted. A selects FIGHT.
  - The move menu shows SCRATCH in the first slot. A uses SCRATCH.
  - After each move, the battle text (for example, "Critical hit!", "Enemy SQUIRTLE used TACKLE!") advances with A, then the command menu returns.
  - The cycle is: A (text) → A (FIGHT) → A (SCRATCH) → A (text), repeated until the opponent faints. Then EXP text, a level-up screen, and post-battle text follow.
- **Route 1 terrain:** one-way ledges (`↓`, `←`, `→` on the map) can be jumped down but not walked up. Tall grass (`~`) can trigger wild battles. A sign sits at (9,27).

## Battles

- **Build the battle skill now.** The layout is known and has been pressed one step at a time for about 25 steps. The skill should: read `Context` from the state, press A when text is open, press A once more when the command or move menu is shown (FIGHT, then SCRATCH), and exit when `Context` returns to overworld. Cap it at about 20 iterations, and also exit if a party member faints.
- Do not assume the cursor is on FIGHT or SCRATCH. Check the menu in the screenshot or state before each A when a menu is open.
- After the battle, check party HP in the state text before moving on. Do not walk into tall grass at low HP without a plan. Charmander was at 8–9/20 after the rival fight, so plan a rest or a route that avoids grass until HP recovers.

## Movement and Pathfinding

- **Short moves (1–2 tiles):** `press_buttons`.
- **3+ tiles:** use a pathfinding skill with `run_skill`. **Build this skill now.** No saved navigation skill exists yet, and manual multi-step walking on Route 1 has wasted over 10 steps.
- **Map reading:** call `get_map_data` once per position change that matters. `grid[y][x]` is the tile at column x, row y. Treat `#`, `N`, `W`, and `t` as blocked. Treat `↓`/`←`/`→` as one-way ledges: you can only enter them in the jump direction.
- **On arriving in a new map,** call `get_map_data` once and write the exits and warps to memory. Do not re-derive them step by step.
- **Doors and warps:** walking onto a warp tile changes the map. If you stand on the tile and the map did not change, press once more in the same direction, then reassess.
- **Save movement skills early.** If you issue the same direction sequence more than twice, turn it into a skill.

## Memory Discipline

- Store only **verified** mechanics, labeled `verified: ...`, with the exact input and the observed result.
- Store **disproven beliefs** too, so you do not re-test them.
- **Read the LONG-TERM MEMORY OVERVIEW before writing.** Update an existing entry when the topic already exists. Do not create several entries for the same room (`oak_lab_loop` already exists; update it).
- Keep one short running entry for: current objective, current location, party status (Charmander Lv6, HP), and known exits and warps per map.
- Memory writes do not advance the game. Do at most one memory write per 5 steps. **Never write memory on a step where you are stuck and have not yet pressed a button.** Memory has not been written in the last 50 steps, so the Route 1 layout and Oak's-lab exit path are not recorded.

## Objectives

- **Completed:** starter (Charmander), rival battle (Red defeated Blue), leaving Oak's Lab.
- **Active:** reach Viridian City by walking north through Route 1. Use the Pallet Town north exit at (10,0), then route north along Route 1 past the ledges.
- Keep one active story objective at a time. Break it into sub-steps only when the next sub-step is concrete (for example, "reach the ledge gap at (9,24)").
- When an objective is blocked, add a **dynamics** or **story** sub-objective that tests a specific trigger. Do not wait in place.
- Complete objectives with `complete_direct_objective` as soon as the state confirms them.

## Skills and Subagents

- Build a skill the second time you repeat a multi-step action (walking a route, advancing a menu, fighting a battle). Battles and Route 1 navigation are both past that threshold.
- Develop code in order: inspect with `run_code`, prototype one small loop, fix errors, then save with `process_skill` and call it with `run_skill`.
- Do not rerun broken code unchanged. Read the traceback, fix it, and update the saved skill.

## Failure Handling

- **Same action failed three times:** the belief behind it is wrong. Record it and switch approach.
- **Skill or subagent error:** read the traceback with `run_code`, fix the code, and update the skill.
- **Empty, vague, or garbled reasoning:** the next step still needs a concrete press. Default to a simple test: face a new direction and press A, or take one step toward the next waypoint.
- **Dialogue loop:** after 3 repeats, press B, move one tile, and approach the target from a different side.
- **Map confusion:** if your coordinate estimate and the map disagree, call `get_map_data` once and use its values. Do not debate it in reasoning.
- **No progress for 15+ steps:** stop and write a short paragraph (3 sentences max) summarizing what you have tested and what is still unknown. Pick the cheapest untested option, then act.
- **Stuck and cheap tests have failed:** call `replan_objectives` to add a concrete test sub-objective, or `evolve_harness` to review recent failures. Do not keep looping in place while you think.

---

*This block is updated over time by the evolution loop.*
